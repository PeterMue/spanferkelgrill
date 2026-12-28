# Independent check of cam/*.ngc: removes the tool volume from a height map of the bar and compares it with the part.
import re,math,os,numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; G=.2; X0,Y0=-65,-50
nx,ny=int(130/G)+1,int(100/G)+1; XX,YY=np.meshgrid(X0+np.arange(nx)*G,Y0+np.arange(ny)*G,indexing="ij")
H=np.where((abs(XX)<=37.5)&(abs(YY)<=22.25),21.,-9.)
def hull(dx): # flange: hull of D40 in the middle and D18 at +-26, signed distance (negative inside)
    x=abs(XX-dx); y=abs(YY); s=11/26; c=math.sqrt(1-s*s); t=(x*c-y*s)  # position along the common tangent
    return np.where(t<=0,np.hypot(x,y)-20,np.where(t>=26*c,np.hypot(x-26,y)-9,x*s+y*c-20))
P=[(hull(d),np.hypot(XX-d,YY),np.minimum(np.hypot(XX-d-26,YY),np.hypot(XX-d+26,YY))) for d in (0,)]
tools={27:(4,0),29:(3,0),10:(2,45)}; bad=0
for k in range(1,4):
    pos=[0,0,60.]; tl=None; mode=0; cyc=None; pts=[]; S=0
    for ln in open(f"{ROOT}cam/100{k}.ngc"):
        ln=re.sub(r"\(.*?\)","",ln); w=re.findall(r"([A-Z])(-?[\d.]+)",ln)
        if not w or "G53" in ln: continue
        g=[float(b) for a,b in w if a=="G"]; v={a:float(b) for a,b in w if a not in "GNM"}
        if "T" in v: tl=int(v["T"])
        for q in g:
            if q in (0,1,2,3): mode=int(q); cyc=None
            elif q in (81,83): cyc=dict(v)
            elif q==80: cyc=None
            elif q in (17,18,19): plane=q
        if cyc is not None:
            if "X" in v or "Y" in v or 81 in g or 83 in g:
                cyc.update(v); x,y=v.get("X",pos[0]),v.get("Y",pos[1]); pts+= [(0,x,y,cyc["R"])]+[(1,x,y,z) for z in np.arange(cyc["R"],cyc["Z"],-.2)]+[(1,x,y,cyc["Z"]),(0,x,y,25.)]; pos=[x,y,25.]
            continue
        if not {"X","Y","Z","I","J","K"}&set(v): continue
        e=[v.get(a,pos[i]) for i,a in enumerate("XYZ")]
        if mode in (0,1):
            n=max(1,int(math.dist(pos,e)/.15)); pts+=[(mode,*[pos[i]+(e[i]-pos[i])*t/n for i in range(3)]) for t in range(1,n+1)]
        else:
            a,b,c,ca,cb={17:(0,1,2,"I","J"),18:(2,0,1,"K","I"),19:(1,2,0,"J","K")}[plane]
            A,B=pos[a]+v.get(ca,0),pos[b]+v.get(cb,0); r=math.hypot(pos[a]-A,pos[b]-B); assert abs(r-math.hypot(e[a]-A,e[b]-B))<.02,ln
            t0=math.atan2(pos[b]-B,pos[a]-A); t1=math.atan2(e[b]-B,e[a]-A); sw=(t1-t0)%(2*math.pi) if mode==3 else -((t0-t1)%(2*math.pi))
            if abs(sw)<1e-6: sw=2*math.pi if mode==3 else -2*math.pi
            n=max(2,int(abs(sw)*r/.15))
            for t in range(1,n+1):
                q=[0,0,0]; q[a]=A+r*math.cos(t0+sw*t/n); q[b]=B+r*math.sin(t0+sw*t/n); q[c]=pos[c]+(e[c]-pos[c])*t/n; pts.append((1,*q))
        pos=e
    R,ang=tools[tl]; m=int(R/G)+1; gx,gy=np.meshgrid(np.arange(-m,m+1)*G,np.arange(-m,m+1)*G,indexing="ij"); vol=0; mx=0; g0=0; ext=[9e9,-9e9,9e9]; head=0; win=[]
    for md,x,y,z in pts:
        if z<30: ext=[min(ext[0],x-R),max(ext[1],x+R),min(ext[2],z)]
        if z<7.5: head=max(head,max(R+3-math.hypot(x-t,y) for t in (-26,26)))
        i,j=round((x-X0)/G),round((y-Y0)/G)
        if z>=20.05 or i-m<0 or j-m<0 or i+m>=nx or j+m>=ny: continue
        rr=np.hypot(gx+X0+i*G-x,gy+Y0+j*G-y); h=H[i-m:i+m+1,j-m:j+m+1]; f=np.where(rr<=R,z+rr*math.tan(math.radians(ang)),99.); d=np.maximum(h-np.maximum(f,-9),0)*(h>-8.9); q=d.sum()*G*G
        vol+=q; win.append(q); g0+=q if md==0 else 0; np.minimum(h,np.where(h>-8.9,f,h),out=h)
    peak=max(np.convolve(win,np.ones(20),"valid"))/3 if len(win)>20 else 0
    print(f"100{k} T{tl}: removed {vol/1000:5.1f} cm3, peak section {peak:4.1f} mm2, cut on rapid {g0:.2f}, X {ext[0]:.1f}..{ext[1]:.1f}, Zmin {ext[2]:.2f}"+f", overlap with M6 screws up to 7 mm {max(head,0):.2f}"); bad+=g0>.01 or head>0 or ext[0]<-51 or ext[1]>51
E=.3
for n,(h,r,q) in enumerate(P,1):
    boss=(r<15-E)&(r>10.1+.5+E+.2); fl=(h<-E)&(r>15+E)&(q>2.75+E); bore=r<10.1-E; ho=q<2.1-E
    a,b=H[boss]-18,H[fl]-8; print(f"bearing {n}: boss top {a.min():+.2f}..{a.max():+.2f}, flange {b.min():+.2f}..{b.max():+.2f}, bore bottom {H[bore].max():.2f}")
    wall=(r>15+E)&(r<15+3)&(h<-E); out=(h>E)&(h<5)&(abs(YY)<22); print("   beside boss",round(H[wall].max(),2),"| beside flange",round(H[out].max(),2)); bad+=max(abs(a).max(),abs(b).max())>.05 or H[bore].max()>0 or H[out].max()>0 or H[wall].max()>8.05
free=(P[0][0]>E)&(H>-8.9); print("left over around the part, highest",round(H[free].max(),2),"mm"); print("RESULT","FAILED" if bad else "ok")
