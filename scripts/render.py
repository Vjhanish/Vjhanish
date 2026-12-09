"""Generate self-contained profile art. Demo mode never impersonates real activity."""
import argparse, datetime as dt, json, math, os, random, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets'
BG=(7,13,29); INK='#e8f2ff'; MUT='#8ca9ca'; CY='#68f4de'; PUR='#a98bff'
def font(n,b=False):
    for p in ([ '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf'] if b else ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf']):
        if Path(p).exists(): return ImageFont.truetype(p,n)
    return ImageFont.load_default(size=n)
def text(d,xy,s,n=16,c=INK,b=False): d.text(xy,s,font=font(n,b),fill=c)
def base(w,h):
    im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/max(1,h-1); d.line((0,y,w,y),fill=(int(8+7*t),int(15+7*t),int(31+15*t)))
    for x in range(24,w,32): d.line((x,0,x,h),fill='#111e34')
    for y in range(16,h,32): d.line((0,y,w,y),fill='#111e34')
    d.rounded_rectangle((2,2,w-3,h-3),radius=20,outline='#29415e',width=2)
    return im,d
def shade(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def box(d,x,y,a,b,h,c):
    # Orthographic isometric cuboid, top, left and right faces.
    p=[(x,y-h),(x+a,y+b-h),(x,y+2*b-h),(x-a,y+b-h)]
    d.polygon([p[3],p[2],(x,y+2*b),(x-a,y+b)],fill=shade(c,.53))
    d.polygon([p[1],p[2],(x,y+2*b),(x+a,y+b)],fill=shade(c,.76))
    d.polygon(p,fill=c,outline=shade(c,1.18)); d.line([p[3],p[2],p[1]],fill=shade(c,1.13),width=1)
def hero():
    im,d=base(1200,440)
    # Decorative perspective circuit board and stacked 3D processor.
    for j in range(11):
        x=878+(j-5)*29; y=263+abs(j-5)*5
        d.line([(x,y),(x+55,y+29),(x+115,y+29)],fill='#275671',width=2)
        d.ellipse((x+112,y+26,x+118,y+32),fill=CY)
    for y,a,b,h,c in [(269,209,80,20,(26,63,100)),(254,181,68,22,(47,89,142)),(232,145,56,28,(74,126,192)),(205,110,43,38,(39,177,168)),(166,76,29,32,(111,239,222))]: box(d,899,y,a,b,h,c)
    # Pins and glowing core.
    for i in range(9):
        x=762+i*17; y=249+i*7
        d.line((x,y,x-12,y+9),fill='#85d9ef',width=3)
    d.polygon([(899,118),(925,128),(899,138),(873,128)],fill='#e6fffb')
    for r in (91,119,151): d.arc((899-r,155-r*.48,899+r,155+r*.48),190,345,fill='#68b9d8',width=2)
    text(d,(56,42),'H J   /   N E U R A L   L A B',18,CY,True)
    text(d,(54,104),'HANISH J',78,INK,True); text(d,(57,195),'AI DEVELOPER',40,INK,True)
    text(d,(58,281),'B.E. ARTIFICIAL INTELLIGENCE & MACHINE LEARNING',18,CY,True)
    text(d,(58,321),'Building useful AI for real-world problems.',22,MUT)
    d.line((58,378,650,378),fill='#33506f',width=2)
    text(d,(58,392),'@Vjhanish     •     TAMIL NADU, INDIA',15,MUT)
    text(d,(819,401),'NEURAL CORE / CONCEPT ART',13,MUT)
    im.save(OUT/'hero.png')
def calendar(demo):
    if demo:
        rng=random.Random(14); today=dt.date.today(); start=today-dt.timedelta(days=363)
        start-=dt.timedelta(days=(start.weekday()+1)%7)
        weeks=[]
        while start<=today:
            week=[]
            for _ in range(7):
                if start>today: break
                week.append({'date':str(start),'weekday':(start.weekday()+1)%7,'contributionCount':rng.choice([0,0,0,1,2,3,5,8,12])}); start+=dt.timedelta(days=1)
            weeks.append({'contributionDays':week})
        return weeks
    token=os.environ.get('GITHUB_TOKEN');
    if not token: raise RuntimeError('GITHUB_TOKEN is required (or use --demo).')
    query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date weekday contributionCount}}}}}}'
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'Vjhanish'}}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'Vjhanish-profile-renderer'})
    with urllib.request.urlopen(req,timeout=45) as response: payload=json.load(response)
    if payload.get('errors'): raise RuntimeError(str(payload['errors']))
    return payload['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
def grid(weeks): return {(i,day['weekday']):day['contributionCount'] for i,w in enumerate(weeks) for day in w['contributionDays']}
def skyline(weeks,demo):
    g=grid(weeks); im,d=base(1200,435); peak=max(g.values(),default=0); total=sum(g.values()); active=sum(v>0 for v in g.values());
    text(d,(32,24),'01  /  CONTRIBUTION CITY',24,INK,True); text(d,(33,60),'DEMO DATA — RUN WORKFLOW TO PERSONALIZE' if demo else 'GITHUB CONTRIBUTION CALENDAR / LAST YEAR',14,CY)
    # Week/weekday axes projected in two oblique directions; far to near.
    for i,j in sorted(g,key=lambda q:q[0]+q[1]):
        v=g[i,j]; x=90+i*17+j*9; y=144+i*2+j*15
        c=(31,49,73) if not v else (int(43+95*math.sqrt(v/max(peak,1))),int(110+125*math.sqrt(v/max(peak,1))),int(148+65*math.sqrt(v/max(peak,1))))
        h=5 if not v else 10+int(73*math.sqrt(v/max(peak,1)))
        box(d,x,y,9,5,h,c)
    d.line((33,369,1167,369),fill='#34506b',width=1)
    text(d,(33,385),f'{total:,} contributions    /    {active} active days    /    {peak} peak day' if not demo else 'Illustrative skyline • no personal statistics shown',20,INK,True)
    im.save(OUT/'contribution-city.png')
    im,d=base(1200,190); text(d,(32,19),'02  /  ACTIVITY TELEMETRY',23,INK,True)
    for i,(title,value) in enumerate([('CONTRIBUTIONS',total),('ACTIVE DAYS',active),('PEAK DAY',peak),('WEEKS TRACKED',len(weeks))]):
        x=32+i*288; d.rounded_rectangle((x,66,x+270,165),radius=12,fill='#14243d',outline='#385572',width=1); text(d,(x+14,78),title,13,MUT); text(d,(x+14,104),'—' if demo else f'{value:,}',35,CY,True)
    if demo: text(d,(825,25),'AWAITING LIVE GITHUB DATA',14,MUT)
    im.save(OUT/'telemetry.png')
    days=sorted((d for w in weeks for d in w['contributionDays']),key=lambda d:d['date']); vals=[d['contributionCount'] for d in days]; recent=vals[-30:]; streak=best=0
    for v in vals:
        streak=streak+1 if v else 0; best=max(best,streak)
    current=0
    for v in reversed(vals[:-1] if vals and not vals[-1] else vals):
        if not v: break
        current+=1
    im,d=base(1200,290); text(d,(32,19),'03  /  30-DAY ACTIVITY SIGNAL',23,INK,True); text(d,(32,52),'DEMO DATA — NOT YOUR ACTIVITY' if demo else 'Daily contributions / most recent 30 calendar days',13,CY)
    top=max(recent+[1]); x0=45; bottom=225
    for k in range(4):
        y=bottom-k*44; d.line((x0,y,780,y),fill='#2c435c',width=1)
    for i,v in enumerate(recent):
        x=x0+i*24; h=max(2,round(v/top*130)); d.rounded_rectangle((x,bottom-h,x+16,bottom),radius=3,fill=CY if v else '#293b56')
    text(d,(45,239),'30 days ago',13,MUT); text(d,(710,239),'Today',13,MUT)
    for y,label,v in [(76,'CURRENT STREAK',current),(164,'LONGEST STREAK',best)]:
        d.rounded_rectangle((824,y,1167,y+76),radius=12,fill='#14243d',outline='#385572'); text(d,(840,y+9),label,13,MUT); text(d,(840,y+28),'—' if demo else f'{v} days',27,CY,True)
    im.save(OUT/'activity-signal.png')
def arcade(weeks,demo,theme,kind='snake'):
    g=grid(weeks); cols=len(weeks); size=17; w=1000; h=206; ox=(w-cols*size)//2; oy=54
    colors={'neon':('#83e377','#37a96b','#192e2c'),'violet':('#d3b1ff','#8461d1','#292739'),'gold':('#ffcf72','#c38737','#332d27')}; head,body,dim=colors[theme]
    path=[(i,j) for i in range(cols) for j in (range(7) if i%2==0 else range(6,-1,-1))]
    def pos(p): return (ox+p[0]*size+size//2,oy+p[1]*size+size//2)
    bg='#0b1622'; im=Image.new('RGB',(w,h),bg); d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=16,outline='#314756',width=2)
    text(d,(22,15),'SNAKE / '+theme.upper() if kind=='snake' else 'MAZE CHASE / GOLD',20,head,True)
    text(d,(w-260,19),'DEMO CALENDAR' if demo else '@Vjhanish / CALENDAR',13,MUT)
    for p in path:
        x,y=pos(p); d.rounded_rectangle((x-7,y-7,x+7,y+7),radius=3,fill=dim)
    d.line((22,180,w-22,180),fill='#314756'); static=im.copy(); frames=[]; score=0; length=4
    from PIL import ImageColor
    palette=Image.new('P',(1,1)); rgb=[ImageColor.getrgb(c) for c in (bg,'#314756',INK,MUT,'white','black',head,body,dim,'#ffd166','#ef8b73','#ad8aff','#07131f')]; palette.putpalette([v for t in (rgb+[(0,0,0)]*(256-len(rgb))) for v in t])
    remaining={p for p,v in g.items() if v>0}
    for k,p in enumerate(path):
        if p in remaining: remaining.remove(p); score+=1; length=min(22,4+score//3)
        frame=static.copy(); d=ImageDraw.Draw(frame)
        for q in remaining:
            x,y=pos(q); r=3 if g[q]<5 else 5; d.ellipse((x-r,y-r,x+r,y+r),fill=body); d.ellipse((x-1,y-2,x+1,y),fill=head)
        x,y=pos(p); prev=path[max(0,k-1)]; dx,dy=p[0]-prev[0],p[1]-prev[1]
        if not dx and not dy: dy=1
        if kind=='snake':
            trail=[pos(q) for q in path[max(0,k-length+1):k+1]]
            if len(trail)>1:
                d.line(trail,fill='#07131f',width=16,joint='curve'); d.line(trail,fill=body,width=12,joint='curve')
                for tx,ty in trail: d.ellipse((tx-6,ty-6,tx+6,ty+6),fill=body)
                d.line(trail,fill=head,width=3,joint='curve')
            d.ellipse((x-8,y-8,x+8,y+8),fill=head,outline='#07131f',width=1)
            for sign in (-1,1):
                ex=x+dx*3-dy*sign*3; ey=y+dy*3+dx*sign*3; d.ellipse((ex-1,ey-1,ex+1,ey+1),fill='#07131f')
        else:
            angle={(1,0):0,(0,1):90,(-1,0):180,(0,-1):270}[(dx,dy)]; mouth=18 if k%2 else 40
            d.pieslice((x-8,y-8,x+8,y+8),angle+mouth,angle+360-mouth,fill=head)
            for lag,c in [(9,'#ef8b73'),(17,'#ad8aff')]:
                gx,gy=pos(path[max(0,k-lag)]); d.rounded_rectangle((gx-6,gy-7,gx+6,gy+6),radius=4,fill=c); d.ellipse((gx-4,gy-3,gx-1,gy),fill='white'); d.ellipse((gx+1,gy-3,gx+4,gy),fill='white')
        text(d,(22,185),f'FOOD {score:03d}   /   {len(remaining):03d} LEFT',12,INK,True); text(d,(w-275,185),'PREVIEW  /  SLOW CALENDAR RUN',12,MUT)
        frames.append(frame.quantize(palette=palette,dither=Image.Dither.NONE))
    durations=[200]*len(frames); durations[0]=500; durations[-1]=1600
    frames[0].save(OUT/f'{kind}-{theme}.gif',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1)
def orbit():
    # Rotating three-dimensional point cloud, perspective projection and depth ordering.
    pts=[]
    for i in range(100):
        y=1-2*(i+.5)/100; r=math.sqrt(1-y*y); a=i*math.pi*(3-math.sqrt(5)); pts.append((r*math.cos(a),y,r*math.sin(a)))
    edges=[(i,j) for i,p in enumerate(pts) for j,q in enumerate(pts) if j>i and sum((a-b)**2 for a,b in zip(p,q))<.19]
    frames=[]
    for k in range(48):
        im,d=base(960,310); a=k*math.tau/48; coords=[]
        for x,y,z in pts:
            x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a)
            y,z=y*.94-z*.342,y*.342+z*.94; p=123/(1.22-z*.25); coords.append((748+x*p,155+y*p,z))
        for i,j in sorted(edges,key=lambda e:coords[e[0]][2]+coords[e[1]][2]):
            x,y,z=coords[i]; X,Y,Z=coords[j]; t=(z+Z+2)/4; d.line((x,y,X,Y),fill=(int(30+55*t),int(65+125*t),int(104+110*t)),width=1 if t<.65 else 2)
        for x,y,z in sorted(coords,key=lambda p:p[2]):
            t=(z+1)/2; r=1.5+2.5*t; d.ellipse((x-r,y-r,x+r,y+r),fill=(int(65+105*t),int(108+140*t),int(155+90*t)))
        text(d,(40,37),'NEURAL FIELD / 3D STUDY',18,CY,True); text(d,(40,89),'Learn. Build.',42,INK,True); text(d,(40,139),'Iterate.',42,INK,True)
        text(d,(42,213),'Rotating perspective-projected network',16,MUT); text(d,(42,239),'Concept visualization • not a trained model',14,MUT)
        frames.append(im)
    frames[0].save(OUT/'neural-orbit.gif',save_all=True,append_images=frames[1:],duration=120,loop=0,optimize=True,disposal=2)
def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--demo',action='store_true'); args=parser.parse_args(); OUT.mkdir(exist_ok=True)
    weeks=calendar(args.demo)
    if not weeks or any(len(w['contributionDays'])>7 for w in weeks) or len(weeks)>54: raise ValueError('Unexpected calendar shape')
    hero(); orbit(); skyline(weeks,args.demo)
    for t in ('neon','violet','gold'): arcade(weeks,args.demo,t)
    arcade(weeks,args.demo,'gold','chase')
if __name__=='__main__': main()
