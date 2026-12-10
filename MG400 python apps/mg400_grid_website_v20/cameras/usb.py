import os,time,threading,cv2
from workspace.store import config

class Camera:
    def __init__(self):
        self.cv=threading.Condition(); self.frame=None; self.error='Not started'; self.last_use=0; self.thread=None; self.info={}; self.stamp=0
    def key(self): return tuple(int(config[k]) for k in ('usb_camera_index','usb_camera_width','usb_camera_height','usb_camera_fps'))
    def touch(self):
        with self.cv:
            self.last_use=time.monotonic()
            if self.thread is None:
                self.thread=threading.Thread(target=self.loop,daemon=True); self.thread.start()
    def loop(self):
        cap=None; key=None
        try:
            while True:
                with self.cv:
                    if time.monotonic()-self.last_use>8: break
                wanted=self.key()
                try:
                    if cap is None or key!=wanted:
                        if cap: cap.release()
                        key=wanted; idx,w,h,fps=key
                        cap=cv2.VideoCapture(idx,cv2.CAP_DSHOW) if os.name=='nt' else cv2.VideoCapture(idx)
                        if not cap.isOpened(): cap.release(); cap=cv2.VideoCapture(idx)
                        if not cap.isOpened(): raise RuntimeError(f'Cannot open USB camera {idx}')
                        for prop,val in [(cv2.CAP_PROP_FRAME_WIDTH,w),(cv2.CAP_PROP_FRAME_HEIGHT,h),(cv2.CAP_PROP_FPS,fps)]: cap.set(prop,val)
                    ok,frame=cap.read()
                    if not ok: raise RuntimeError('No USB camera frame')
                    ok,jpg=cv2.imencode('.jpg',frame,[cv2.IMWRITE_JPEG_QUALITY,80])
                    if not ok: raise RuntimeError('JPEG encoding failed')
                    with self.cv:
                        self.frame=jpg.tobytes(); self.stamp=time.monotonic(); self.info=dict(index=key[0],width=frame.shape[1],height=frame.shape[0]); self.error=''; self.cv.notify_all()
                    time.sleep(1/max(1,min(30,key[3])))
                except Exception as e:
                    if cap: cap.release(); cap=None
                    with self.cv: self.error=str(e); self.frame=None; self.cv.notify_all()
                    time.sleep(.8)
        finally:
            if cap: cap.release()
            with self.cv: self.thread=None; self.frame=None; self.cv.notify_all()
    def snapshot(self,after=0,timeout=4):
        self.touch(); deadline=time.monotonic()+timeout
        with self.cv:
            while time.monotonic()<deadline:
                if self.frame and self.stamp>after and time.monotonic()-self.stamp<2 and self.info.get('index')==self.key()[0]: return self.frame,dict(self.info),self.stamp
                self.cv.wait(max(0,deadline-time.monotonic()))
            raise RuntimeError(self.error or 'USB camera timed out')
    def stream(self):
        stamp=0
        while True:
            try: jpg,_,stamp=self.snapshot(stamp)
            except RuntimeError: return
            yield b'--frame\r\nContent-Type: image/jpeg\r\nContent-Length: '+str(len(jpg)).encode()+b'\r\n\r\n'+jpg+b'\r\n'
usb=Camera()
