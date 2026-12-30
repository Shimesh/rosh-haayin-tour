# 6.5: the square of the veteran shopping centre (Shabazi / Marvad HaKsamim), after the 2026 aerial photograph (GovMap) and Street View (Jan 2012, the only year there):
# a paved square with a round fountain, not a natural pond; its lawns, trees and the lamps with white globes. The lamps stand where the municipal GIS has them.
from shapely.geometry import Polygon,Point
_q5=Polygon([(-1734.5,31),(-1722,13.5),(-1716,7.5),(-1706,11),(-1689,19.5),(-1682,28),(-1684,37),(-1697,56),(-1712,79),(-1717,78),(-1711.5,66),(-1716.5,56.5),(-1723,47),(-1726,36)]);_all5=Polygon([(-1752,57),(-1734.5,30),(-1716,6),(-1706,10),(-1682,24),(-1681,38),(-1714,83),(-1725,82),(-1742,66)])
C['water']['lake']=[l for l in C['water']['lake'] if not _all5.contains(Point(sum(l[1::2])/len(l[1::2]),sum(l[2::2])/len(l[2::2])))]
_n5=[0,0,0]
for (i,j),t in T.items():
    k=len(t['t']);t['t']=[q for q in t['t'] if not _all5.contains(Point(i*S+q[0]/10,j*S+q[1]/10))];_n5[0]+=k-len(t['t'])
    for q in t['l']:
        if _q5.contains(Point(i*S+q[0]/10,j*S+q[1]/10)): q[3:]=[2];_n5[1]+=1
    # the bakery at no. 26 has its signs over the arches and a glass pavilion, not a small shop front on the pillar
    k=len(t.get('o',[]));t['o']=[v for v in t.get('o',[]) if not(v[4]=='מאפיית הכפר' and math.dist((i*S+v[0]/10,j*S+v[1]/10),(-1780,54))<6)];_n5[2]+=k-len(t['o'])
# ficus by the street, casuarinas by the old council house, the two big trees in the south
for x,y,k,s_ in [(-1746,60,8,1.2),(-1740,57,8,1.2),(-1744,51.5,8,1.15),(-1728.4,37.5,0,1.25),(-1727.5,49,0,1.05),(-1722.4,53.3,0,1.2),(-1717.2,57.8,0,1.0),(-1710.6,71.6,0,1.2),(-1709,65.3,0,.7),(-1701.2,57.3,4,1.1),(-1713,20.8,8,1.12),(-1702.4,19.8,8,1.0),(-1696.3,27.3,0,.75)]: tree(x,y,k,s_)
print('square 6.5: trees out, globe lamps, fronts',_n5)
