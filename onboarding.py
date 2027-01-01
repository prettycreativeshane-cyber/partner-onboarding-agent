#!/usr/bin/env python3
"""Reconcile generic partner milestones, prerequisites and permission assertions."""
import argparse
import json
import sys

VERSION='0.1.0'

def req(o,k):
 v=o.get(k)
 if not isinstance(v,str) or not v.strip():raise ValueError(f'{k} must be nonempty text')
 return v.strip()

def arr(o,k):
 v=o.get(k)
 if not isinstance(v,list) or any(not isinstance(x,dict) for x in v):raise ValueError(f'{k} must be an array of objects')
 return v

def refs(o,k):
 v=o.get(k)
 if not isinstance(v,list) or any(not isinstance(x,str) or not x.strip() for x in v):raise ValueError(f'{k} must be a list of identifiers')
 if len(set(v))!=len(v):raise ValueError('duplicate prerequisite identifier')
 return v

def proof(o):return isinstance(o.get('evidence_ref'),str) and bool(o['evidence_ref'].strip())

def evaluate(data):
 if not isinstance(data,dict):raise ValueError('input must be an object')
 partner=req(data,'partner_id'); permissions={}; milestones={}
 for p in arr(data,'permissions'):
  pid=req(p,'permission_id');state=req(p,'state');req(p,'scope')
  if pid in permissions:raise ValueError('duplicate permission identifier')
  if state not in ('approved','denied','pending','revoked'):raise ValueError('unsupported permission state')
  permissions[pid]=p
 for m in arr(data,'milestones'):
  mid=req(m,'milestone_id');req(m,'owner');req(m,'description');state=req(m,'status');refs(m,'requires');refs(m,'required_permissions')
  if mid in milestones:raise ValueError('duplicate milestone identifier')
  if state not in ('pending','complete','held'):raise ValueError('unsupported milestone status')
  milestones[mid]=m
 cache={};visiting=set()
 def assess(mid):
  if mid in cache:return cache[mid]
  if mid in visiting:raise ValueError('dependency cycle')
  if mid not in milestones:return 'unknown', ['unknown_prerequisite']
  visiting.add(mid);m=milestones[mid];reasons=[]
  for dep in m['requires']:
   if assess(dep)[0]!='evidenced_complete':reasons.append('prerequisite_not_evidenced:'+dep)
  for pid in m['required_permissions']:
   p=permissions.get(pid)
   if not p or p['state']!='approved' or not proof(p):reasons.append('permission_not_evidenced:'+pid)
  if m['status']=='held':reasons.append('explicit_hold')
  if reasons:state='blocked'
  elif m['status']=='complete':
   state='evidenced_complete' if proof(m) else 'unverified'
   if state=='unverified':reasons.append('completion_receipt_missing')
  else:state='ready_for_review'
  visiting.remove(mid);cache[mid]=(state,reasons);return cache[mid]
 results=[]
 for mid,m in milestones.items():
  state,reasons=assess(mid);results.append(dict(milestone_id=mid,owner=m['owner'],state=state,reasons=reasons,evidence_ref=m.get('evidence_ref') if proof(m) else None))
 return dict(partner_id=partner,milestones=results,activation_authorized=False,external_actions=0)

def strict(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d

def constant(value):raise ValueError('non-finite JSON constant')

def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--version',action='version',version=VERSION);p.add_argument('--input',required=True);a=p.parse_args(argv)
 try:
  with open(a.input,encoding='utf-8') as f:r=evaluate(json.load(f,object_pairs_hook=strict,parse_constant=constant))
  print(json.dumps(r,indent=2));return 1 if any(x['state'] in ('blocked','unverified') for x in r['milestones']) else 0
 except (ValueError,OSError,TypeError,RecursionError) as exc:print(json.dumps({'error':str(exc),'activation_authorized':False}),file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())
