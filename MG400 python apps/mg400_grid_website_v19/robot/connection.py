import socket,re,time
from workspace.store import config

def command(port, text, timeout=2):
    with socket.create_connection((config['robot_ip'],int(config[port])),timeout=timeout) as sock:
        sock.settimeout(timeout); sock.sendall(text.encode('ascii'))
        data=b''; deadline=time.monotonic()+timeout
        while b';' not in data and time.monotonic()<deadline:
            sock.settimeout(max(.01,deadline-time.monotonic()))
            chunk=sock.recv(4096)
            if not chunk: break
            data+=chunk
        reply=data.decode('utf-8',errors='replace').strip()
    if not re.match(r'^\s*0\s*,',reply) or ';' not in reply:
        raise RuntimeError(f'{text}: {reply or "no reply"}')
    return reply

def dashboard(text): return command('dashboard_port',text)
def motion(text): return command('motion_port',text)
