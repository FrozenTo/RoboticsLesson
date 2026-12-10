"""MG400 Studio v1.9 HTTP API. Robot commands run in a single cancellable worker."""
import os,hmac,time,socket,logging,re
from flask import Flask,Response,jsonify,render_template,request
from workspace import store,grid,assembly,holders
from robot import connection,motion,tools,recovery
from robot.feedback import feedback,idle,can_recover
from robot.tasks import tasks,Busy
from cameras.usb import usb
from cameras import wifi
import requests
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=128*1024
app.config['SEND_FILE_MAX_AGE_DEFAULT']=0

class QuietStatePolls(logging.Filter):
    def filter(self,record):
        # Keep errors and other requests visible; hide successful status polling only.
        return not re.search(r'"GET /api/state HTTP/[^" ]+" 200(?:\s|$)',record.getMessage())

logging.getLogger('werkzeug').addFilter(QuietStatePolls())

@app.before_request
def access():
    # Local operation is unchanged. LAN access requires explicit password.
    if request.remote_addr not in ('127.0.0.1','::1'):
        password=os.environ.get('MG400_LAN_PASSWORD',''); auth=request.authorization
        if not password or not auth or auth.username!='operator' or not hmac.compare_digest(auth.password or '',password):
            return Response('Operator login required',401,{'WWW-Authenticate':'Basic realm="MG400 Studio"'})
    if request.method=='POST' and request.headers.get('Origin') not in (None,request.host_url.rstrip('/')):
        return jsonify(error='Cross-origin command rejected'),403
    if request.method=='POST' and not request.is_json: return jsonify(error='JSON request required'),415

@app.errorhandler(Exception)
def error(e):
    from werkzeug.exceptions import HTTPException
    return jsonify(ok=False,error=str(e)),(e.code if isinstance(e,HTTPException) else 409 if isinstance(e,Busy) else 400 if isinstance(e,(ValueError,KeyError,TypeError)) else 503)

def body(): return request.get_json() or {}
def accepted(id): return jsonify(ok=True,id=id),202

def edit(fn):
    with store.lock,tasks.lock:
        if tasks.state['busy'] or tasks.state['stopping'] or tasks.state['speed_applying']: raise Busy('Finish or stop the active operation before editing')
        return fn()

@app.get('/')
def index(): return render_template('index.html')
@app.get('/api/state')
def state():
    s=feedback.snapshot(); s.pop('stamp',None); s.pop('address',None)
    r=tasks.snapshot()
    reason=('No fresh robot feedback' if not s.get('online') else 'Operation active' if r['busy'] or r['stopping'] else 'Applying speed' if r['speed_applying'] else 'Recovery required — click Enable / recover' if r['recovery'] else 'Ready' if idle(s) else s.get('mode_label','Robot not ready'))
    return jsonify(**s,idle_verified=idle(s),recover_available=can_recover(s),readiness_reason=reason,runtime=r)
@app.get('/api/config')
def get_config():
    with store.lock: return jsonify(store.config)
@app.get('/api/grid')
def get_grid(): return jsonify(grid.grid())
@app.get('/api/holders')
def get_holders(): return jsonify(holders.snapshot())
@app.post('/api/holders')
def set_holders(): return jsonify(edit(lambda:holders.replace(body())))
@app.post('/api/settings')
def settings(): return jsonify(ok=True,config=edit(lambda:store.update_config(body())))
@app.post('/api/robot/speed')
def set_speed():
    cfg=motion.apply_requested_speed(body()['speed'])
    return jsonify(ok=True,config=cfg,applied_speed=int(cfg['speed_factor']))
@app.post('/api/cell/<name>')
def cell(name):
    edit(lambda:grid.update_cells([name.upper()],body())); return jsonify(ok=True)
@app.post('/api/cells')
def cells():
    b=body(); edit(lambda:grid.update_cells(b['names'],b['changes'])); return jsonify(ok=True)
@app.post('/api/calibration/preview')
def preview():
    b=body();return jsonify(grid.calibration_fit(b['points'],b.get('mode','global')))
@app.post('/api/calibration/apply')
def calibration():
    b=body();mode=b.get('mode','global')
    edit(lambda:grid.apply_calibration(grid.calibration_fit(b['points'],mode),mode)); return jsonify(ok=True)
@app.post('/api/calibration/reset')
def reset():
    edit(lambda:grid.apply_calibration(None)); return jsonify(ok=True)
@app.post('/api/robot/test')
def test():
    s=feedback.snapshot(); result={'feedback':s['online'],'feedback_error':s.get('error','')}
    for key in ('dashboard_port','motion_port'):
        try:
            with socket.create_connection((store.config['robot_ip'],int(store.config[key])),timeout=1.5): result[key]='OK'
        except OSError as e: result[key]=str(e)
    return jsonify(ok=bool(result['feedback'] and result['dashboard_port']==result['motion_port']=='OK'),**result)
@app.post('/api/robot/enable')
def enable():
    def prepare():
        s=feedback.snapshot()
        if not can_recover(s): raise ValueError('Robot must be online in disabled, idle or fault mode; stop external movement first')
        return recovery.enable
    return accepted(tasks.start('Enable / recover',['Clear errors','Enable and verify'],prepare,requires_ready=False,recover=True))
