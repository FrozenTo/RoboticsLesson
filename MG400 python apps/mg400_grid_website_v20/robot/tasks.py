import threading,time,uuid
from collections import deque
from . import connection
from .feedback import feedback,idle
from workspace.store import config,lock as store_lock

class Cancelled(RuntimeError): pass
class Busy(RuntimeError): pass

class Tasks:
    def __init__(self):
        self.lock=threading.RLock(); self.command_lock=threading.Lock(); self.cancel=threading.Event()
        self.state=dict(busy=False,phase='Idle',status='idle',id=None,steps=[],step=0,target=None,error='',stop_error='',holding='Unknown',last_command='',recovery=False,stopping=False,speed_applying=False,applied_speed=None,speed_reply=None,movement=None,diagnostic=None)
        self.history=deque(maxlen=150)
    def snapshot(self):
        with self.lock: return dict(self.state,history=list(self.history))
    def update(self,**kwargs):
        with self.lock: self.state.update(kwargs)
    def check(self):
        if self.cancel.is_set(): raise Cancelled('Operation cancelled')
    def pause(self,t):
        if self.cancel.wait(t): self.check()
    def send(self,channel,cmd):
        with self.command_lock:
            self.check(); self.update(last_command=cmd)
            return getattr(connection,channel)(cmd)
    def start(self,label,steps,prepare,requires_ready=True,recover=False):
        with store_lock,self.lock:
            if self.state['busy'] or self.state['stopping'] or self.state['speed_applying']: raise Busy('An operation is already active; no command queued')
            if requires_ready:
                s=feedback.snapshot()
                if self.state['recovery']: raise ValueError('Recover / enable after STOP or failed operation')
                if not idle(s): raise ValueError('Robot feedback must show enabled / idle (mode 5)')
            fn=prepare() # validate every step before starting
            self.cancel.clear(); task_id=uuid.uuid4().hex[:8]
            self.state.update(busy=True,id=task_id,phase=label,status='running',steps=steps,step=0,target=None,error='',stop_error='',movement=None,diagnostic=None)
            def run():
                status='completed'; error=''
                try:
                    fn(); self.check()
                except Exception as exc:
                    status='cancelled' if self.cancel.is_set() else 'failed'; error=str(exc)
                    if status=='failed':
                        failed_mode=feedback.snapshot().get('mode')
                        try: self.stop_robot()
                        except Exception as stop_error: error+=f'; stop not confirmed: {stop_error}'
                        # Read alarm information only after the stop attempt; never delay cancellation.
                        if failed_mode==9:
                            try:
                                with self.command_lock: alarm=connection.dashboard('GetErrorID()')
                            except Exception as alarm_error: alarm=str(alarm_error)
                            self.update(diagnostic=dict(self.snapshot().get('diagnostic') or {},alarm_reply=alarm))
                finally:
                    with self.lock:
                        if self.cancel.is_set() and status=='completed': status='cancelled'; error='Operation cancelled'
                        if status!='completed': self.state['recovery']=True
                        elif recover: self.state['recovery']=False
                        self.state.update(busy=False,status=status,error=error,target=None,phase=label)
                        self.history.appendleft(dict(time=time.strftime('%Y-%m-%d %H:%M:%S'),task=label,status=status,error=error,diagnostic=self.state.get('diagnostic') if status!='completed' else None))
            threading.Thread(target=run,daemon=True,name='robot-task').start()
            return task_id
    def step(self,index):
        self.check(); self.update(step=index)
    def stop_robot(self, reserved=False):
        # Set cancellation before waiting for an already-in-flight TCP command.
        with self.lock:
            if self.state['stopping'] and not reserved: return
            self.cancel.set(); self.state.update(recovery=True,stopping=True)
        try:
            with self.command_lock:
                cmd=config['stop_command']; self.update(last_command=cmd)
                errors=[]
                try: connection.dashboard(cmd)
                except Exception as e: errors.append(str(e))
                # Never turn off suction automatically while holding a part.
                try: connection.dashboard(f"DOExecute({int(config['blow_do'])},0)")
                except Exception as e: errors.append(str(e))
                if errors: raise RuntimeError('; '.join(errors))
        except Exception as exc:
            self.update(stop_error='STOP not confirmed: '+str(exc)); raise
        finally: self.update(stopping=False)
    def stop(self):
        with self.lock:
            if self.state['stopping']: raise Busy('STOP already being sent')
            # reserve stop before releasing lock
            self.state['stopping']=True; self.cancel.set(); self.state['recovery']=True
        try:
            self.stop_robot(reserved=True)
            with self.lock:
                if not self.state['busy'] and self.state['recovery']: self.state.update(status='stopped',error='STOP acknowledged; verify physical standstill')
        except Exception as e:
            self.update(error='STOP not confirmed: '+str(e)); raise

tasks=Tasks()
