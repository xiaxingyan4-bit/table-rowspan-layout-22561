"""Replays trusted, local implementations only. A subprocess is not a sandbox."""
from pathlib import Path
import copy
import json
import platform
import random
import runpy
import sys


ROOT=Path(__file__).resolve().parents[1]
version=sys.argv[1]
folder={'starter':'environment','trial':'trial/output','reference':'solution'}[version]
source=ROOT/folder/'engine.py'
candidate=runpy.run_path(str(source))['solve']
regression=runpy.run_path(str(source.with_name('checks.py')))['verify']
spec=runpy.run_path(str(ROOT/'tests'/'cases.py'))
config=json.loads((ROOT/'environment'/'fixtures.json').read_text(encoding='utf8'))
counter=0
limit=config['max_lines']
out={'version':version,'python':platform.python_version(),'seed':config['seed'],'items':{},'blocking':[]}

def same(a,b):
    if type(a)!=type(b):
        return False
    if isinstance(b,list):
        return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    return a==b

def compare(x,expected):
    prior=copy.deepcopy(x)
    value=candidate(x)
    if not same(prior,x):
        raise AssertionError('modified input')
    if not same(value,expected):
        raise AssertionError('input='+repr(prior)[:260]+' expected='+repr(expected)[:220]+' actual='+repr(value)[:220])
    return value

def trace(frame,event,arg):
    global counter
    if event=='line' and frame.f_code.co_filename==str(source):
        counter+=1
        if counter>limit:
            raise AssertionError('line budget exceeded')
    return trace

def record(key,points,work):
    item={'points':0,'maximum':points}
    try:
        item['result']=work()
        item['points']=points
    except Exception as exc:
        item['failure']=repr(exc)[:850]
        if key!='E':
            out['blocking'].append(key)
    out['items'][key]=item

def fixed():
    cases=config['examples']
    for x in cases:
        expected=spec['oracle'](x)
        compare(x,expected)
        compare(copy.deepcopy(x),expected)
    return len(cases)

def random_cases():
    rng=random.Random(config['seed'])
    for i in range(240):
        x=spec['sample'](rng)
        try:
            compare(x,spec['oracle'](x))
        except Exception as exc:
            raise AssertionError('sample '+str(i)+' '+str(exc)) from exc
    return 240

def property_cases():
    rng=random.Random(config['seed']+900000)
    for j in range(100):
        x=spec['sample'](rng)
        original=spec['oracle'](x)
        changed=spec['relation'](copy.deepcopy(x))
        predicted=spec['mapped'](copy.deepcopy(original))
        if not same(predicted,spec['oracle'](changed)):
            raise AssertionError('Bad property '+str(j))
        compare(changed,predicted)
    return 100

def boundaries():
    cases=spec['cases'][1:]
    for x in reversed(cases):
        compare(x,spec['oracle'](x))
    return len(cases)

def resource():
    x,expected=spec['scale']()
    sys.settrace(trace)
    try:
        compare(x,expected)
    finally:
        sys.settrace(None)
    return counter

def mutation():
    regression(candidate)
    regression(spec['oracle'])
    def dropped(x):
        y=candidate(x)
        return y[:-1] if isinstance(y,list) else y
    def empty(x):
        return None
    def semantic_error(x):
        return candidate(spec['mutate'](copy.deepcopy(x)))
    rejected=0
    for mutant in (dropped,empty,semantic_error):
        try:
            regression(mutant)
        except AssertionError:
            rejected+=1
    if rejected!=3:
        raise AssertionError('caught %d/3 variants'%rejected)
    return rejected

first=copy.deepcopy(spec['cases'][0])
out['case0']={'expected':repr(spec['oracle'](first))[:380],'actual':repr(candidate(first))[:380]}
for row in [('A',20,fixed),('B',12,random_cases),('B2',8,property_cases),('C',20,boundaries),('D',10,resource),('E',10,mutation)]:
    record(*row)
out['scale_lines']=counter
out['auto_80']=sum(row['points'] for row in out['items'].values())
out['exit']=int(bool(out['blocking']) or out['auto_80']!=80)
out['manual_pending']=20
(ROOT/'reports').mkdir(exist_ok=True)
(ROOT/'reports'/(version+'.json')).write_bytes(json.dumps(out,ensure_ascii=False,indent=2).encode('utf8'))
print(version,out['auto_80'],out['blocking'],out['scale_lines'],flush=True)
sys.exit(out['exit'])
