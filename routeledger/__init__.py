import math,hashlib,json
def dist(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def route_length(depot,stops,order):
 pts=[depot]+[stops[i]['xy'] for i in order]+[depot]
 return sum(dist(pts[i],pts[i+1]) for i in range(len(pts)-1))
def nearest(depot,stops):
 left=set(range(len(stops)));order=[];cur=depot
 while left:
  nxt=min(left,key=lambda i:dist(cur,stops[i]['xy']));order.append(nxt);left.remove(nxt);cur=stops[nxt]['xy']
 return order
def two_opt(depot,stops,order):
 best=order[:];improved=True
 while improved:
  improved=False
  for i in range(len(best)-1):
   for j in range(i+2,len(best)):
    cand=best[:i]+best[i:j+1][::-1]+best[j+1:]
    if route_length(depot,stops,cand)+1e-9<route_length(depot,stops,best):
     best=cand;improved=True
 return best
def plan(depot,stops,capacity,speed=30):
 if sum(s['kg'] for s in stops)>capacity: raise ValueError('over capacity')
 order=two_opt(depot,stops,nearest(depot,stops))
 km=route_length(depot,stops,order)
 audit=hashlib.sha256(json.dumps([stops[i]['id'] for i in order]).encode()).hexdigest()[:16]
 return {'order':[stops[i]['id'] for i in order],'km':round(km,2),'minutes':round(km/speed*60),'audit':audit}
DEMO=[{'id':'A','xy':(3,4),'kg':2},{'id':'B','xy':(6,0),'kg':3},{'id':'C','xy':(6,8),'kg':1},{'id':'D','xy':(0,8),'kg':2},{'id':'E','xy':(9,4),'kg':4}]
if __name__=='__main__':
 print(plan((0,0),DEMO,20))
