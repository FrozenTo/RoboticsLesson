from urllib.parse import urlparse,urlunparse
import requests
from workspace.store import config

def normalize_camera_urls(value: str) -> tuple[str, str, str]:
    """Return (control_page, stream_url, snapshot_url) for XIAO/ESP32 CameraWebServer.

    The factory-style camera server uses port 80 for the control page and /capture,
    and port 81 for the MJPEG /stream endpoint. A fully custom stream URL is left
    alone when it has a non-default path/port.
    """
    raw = (value or "").strip()
    if not raw:
        return "", "", ""
    if '://' not in raw:
        raw = 'http://' + raw
    u = urlparse(raw)
    if not u.hostname:
        raise ValueError('Invalid camera address')
    scheme = u.scheme or 'http'
    host = u.hostname
    host_fmt = f'[{host}]' if ':' in host and not host.startswith('[') else host
    # Preserve explicit credentials only if they were supplied (normally none).
    auth = ''
    if u.username:
        auth = u.username
        if u.password:
            auth += ':' + u.password
        auth += '@'

    path = u.path or '/'
    explicit_port = u.port
    factory_like = path in ('', '/', '/stream', '/capture') and explicit_port in (None, 80, 81)
    if factory_like:
        control = f'{scheme}://{auth}{host_fmt}'
        stream = f'{scheme}://{auth}{host_fmt}:81/stream'
        snapshot = f'{scheme}://{auth}{host_fmt}/capture'
        return control, stream, snapshot

    # Custom URL: use it as the stream and derive only a best-effort control host.
    stream = urlunparse(u)
    control_netloc = f'{auth}{host_fmt}' + (f':{explicit_port}' if explicit_port else '')
    control = urlunparse((scheme, control_netloc, '/', '', '', ''))
    snapshot = ''
    return control, stream, snapshot



def urls():
    return normalize_camera_urls(config.get('camera_stream_url',''))

def test():
    _,_,snapshot=urls()
    if not snapshot: raise ValueError('No derived snapshot URL for this custom stream')
    with requests.get(snapshot,timeout=(3,8)) as r:
        r.raise_for_status()
        if 'image' not in r.headers.get('Content-Type','').lower() or len(r.content)<100: raise RuntimeError('Invalid camera snapshot')
        return {'snapshot_bytes':len(r.content)}
