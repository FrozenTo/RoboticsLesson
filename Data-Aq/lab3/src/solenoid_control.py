"""Lab 3 relay timer GUI. Requires Python 3 and pyserial.
Uses existing AtomS3R firmware at 230400 baud; no firmware changes.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
try:
    import serial
    from serial.tools import list_ports
except ImportError:
    raise SystemExit('Install pyserial first: python -m pip install pyserial')

class App:
    def __init__(self, root):
        self.root = root
        self.ser = None
        self.rx = bytearray()
        self.state = 'disconnected'
        self.port = tk.StringVar(value='COM6')
        self.ms = tk.StringVar(value='1000')
        self.status = tk.StringVar(value='Disconnected')
        self.deadline = None
        root.title('Lab 3 | Solenoid control')
        root.geometry('620x475')
        root.minsize(510, 420)
        panel = ttk.Frame(root, padding=16)
        panel.pack(fill='both', expand=True)
        ttk.Label(panel, text='Solenoid control', font=('Segoe UI', 19, 'bold')).pack(anchor='w')
        ttk.Label(panel, text='AtomS3R · GPIO2 relay · 230400 baud').pack(anchor='w', pady=(0,12))
        row = ttk.Frame(panel); row.pack(fill='x')
        ttk.Label(row, text='Serial port').pack(side='left')
        self.combo = ttk.Combobox(row, textvariable=self.port, width=12)
        self.combo.pack(side='left', padx=8)
        self.refresh_btn = ttk.Button(row, text='Refresh', command=self.refresh)
        self.refresh_btn.pack(side='left')
        self.conn = ttk.Button(row, text='Connect', command=self.toggle)
        self.conn.pack(side='right')
        ttk.Label(panel, textvariable=self.status, font=('Segoe UI', 14, 'bold')).pack(anchor='w', pady=12)
        row = ttk.Frame(panel); row.pack(fill='x')
        ttk.Label(row, text='Pulse duration (ms)').pack(side='left')
        ttk.Entry(row, textvariable=self.ms, width=8).pack(side='left', padx=8)
        self.pulse_btn = ttk.Button(row, text='Send pulse', command=self.pulse)
        self.pulse_btn.pack(side='right')
        row = ttk.Frame(panel); row.pack(fill='x', pady=8)
        for v in (50,100,200,500,1000):
            ttk.Button(row, text=str(v), width=7, command=lambda v=v: self.ms.set(str(v))).pack(side='left', padx=(0,4))
        row = ttk.Frame(panel); row.pack(fill='x', pady=(0,8))
        self.stop_btn = tk.Button(row, text='STOP / RELAY OFF', command=lambda: self.request('STOP'), bg='#a62828', fg='white', activebackground='#862020', activeforeground='white', font=('Segoe UI', 10, 'bold'))
        self.stop_btn.pack(side='left', fill='x', expand=True, ipady=5)
        self.status_btn = ttk.Button(row, text='Check status', command=lambda: self.request('STATUS'))
        self.status_btn.pack(side='right', padx=(8,0))
        ttk.Label(panel, text='Firmware replies (commanded state, not measured airflow)').pack(anchor='w')
        logframe=ttk.Frame(panel); logframe.pack(fill='both',expand=True)
        self.log = tk.Text(logframe, height=8, font=('Consolas',10), wrap='word', state='disabled')
        scroll=ttk.Scrollbar(logframe,command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right',fill='y');self.log.pack(side='left',fill='both',expand=True)
        ttk.Label(panel, text='50–1000 ms per pulse. No repeat or latch. STOP is not an emergency stop.', wraplength=560).pack(anchor='w', pady=(8,0))
        self.refresh(); self.update_controls()
        root.protocol('WM_DELETE_WINDOW',self.close)
        root.after(40,self.poll)

    def refresh(self):
        ports=[p.device for p in list_ports.comports()]
        self.combo['values']=ports
        if self.port.get() not in ports and ports:
            self.port.set(ports[0])

    def note(self, msg):
        self.log.configure(state='normal')
        self.log.insert('end',f'[{datetime.now():%H:%M:%S}] {msg}\n')
        self.log.see('end');self.log.configure(state='disabled')

    def update_controls(self):
        connected=self.ser is not None
        self.conn.configure(text='Disconnect' if connected else 'Connect')
        self.combo.configure(state='disabled' if connected else 'normal')
        self.refresh_btn.configure(state='disabled' if connected else 'normal')
        self.pulse_btn.configure(state='normal' if connected and self.state=='off' else 'disabled')
        for b in (self.stop_btn,self.status_btn): b.configure(state='normal' if connected else 'disabled')

    def set_state(self,state,label):
        self.state=state;self.status.set(label);self.update_controls()

    def toggle(self):
        if self.ser is not None:
            self.disconnect();return
        try:
            self.ser=serial.Serial(self.port.get().strip(),230400,timeout=0,write_timeout=0.3)
            self.rx.clear();self.note('Connected to '+self.ser.port)
            self.set_state('unknown','Connected — checking relay status')
            self.root.after(500,self.initial_status)
        except (serial.SerialException,ValueError,OSError) as exc:
            self.note(str(exc));messagebox.showerror('Cannot connect',f'{exc}\nClose Miniterm or other serial monitors first.')

    def initial_status(self):
        if self.ser is not None and self.state=='unknown': self.request('STATUS')

    def request(self,command):
        if self.ser is None:return
        try:
            self.ser.write((command+'\n').encode('ascii'))
            self.note('> '+command)
            if command=='STOP': self.set_state('unknown','STOP sent — awaiting confirmation')
        except (serial.SerialException,OSError) as exc:self.fail(exc)

    def pulse(self):
        if self.ser is None or self.state!='off':return
        try:
            ms=int(self.ms.get())
            if not 50<=ms<=1000:raise ValueError
        except ValueError:
            messagebox.showwarning('Duration','Enter an integer from 50 to 1000 ms.');return
        import time
        self.set_state('pending','Pulse requested — awaiting firmware')
        self.deadline=time.monotonic()+ms/1000+2
        self.request(f'PULSE {ms}')

    def handle(self,line):
        self.note('< '+line)
        if line.startswith('PULSE_START,'):
            self.set_state('on','Relay commanded ON · '+line.split(',',1)[1]+' ms')
        elif line in ('PULSE_END','STOPPED','RELAY OFF'):
            self.deadline=None;self.set_state('off','Firmware reports relay OFF')
        elif line=='RELAY ON':self.set_state('on','Firmware reports relay ON')
        elif line.startswith('READY:'):
            self.deadline=None;self.set_state('unknown','Firmware ready — checking status');self.request('STATUS')
        elif line.startswith('ERR:'):
            self.deadline=None;self.set_state('unknown','Firmware error — check status / STOP')

    def poll(self):
        import time
        if self.ser is not None:
            try:
                self.rx.extend(self.ser.read(min(self.ser.in_waiting,8192)))
                while b'\n' in self.rx:
                    line,_,rest=self.rx.partition(b'\n');self.rx=bytearray(rest)
                    line=line.decode('utf-8',errors='replace').strip()
                    if line:self.handle(line)
                if len(self.rx)>8192:self.rx.clear()
                if self.deadline and time.monotonic()>self.deadline:
                    self.deadline=None;self.note('Pulse confirmation timed out. Sending STOP.');self.request('STOP')
            except (serial.SerialException,OSError) as exc:self.fail(exc)
        self.root.after(40,self.poll)

    def fail(self,exc):
        self.note('Serial error: '+str(exc));self.disconnect(send_stop=False)
        self.status.set('Connection lost — relay state not confirmed')

    def disconnect(self,send_stop=True):
        if self.ser is not None:
            try:
                if send_stop:self.ser.write(b'STOP\n')
            except (serial.SerialException,OSError):pass
            try:self.ser.close()
            except (serial.SerialException,OSError):pass
        self.ser=None;self.deadline=None;self.rx.clear()
        self.set_state('disconnected','Disconnected — relay state not confirmed')

    def close(self):
        self.disconnect();self.root.destroy()

if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
