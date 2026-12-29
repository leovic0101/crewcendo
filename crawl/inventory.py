"""Read-only POSIX inventory. The supported header is a closed, ordered subset of YAML."""
import hashlib
import json
import os
import re
import stat
from pathlib import Path

LIMIT = 64 * 1024
TOOLS = ['read', 'search', 'edit', 'execute']
COUNTS = {'Anchor': 4, 'Atlas': 3, 'Compass': 3, 'Forge': 4,
          'Probe': 4, 'Scribe': 3, 'Sentinel': 2, 'Bastion': 2, 'Scout': 2, 'Lens': 2}
FILES = {role.lower() + '.agent.md': role for role in COUNTS}
PROMPT = '    prompt: Review the current task under the active repository instructions and report blockers.'


def _read(fd, filename):
    handle = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
    with os.fdopen(handle, 'rb') as source:
        before = os.fstat(handle)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            raise ValueError('expected a regular file with no links')
        data = source.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError('file exceeds 64 KiB')
        after = os.fstat(handle)
        if (len(data) != before.st_size or before.st_mtime_ns != after.st_mtime_ns
                or before.st_ctime_ns != after.st_ctime_ns):
            raise ValueError('file changed while reading')
        return data


def _parse(role, data):
    text = data.decode('utf-8').replace('\r\n', '\n')
    header, sep, body = text.partition('\n---\n')
    if not sep or not body.strip() or '\0' in text or '\r' in text:
        raise ValueError('invalid document or missing instructions')
    lines = header.split('\n')
    if len(lines) < 5 or lines[:2] != ['---', 'name: '+role]:
        raise ValueError('invalid header or role name')
    if not re.fullmatch(r'description: "[^"\\\x00-\x1f\x7f-\x9f\u2028\u2029]+"',lines[2]) or not lines[2][14:-1].strip():
        raise ValueError('expected a nonempty quoted description')
    allowed = TOOLS[:COUNTS[role]]
    if lines[3] != 'tools: ' + json.dumps(allowed):
        raise ValueError('tool list violates role policy')
    if lines[4] != 'handoffs:' or not 4 <= len(lines[5:]) <= 36 or len(lines[5:]) % 4:
        raise ValueError('missing or unsupported handoff fields')
    targets = []
    for i in range(5,len(lines),4):
        label, agent, prompt, send = lines[i:i+4]
        target = agent.removeprefix('    agent: ')
        if target not in COUNTS or agent != '    agent: '+target or target == role:
            raise ValueError('unknown or self-directed handoff')
        if target in targets:
            raise ValueError('duplicate handoff')
        if send != '    send: false':
            raise ValueError('handoff must require manual sending')
        if label != '  - label: Continue with '+target or prompt != PROMPT:
            raise ValueError('unapproved handoff label or prompt')
        targets.append(target)
    return {'tools':allowed, 'sha256':hashlib.sha256(data).hexdigest()}, targets


def inspect_agents(directory: Path):
    """Return only trusted identifiers, fixed diagnostics, declared routes and byte hashes."""
    roles, routes, errors = {}, [], []
    try:
        fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            with os.scandir(fd) as entries:
                for entry in entries:
                    if entry.name == '.DS_Store' and entry.is_file(follow_symlinks=False):
                        continue
                    if entry.name not in FILES:
                        errors.append('Unexpected directory entry')
                        break
            for filename,role in FILES.items():
                try:
                    record, targets = _parse(role,_read(fd,filename))
                    roles[role] = record
                    routes.extend([role,t] for t in targets)
                except OSError:
                    errors.append(role+': missing, linked or unreadable definition')
                except UnicodeError:
                    errors.append(role+': invalid UTF-8')
                except ValueError as exc:
                    errors.append(role+': '+str(exc))
            if any(target not in roles for _,target in routes):
                errors.append('Handoff references a missing or invalid role')
        finally:
            os.close(fd)
    except OSError:
        errors.append('Missing, linked or unreadable agent directory')
    return dict(ok=not errors,errors=errors,roles=roles,routes=sorted(routes))
