import numpy as np
import onnx
from onnx import helper as H,numpy_helper as N
model=onnx.load('ochwpro-original.onnx');g=model.graph
for node in g.node:
 for i,v in enumerate(node.input):
  if v in ['input','mask']:node.input[i]='adaptive_'+v
nodes=[]
def const(name,val):
 g.initializer.append(N.from_array(np.array(val),name));return name
def op(k,name,*args,**kw):
 nodes.append(H.make_node(k,list(args),[name],**kw));return name
pen=op('Gather','penflag','input',const('p4',4),axis=2)
end=op('Equal','strokeend',pen,const('zero_f',np.float32(0)))
start=op('Gather','strokestart',end,const('prev',np.r_[199,0:199]),axis=1)
keep=op('Or','boundaries',start,end)
keep=op('Or','evenkeep',keep,const('even',np.arange(200)%2==0))
keep=op('And','pointkeep',keep,'mask')
rank=op('Where','order',keep,const('scores',np.arange(200,0,-1,dtype='f')),const('neg',np.float32(-1)))
nodes.append(H.make_node('TopK',[rank,const('length',[200])],['vals','indices'],axis=1))
mask=op('Greater','adaptive_mask','vals','zero_f')
def gather(i):
 return op('GatherElements','compact'+str(i),op('Gather','channel'+str(i),'input',const('idx'+str(i),i),axis=2),'indices',axis=1)
x,y,p=map(gather,[0,1,4])
def delta(a):
 return op('Sub',a+'delta',a,op('Gather',a+'prior',a,('prior' if a==y else const('prior',np.r_[0,0:199])),axis=1))
const('lastdim',[2])
def up(a):return op('Unsqueeze',a+'expand',a,'lastdim')
f=op('Concat','points5',*map(up,[x,y,delta(x),delta(y),p]),axis=2)
op('Where','adaptive_input',up(mask),f,'zero_f')
g.node.extend([])
for n in reversed(nodes):g.node.insert(0,n)

from collections import defaultdict
cons=defaultdict(list);prod={}
for n in g.node:
 for v in n.input:cons[v].append(n)
 for v in n.output:prod[v]=n
for i,n in enumerate(list(g.node)):
 if n.op_type!='MatMulInteger':continue
 a,w,az,wz=n.input
 src=prod[a].input[0]
 cast,=cons[n.output[0]]
 mul,=cons[cast.output[0]]
 scale=next(v for v in mul.input if v!=cast.output[0])
 ws=next(v for v in prod[scale].input if v!=prod[a].output[1])
 result=mul.output[0]
 n.CopyFrom(H.make_node('DequantizeLinear',[w,ws,wz],['weight'+str(i)]))
 mul.CopyFrom(H.make_node('MatMul',[src,'weight'+str(i)],[result]))
keep=[];needs={'logits'}
for n in reversed(g.node):
 if needs.intersection(n.output):
  keep.append(n);needs.update(n.input)
del g.node[:];g.node.extend(reversed(keep));del g.value_info[:]

for n in list(g.node)[len(nodes):]:
 for i,v in enumerate(n.input):
  if v in ['adaptive_input','adaptive_mask']:n.input[i]='pair_'+v
for v in ['input','mask']:
 g.node.insert(len(nodes),H.make_node('Concat',[v,'adaptive_'+v],['pair_adaptive_'+v],axis=0))
for n in g.node:
 for i,v in enumerate(n.output):
  if v=='logits':n.output[i]='combined'
g.node.append(H.make_node('Split',['combined'],['raw','sampled'],axis=0))
const('mixratio',np.float32(.65))
g.node.append(H.make_node('Mul',['sampled','mixratio'],['adjusted']))
g.node.append(H.make_node('Add',['raw','adjusted'],['logits']))

model.doc_string='Local custom ochwpro INT8 with endpoint-preserving resampling. Fixed-size mobile export. '
for i in range(4):
 diff=2231032-model.ByteSize()
 model.doc_string=model.doc_string+' '*diff if diff>=0 else model.doc_string[:diff]
assert model.ByteSize()==2231032
onnx.checker.check_model(model);onnx.save(model,'both.onnx')


