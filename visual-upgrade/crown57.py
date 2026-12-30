# 5.7: the trees of the veteran quarters where the 2026 aerial photograph shows them, instead of guesses
_G=np.load('src2/crown57.npz');_K=json.load(open('src2/crown57.json'));_qz=unary_union([Polygon(np.array(h[3]).reshape(-1,2)).buffer(0) for h in C['hoods'] if h[0] in ('אביב','צה"ל','שבזי','רמב"ם')])
_own=unary_union([_nz]+[LineString([q[0][k:k+2] for k in range(0,len(q[0]),2)]).buffer(12) for q in C['hs'] if len(q[0])>3]);_qz=_qz.difference(_own);prepare(_qz)
def _cell(x,y):
    X,Y=round(x/200)*200,round(y/200)*200;k=f'{X}_{Y}'
    if k not in _G: return 2
    return _GM[k][min(399,max(0,int((Y+100-y)*2)))][min(399,max(0,int((x-X+100)*2)))]
_GM={k:_G[k] for k in _G.files}
_hp=[];_c=[0,0,0]
for (i,j),t in T.items():
    if _qz.distance(box(i*S,j*S,i*S+S,j*S+S))>5: continue
    for b in t['b']:_hp.append(Polygon(np.array(b[2]).reshape(-1,2)/10+[i*S,j*S]).buffer(0))
_ht=STRtree(_hp);_old=[]
for (i,j),t in T.items():
    if not _qz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    o=[]
    for q in t['t']:
        x,y=i*S+q[0]/10,j*S+q[1]/10
        if not contains_xy(_qz,x,y): o.append(q);continue
        g=_cell(x,y)
        if g>=2 or g==1 and q[2] in (5,6,7): o.append(q);_c[1]+=1;continue     # no picture there; or a shrub on ground that is green
        _c[0]+=1
        if q[2] in (0,1,2,3,8): _old.append((x,y,q[2]))
    t['t']=o
_r7=[(LineString(np.array(e[4]).reshape(-1,2)/10),[2.4,2.7,3,3.4][e[2]]) for e in C['edges'] if len(e[4])>3];_t7=STRtree([r[0] for r in _r7])
_road=lambda p,m:any(_r7[q][0].distance(p)<_r7[q][1]+m for q in _t7.query(p.buffer(5)))
_ot=STRtree([Point(p[:2]) for p in _old])
for x,y,r in _K:
    if not contains_xy(_qz,x,y): continue
    p=Point(x,y)
    if _road(p,.35) or any(_hp[q].distance(p)<.25 for q in _ht.query(p.buffer(1))): continue
    n=_ot.query_nearest(p,max_distance=2.6);k=_old[int(n[0])][2] if len(n) and r<4 else None
    if k in (1,2): tree(x,y,k,{1:min(1.2,max(.6,r*.8)),2:min(1.15,max(.75,r/3))}[k])
    elif r>=3: tree(x,y,8,min(1.4,r*2/8.6))
    elif r>=1.5: tree(x,y,0,max(.55,r*2/5.6))
    else: tree(x,y,4 if r>1.15 else 5,max(.5,r*2/3.3))
    _c[2]+=1
print('crowns: guessed off',_c[0],'kept',_c[1],'from the photograph',_c[2])
_tr7=[]
for (i,j),t in T.items():
    if not _qz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    for q in t['g']:
        if q[0] in('road','lane','laneb'):
            V=np.array(q[1],float).reshape(-1,2)/10+[i*S,j*S]
            for a in np.array(q[2]).reshape(-1,3):
                p=Polygon(V[a])
                if p.is_valid and p.area>.05:_tr7.append(p)
_rr=STRtree(_tr7);_k7=0
for (i,j),t in T.items():
    if not _qz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    n=len(t['t']);t['t']=[q for q in t['t'] if not len(_rr.query(Point(i*S+q[0]/10,j*S+q[1]/10).buffer(.2),'intersects'))];_k7+=n-len(t['t'])
print('off the road',_k7)
