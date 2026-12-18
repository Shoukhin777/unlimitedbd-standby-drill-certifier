from __future__ import annotations
import json, hashlib, re

def obj(value, required, optional=()):
    if not isinstance(value,dict) or not required.issubset(value) or set(value)-set(required)-set(optional):
        raise ValueError("invalid object fields")

def label(value):
    if not isinstance(value,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}",value):
        raise ValueError("invalid identifier")
    return value

def labels(value):
    if not isinstance(value,list) or len(value)>10000: raise ValueError("invalid identifiers")
    result=[label(x) for x in value]
    if len(set(result))!=len(result): raise ValueError("duplicate identifier")
    return sorted(result)

def integer(value, lo, hi):
    if type(value) is not int or not lo<=value<=hi: raise ValueError("integer out of range")
    return value

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def evaluate(d):
    obj(d,{'events','expected_owner','drill_id'})
    owner=label(d['expected_owner']); ident=label(d['drill_id']); events=d['events']
    if not isinstance(events,list) or len(events)>100: raise ValueError("invalid events")
    expected=['primary_healthy','drill_standby','drill_returned','primary_healthy']
    issues=[]; last=-1; observed=[]
    for e in events:
        obj(e,{'sequence','drill_id','event','owner','integrity','production_promotion'})
        seq=integer(e['sequence'],0,10**12)
        if seq<=last: issues.append('sequence_not_monotonic')
        last=seq
        if e['drill_id']!=ident: issues.append('foreign_drill')
        if e['integrity'] is not True: issues.append('integrity_unverified')
        if e['production_promotion'] is not False: issues.append('production_change')
        if e['owner']!=owner: issues.append('production_owner_changed')
        observed.append(e['event'])
    if observed!=expected: issues.append('incomplete_or_unexpected_sequence')
    return {'isolated_drill_passed':not issues,'issues':sorted(set(issues)),'production_failover_certified':False}