@app.post('/api/robot/disable')
def disable():
    # Preserve suction; dropping a part is a separate operator action.
    return accepted(tasks.start('Disable',['Disable robot'],lambda:lambda:tasks.send('dashboard','DisableRobot()'),requires_ready=False))
@app.post('/api/robot/stop')
def stop(): tasks.stop(); return jsonify(ok=True,message='STOP acknowledged; verify physical standstill')
@app.post('/api/move/<kind>/<name>')
def move(kind,name): return accepted(assembly.start_plan(f'{kind.title()} {name}',lambda:assembly.plan_action(kind,name.upper())))
@app.post('/api/move/transfer')
def transfer():
    b=body(); a,b=b['source'].upper(),b['destination'].upper()
    return accepted(assembly.start_plan(f'{a} → {b}',lambda:assembly.transfer_plan(a,b)))
@app.post('/api/move/jog')
def jog():
    b=body(); axis='XYZR'.index(b['axis']); delta=store.number(b['delta'])
    if abs(delta) not in (.1,.5,1,5,10): raise ValueError('Choose a supported jog increment')
    return accepted(assembly.start_plan(f'Jog {b["axis"]} {delta:+g}',lambda:[('Jog',lambda:motion.jog(axis,delta))]))
@app.post('/api/move/test-grid')
def test_grid():
    names=body().get('names',list(grid.REFS))
    def plan():
        if not names or len(names)>50: raise ValueError('Select cells for grid test')
        targets=[dict(grid.target(n),xy=grid.xy(n,offsets=False),r=None) for n in names]
        return [(f'Above nominal {t["name"]}',lambda t=t:motion.above(t)) for t in targets]
    return accepted(assembly.start_plan('Grid alignment test',plan))
@app.post('/api/tool/suction')
def suction():
    on=body()['on']
    if not isinstance(on,bool): raise ValueError('on must be boolean')
    return accepted(assembly.start_plan('Suction '+('on' if on else 'off'),lambda:[('Change suction',lambda:tools.suction(on))]))
@app.post('/api/tool/blow')
def blow(): return accepted(assembly.start_plan('Blow pulse',lambda:[('Blow',tools.blow)]))
@app.get('/api/sequences')
def sequences():
    with store.lock: return jsonify(store.sequences)
@app.post('/api/sequences')
def save_sequence():
    b=body(); edit(lambda:assembly.save_sequence(b['name'],b['steps'])); return jsonify(ok=True)
@app.post('/api/sequences/delete')
def delete_sequence():
    name=body()['name']
    def work():
        new=dict(store.sequences); new.pop(name,None); store.save(store.SEQUENCES,new); store.sequences.clear(); store.sequences.update(new)
    edit(work); return jsonify(ok=True)
@app.post('/api/sequences/run')
def run_sequence():
    name=body()['name']; return accepted(assembly.start_plan(name,lambda:assembly.sequence_plan(store.sequences[name])))
@app.get('/camera/usb/stream')
def usb_stream(): return Response(usb.stream(),mimetype='multipart/x-mixed-replace; boundary=frame',headers={'Cache-Control':'no-store'})
@app.get('/camera/usb/snapshot')
def usb_snapshot():
    jpg,_,_=usb.snapshot(); return Response(jpg,mimetype='image/jpeg',headers={'Cache-Control':'no-store'})
@app.post('/api/camera/usb/test')
def usb_test():
    jpg,info,_=usb.snapshot(); return jsonify(ok=True,**info,jpeg_bytes=len(jpg))
@app.post('/api/camera/test')
def camera_test(): return jsonify(ok=True,**wifi.test())
@app.get('/camera/stream')
def camera_stream():
    _,url,_=wifi.urls(); upstream=requests.get(url,stream=True,timeout=(3,15))
    try: upstream.raise_for_status()
    except Exception: upstream.close(); raise
    def generate():
        try:
            for chunk in upstream.iter_content(8192):
                if chunk: yield chunk
        finally: upstream.close()
    return Response(generate(),content_type=upstream.headers.get('Content-Type','multipart/x-mixed-replace; boundary=frame'),headers={'Cache-Control':'no-store'})
@app.get('/camera/snapshot')
def camera_snapshot():
    _,_,url=wifi.urls()
    if not url: raise ValueError('No snapshot endpoint')
    with requests.get(url,timeout=(3,8)) as r:
        r.raise_for_status(); return Response(r.content,mimetype='image/jpeg',headers={'Cache-Control':'no-store'})

if __name__=='__main__':
    feedback.start()
    host='0.0.0.0' if os.environ.get('MG400_LAN_PASSWORD') else '127.0.0.1'
    print(f'MG400 Studio v2.0.3 | http://localhost:8765 | robot {store.config["robot_ip"]} | bind {host}')
    try: app.run(host=host,port=8765,threaded=True,debug=False,use_reloader=False)
    finally:
        if tasks.snapshot()['busy']:
            try: tasks.stop()
            except Exception as e: print('STOP not confirmed during shutdown:',e)
