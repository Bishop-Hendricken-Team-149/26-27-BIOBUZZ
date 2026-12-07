import math, json
FW=(32.0,324.0); FR=48.0; M6=(-107.71,264.90); ARM=61.175; CR=36.0; T=5.5
def rw(a): return (M6[0]+ARM*math.cos(math.radians(a)), M6[1]+ARM*math.sin(math.radians(a)))
def gap_at(a): return math.dist(FW,rw(a))-FR-CR
def rest_for_gap(g):
    lo,hi=88.0,104.96
    for _ in range(60):
        m=(lo+hi)/2
        if gap_at(m)>g: hi=m
        else: lo=m
    return (lo+hi)/2
def rect_d(p,H,th,s0,s1):
    ux,uz=math.sin(th),math.cos(th); nx,nz=uz,-ux
    dx,dz=p[0]-H[0],p[1]-H[1]; s=dx*ux+dz*uz; n=dx*nx+dz*nz
    return math.hypot(max(s0-s,0,s-s1),max(abs(n)-T/2,0))
def touch_station(xc,R,H,th):     # where a ball rising at x = xc first meets the plate's underside (infinite face)
    return (xc-H[0]-(T/2+R)*math.cos(th))/math.sin(th)
def evaluate(H,s0,s1,rest_a):
    fs=FW[0]-FR; rs_=rw(rest_a)[0]+CR; g=gap_at(rest_a)
    r={"ride_pollen_min":1e9,"ride_nectar_min":1e9,"root_margin_min":1e9,"top_z":-1e9,"low_z":1e9,"wheel_clear":1e9}
    for L in range(62,73,2):
        th=math.radians(90-L); ux,uz=math.sin(th),math.cos(th); nx,nz=uz,-ux
        for s in (s0,s1):
            for k in (-1,1):
                z=H[1]+s*uz+k*T/2*nz; r["top_z"]=max(r["top_z"],z); r["low_z"]=min(r["low_z"],z)
        for PD in (70.12,71.12,72.12):
            R=PD/2; xc=fs-R+0.5      # sprung counter-wheel: the ball opens it to its own size; ~1 mm squeeze, centre 0.5 mm forward
            st=touch_station(xc,R,H,th)
            r["ride_pollen_min"]=min(r["ride_pollen_min"],s1-st); r["root_margin_min"]=min(r["root_margin_min"],st-s0)
        Rn=91.95/2; st=touch_station(fs-Rn,Rn,H,th)
        r["ride_nectar_min"]=min(r["ride_nectar_min"],s1-st); r["root_margin_min"]=min(r["root_margin_min"],st-s0)
        for k in range(13):
            aa=rest_a+k*(128.5-rest_a)/12; r["wheel_clear"]=min(r["wheel_clear"],rect_d(rw(aa),H,th,s0,s1)-CR)
    r={k:round(v,1) for k,v in r.items()}
    r["ok"]=(r["ride_pollen_min"]>=12 and r["root_margin_min"]>=5 and r["top_z"]<=450 and r["low_z"]>=362 and r["wheel_clear"]>=3)
    return r
if __name__=="__main__":
    print("current:", evaluate((-116.0,382.0),6.0,60.0,104.96))
    res=[]
    for g in (67.5,):
        ra=rest_for_gap(g)
        for hx10 in range(-1200,-899,10):
            for hz10 in range(3700,4101,10):
                hx,hz=hx10/10,hz10/10
                for s0 in range(-40,11,2):
                    for s1 in range(s0+40,s0+101,2):
                        r=evaluate((hx,hz),s0,s1,ra)
                        if r["ok"]:
                            # prefer: short plate, long pollen ride, moderate nectar ride, hinge near the old one (fewer moved parts)
                            score=min(r["ride_pollen_min"],25)-0.15*(s1-s0)+0.3*min(r["wheel_clear"],10)-0.05*math.dist((hx,hz),(-116,382))
                            res.append([round(score,2),g,round(ra,2),hx,hz,s0,s1,r])
    res.sort(key=lambda t:-t[0]); print(len(res),"feasible")
    for b in res[:10]: print(b)
    # best per squeeze level, and best keeping the hinge exactly where it is
    for g in (67.5,):
        sub=[b for b in res if b[1]==g]; print("gap",g, sub[0] if sub else None)
    same=[b for b in res if b[3]==-116.0 and b[4]==382.0]; print("hinge unchanged:", same[0] if same else "none feasible")
    json.dump(res[:200],open("cad/analysis/shooter_hood/hood_search_results.json","w"))
