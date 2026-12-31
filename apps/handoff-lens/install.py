"""Install a reviewed Handoff Lens ZIP to one new local folder. Python 3.9+."""
import argparse,hashlib,io,zipfile
from pathlib import Path
def install(archive,folder,expected):
    if archive.is_symlink() or not archive.is_file() or archive.stat().st_size>200000:
        raise ValueError('Expected a small local ZIP')
    blob=archive.read_bytes()
    if hashlib.sha256(blob).hexdigest()!=expected:
        raise ValueError('ZIP does not match the decision report')
    name='Handoff-Lens.html'
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        if z.namelist()!=[name] or z.getinfo(name).file_size>100000:
            raise ValueError('Unexpected package contents')
        page=z.read(name)
    folder=folder.absolute()
    if folder.parent.resolve()!=folder.parent or folder.is_symlink():
        raise ValueError('Use a real parent folder')
    folder.mkdir(mode=0o700)
    dest=folder/name
    with dest.open('xb') as out:out.write(page)
    if dest.read_bytes()!=page:raise ValueError('Installed file changed')
    return dest
if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('dest',type=Path)
    args.add_argument('sha256',help='Copy the ZIP digest from your trusted review')
    opt=args.parse_args()
    try:print(install(Path(__file__).resolve().with_name('Handoff-Lens.zip'),opt.dest,opt.sha256))
    except (OSError,ValueError,zipfile.BadZipFile) as exc:args.error(str(exc))
