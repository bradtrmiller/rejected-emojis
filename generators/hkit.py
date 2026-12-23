"""Vector hand builder: every hand is made of simple limbs, so any finger can be moved, bent or recoloured."""
from kit import *
Y='#ffc928'; YD='#a86400'
def _p(x,y,l,a): t=math.radians(a); return round(x+l*math.sin(t)),round(y-l*math.cos(t))
def cre(d,w=9,o=.55,c=YD): return ln(d,w,c,o)
FB=((-122,10,212,-8),(-41,-14,250,-2),(42,-10,232,5),(122,26,170,13))   # index, middle, ring, little: x, y, length, angle
def openh(c=Y,dk=None,ang=None,up='1111',thumb=(-296,30),wrist=True,back=False,ln_=None,tw=104,fw=92,thumb_in=False,lob=None):
    """hand pointing up, thumb on the left. up: 1 = straight finger, 0 = folded finger"""
    dk=dk or shade(c,-.42); els=[]; seams=''
    ang=ang or [f[3] for f in FB]
    for i,(x,y,l,_) in enumerate(FB):
        if up[i]=='1':
            X,Y_=_p(x,y,l*(ln_[i] if ln_ else 1),ang[i]); els.append((f'M{x} {y+60}L{x} {y}L{X} {Y_}',fw))
    els.append('M-168 20Q-160-50-90-50H96Q172-40 168 50C166 130 160 190 146 250Q124 350 0 350T-140 250C-156 190-166 110-168 20Z')
    if wrist: els.append('M-120 250C-112 310-116 350-124 400Q0 440 124 400C116 350 118 310 130 250Z')
    if thumb and not thumb_in: els.append((f'M-70 220Q-200 190 {thumb[0]} {thumb[1]}',tw))
    s=un(c,*els,dk=dk,w=15,y=(-340,430),k=.13)
    for i in range(3):
        if up[i]=='1' and up[i+1]=='1':
            xa=(FB[i][0]+FB[i+1][0])/2; ya=(FB[i][1]+FB[i+1][1])/2; s+=cre(f'M{xa:.0f} {ya-30:.0f}V{ya+34:.0f}',8,.45,dk)
    if back: s+=''.join(cre(f'M{_p(x,y,l*.5,a)[0]-16} {_p(x,y,l*.5,a)[1]}q16-8 32 0',7,.35,dk) for i,((x,y,l,_),a) in enumerate(zip(FB,ang)) if up[i]=='1')
    elif all(u=='1' for u in up): s+=cre('M-100 250Q-20 220-10 90M-120 110Q-20 60 110 80M-110 170Q0 130 120 170',8,.35,dk)
    for i in range(4):
        if up[i]=='0':
            x=FB[i][0]; s+=bd(rr(x-43,-62+(12 if i in(0,3) else 0),86,160,42),shade(c,.16),c,shade(c,-.1),dk=dk,w=9)+cre(f'M{x-20} {82 if i in(0,3) else 74}q20 14 40 0',7,.4,dk)
    if thumb_in: s+=bd('M-176 130C-170 60-100 70-50 96L54 118Q104 134 96 176Q84 214 30 206L-50 198C-80 260-130 270-150 240Q-176 200-176 130Z',shade(c,.18),c,shade(c,-.1),dk=dk,w=11)+hl('M20 140Q50 146 62 160',8,.5,2)
    return s
def fist(c=Y,dk=None,thumb=True):
    """fist seen from the front, knuckles up"""
    dk=dk or shade(c,-.42)
    s=un(c,'M-168-60Q-160-110-90-110H100Q170-110 172-40C176 60 170 130 130 190Q100 220 0 220T-130 180C-164 130-168 40-168-60Z','M-128 150C-116 220-120 290-128 350Q0 390 128 350C120 290 118 220 134 150Z',dk=dk,w=15,y=(-160,390),k=.13)
    for i,x in enumerate((-126,-42,42,126)): s+=bd(rr(x-44,-150+(8 if i in(0,3) else 0),88,190,42),shade(c,.16),c,shade(c,-.12),dk=dk,w=10)
    if thumb: s+=bd('M-186 50C-184-12-130-14-90 6L64 36Q112 54 100 98Q84 134 30 124L-56 114C-80 170-130 184-160 150Q-186 116-186 50Z',shade(c,.18),c,shade(c,-.1),dk=dk,w=11)
    return s
def point(c=Y,dk=None,thumb='in',up=False,L=330):
    """side view of a hand pointing right (index finger out)"""
    dk=dk or shade(c,-.42)
    els=[(f'M-40-74L{L}-74',94),'M-230-96C-160-130-60-140 60-118Q110-60 90 60Q70 164-60 170C-130 174-190 150-230 130Z','M-190-104C-260-90-300-90-350-98Q-380 20-350 134C-300 122-260 124-190 140Z']
    if thumb=='up': els.append(('M-110-60Q-60-160-90-270',102))
    s=un(c,*els,dk=dk,w=15,y=(-280,170),k=.13)
    for i,(y,w) in enumerate(((6,78),(76,72),(138,62))): s+=bd(rr(-60-i*8,y-34,178-i*14,w,36),shade(c,.16),c,shade(c,-.1),dk=dk,w=9)
    if thumb=='in': s+=bd('M-170-90C-120-130-40-100 20-60Q56-30 30 0Q0 18-40-6L-90-26Z',shade(c,.18),c,shade(c,-.08),dk=dk,w=10)
    return s
cuff=lambda c,x=0,y=430,w=250,h=90:bd(rr(x-w//2,y-20,w,h,24),shade(c,.2),c,shade(c,-.2),w=10)
mot=lambda *d,c='#8a94a2',w=22:''.join(ln(q,w,c) for q in d)
if __name__=='__main__':
    F.clear(); e=lambda n,*p:emo(n,*p)
    e('t-open',at(openh(),500,460,1)); e('t-back',at(openh(back=True),500,460,1)); e('t-l',at(openh(up='1000',thumb=(-310,60)),500,460,1))
    e('t-scout',at(openh(up='1110',thumb_in=True),500,460,1)); e('t-spock',at(openh(ang=(-16,-12,12,18)),500,460,1)); e('t-fist',at(fist(),500,420,1.2)); e('t-point',at(point(),480,500,1.1)); e('t-gun',at(point(thumb='up'),480,560,1.1))
    save('build/hand-samples')
