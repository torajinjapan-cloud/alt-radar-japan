"""Merge reviewed research records into jobs.json without losing historical data.
Usage: python merge_updates.py jobs.json reviewed-updates.json
Incoming JSON requires asOf and records; coverage is optional.
No network, crawler or paid service is used here.
"""
import json, sys, tempfile, os
from pathlib import Path
from datetime import date
from urllib.parse import urlsplit

def validate(data):
    date.fromisoformat(data['asOf']); seen=set()
    for r in data['records']:
        for k in ('id','employer','japanese','prefecture','status','cycle','pay','compatibility','details','sources','indexed'):
            if k not in r: raise ValueError(f'Missing {k} in record {r.get("id")}')
        if not r['id'] or r['id'] in seen: raise ValueError(f'Duplicate ID {r["id"]}')
        seen.add(r['id']); date.fromisoformat(r['indexed'])
        for k in ('start','deadline'):
            if r.get(k): date.fromisoformat(r[k])
        if not r['sources']: raise ValueError('Missing source: '+r['id'])
        for s in r['sources']:
            url=urlsplit(s['url'])
            if url.scheme!='https' or not url.netloc: raise ValueError('Invalid source URL')
    return data

def merge(old,new):
    validate(old);validate(new)
    if new['asOf']<old['asOf']: raise ValueError('Incoming research is older than the current index')
    result={r['id']:r.copy() for r in old['records']}
    for record in new['records']:
        key=record['id']; before=result.get(key)
        if before:
            if record['indexed']<before['indexed']: raise ValueError(f'Stale record: {key}')
            merged={**before,**record}
            merged['sources']=list({s['url']:s for s in before['sources']+record['sources']}.values())
            old_fields={k:v for k,v in before.items() if k not in ('history','indexed')}
            new_fields={k:v for k,v in merged.items() if k not in ('history','indexed')}
            if old_fields!=new_fields: merged['history']=before.get('history',[])+[{'indexed':before['indexed'],'record':old_fields}]
            result[key]=merged
        else: result[key]=record
    return validate({'asOf':new['asOf'],'coverage':new.get('coverage',old.get('coverage','')),'records':list(result.values())})

if __name__=='__main__':
    path, update=map(Path,sys.argv[1:3]); result=merge(json.loads(path.read_text()),json.loads(update.read_text()));
    fd,temp=tempfile.mkstemp(dir=path.parent,prefix='jobs-',suffix='.json');
    with os.fdopen(fd,'w',encoding='utf-8') as f: json.dump(result,f,ensure_ascii=False,indent=2)
    os.replace(temp,path); print(f'Updated {len(result["records"])} unique records; old records and sources preserved.')
