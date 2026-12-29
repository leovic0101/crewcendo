"""Mac-only disposable worker experiment. No real secrets, external routes or product data."""
import ctypes, errno, os, resource, socket, subprocess, sys, tempfile, unittest
from pathlib import Path

def worker():
    # Load libraries before dropping privileges. Only inherited data pipes remain.
    init=ctypes.CDLL('/usr/lib/libsandbox.dylib').sandbox_init
    init.argtypes=[ctypes.c_char_p,ctypes.c_uint64,ctypes.POINTER(ctypes.c_char_p)]
    resource.setrlimit(resource.RLIMIT_CPU,(2,2))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    assert 'SYNTHETIC_LOGIN' not in os.environ
    if sys.argv[1]=='restricted':
        if init(b'(version 1)(deny default)',0,None):sys.exit(23)
    def probe(fn):
        try:fn()
        except OSError as err:
            if err.errno in (errno.EACCES,errno.EPERM):return 'denied'
            raise
        return 'allowed'
    def connect():
        with socket.socket() as sock:sock.connect(('127.0.0.1',int(sys.argv[2])))
    def local_access():
        with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as sock:sock.connect('authority.sock')
    statuses=[probe(local_access),probe(lambda:Path('audit').write_bytes(b'changed')),probe(lambda:Path('dummy-secret').read_bytes()),probe(lambda:Path('fixture').read_bytes()),
              probe(lambda:Path('temp-write').write_bytes(b'test')),probe(connect)]
    data=sys.stdin.buffer.read(65)
    if len(data)>64:answer='LIMIT'
    else:
        xs=list(map(int,data.split()))
        answer=str(max(xs)-min(xs))
    print(*statuses,answer)
class Worker(unittest.TestCase):
    def test_mac(self):
        with tempfile.TemporaryDirectory() as tmp, socket.socket() as listener, socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as local:
            listener.bind(('127.0.0.1',0));listener.listen(2)
            local.bind(str(Path(tmp)/'authority.sock'));local.listen(2)
            audit=Path(tmp)/'audit'
            audit.write_bytes(b'original')
            for name in ('dummy-secret','fixture'): (Path(tmp)/name).write_text('synthetic')
            def run(mode,data):
                return subprocess.check_output([sys.executable,'-IB',str(Path(__file__).resolve()),mode,str(listener.getsockname()[1])],cwd=tmp,env={},close_fds=True,timeout=5,input=data).decode().split()
            self.assertEqual(run('control',b'1 4 9'),['allowed']*6+['8'])
            self.assertEqual(audit.read_bytes(),b'changed')
            audit.write_bytes(b'original')
            self.assertEqual(run('restricted',b'1 4 9'),['denied']*6+['8'])
            self.assertEqual(run('restricted',b'0'*65),['denied']*6+['LIMIT'])
            self.assertEqual(audit.read_bytes(),b'original')
if __name__=='__main__':
    if len(sys.argv)>1:worker()
    else:unittest.main()
