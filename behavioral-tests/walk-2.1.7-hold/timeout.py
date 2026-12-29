"""Synthetic timeout. No hook input, arguments or user content are retained."""
import os,signal,time,sys
from pathlib import Path
os.umask(0o077)
p=Path(__file__).with_name('timeout.log')
def record(s):
    with p.open('a') as f:f.write(f'{time.time():.3f} {sys.argv[1]} {s}\n')
def stop(*_):
    record('terminated');sys.exit(2)
signal.signal(signal.SIGTERM,stop)
record('started')
time.sleep(6)
record('unexpected completion')
sys.exit(2)
