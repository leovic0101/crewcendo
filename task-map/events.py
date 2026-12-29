"""Handoffs describe work. They cannot close a task or release a hold."""
import json

def apply_events(data, raw):
    for number,line in enumerate(raw.splitlines(),1):
        if not line.strip():
            continue
        e=json.loads(line)
        fields={'task','from','to','done','evidence','next','state','date'}
        if (not isinstance(e,dict) or set(e)!=fields or
            not all(isinstance(v,str) and v.strip() and len(v)<=1200 for v in e.values()) or
            e['state'] not in ('progress','blocked','hold') or e['task'] not in data['tasks']):
            raise ValueError('Invalid handoff at line '+str(number))
        t=data['tasks'][e['task']]
        if t['phase']=='Gate':
            raise ValueError('Handoffs must target tasks')
        t['notes'].append('{date} · {from} → {to} · {state} · {done} · Evidence: {evidence} · Next: {next}'.format(**e))
        if t['status'] not in ('Hold','Blocked','Checked'):
            t['status']=e['state'].title()
        if t['status']!='Hold' and not t['checked']:
            t['next']=e['to']+' · '+e['next']
        data['last']=t['id']
        data['date']=e['date']
