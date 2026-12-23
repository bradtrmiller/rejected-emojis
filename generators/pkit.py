"""People builder: portraits (bust) and small full-body figures (fig), made from simple editable parts."""
from hkit import *
E_='#4a240c'
def limb(d,w,c,dk=None,k=.13,y=(0,1000)): return un(c,(d,w),dk=dk,w=max(6,w*.16),y=y,k=k)
def head(c=Y,mouth='smile',eyes='dot',brow='#6a4420',dk=None,w=205,h=238,ears=True,y=420):
    dk=dk or shade(c,-.42); ink=E_ if c in(Y,) or lum(c)>.45 else '#1a0c06'
    s=(lab('ears',bd(el(500-w,y+20,38,54),shade(c,.08),c,shade(c,-.1),dk=dk,w=10)+bd(el(500+w,y+20,38,54),shade(c,.08),c,shade(c,-.1),dk=dk,w=10)) if ears else '')
    s+=lab('head',bd(f'M500 {y-h}C{500+w*1.05:.0f} {y-h} {500+w*1.08:.0f} {y-60} {500+w} {y+40}C{500+w*.92:.0f} {y+h*.72:.0f} {500+w*.5:.0f} {y+h} 500 {y+h}S{500-w*.92:.0f} {y+h*.72:.0f} {500-w} {y+40}C{500-w*1.08:.0f} {y-60} {500-w*1.05:.0f} {y-h} 500 {y-h}Z',shade(c,.22),c,shade(c,-.12),dk=dk,w=18))
    m={'smile':ln(f'M{430} {y+122}Q500 {y+180} 570 {y+122}',17,ink),'grin':bd(f'M408 {y+106}Q500 {y+126} 592 {y+106}Q580 {y+200} 500 {y+202}T408 {y+106}Z','#8a2416','#5a140c',w=5)+flat(f'M424 {y+113}Q500 {y+130} 576 {y+113}L570 {y+140}Q500 {y+152} 430 {y+140}Z','#ffffff'),'flat':ln(f'M438 {y+140}H562',17,ink),'sad':ln(f'M436 {y+160}Q500 {y+112} 564 {y+160}',17,ink),'o':bd(el(500,y+146,32,42),'#8a2416','#5a140c',w=5),'lips':bd(f'M424 {y+134}Q462 {y+104} 500 {y+122}Q538 {y+104} 576 {y+134}Q500 {y+200} 424 {y+134}Z','#f0405a','#c81a3a',w=5)+ln(f'M430 {y+135}Q500 {y+150} 570 {y+135}',6,'#8a0a24',.7),'none':''}[mouth]
    e={'dot':''.join(flat(el(x,y+4,21,28),ink)+flat(el(x-6,y-7,7,8),'#ffffff',.85) for x in(418,582)),'closed':ln(f'M388 {y+2}Q418 {y+30} 448 {y+2}M552 {y+2}Q582 {y+30} 612 {y+2}',14,ink),'happy':ln(f'M386 {y+16}Q418 {y-24} 450 {y+16}M550 {y+16}Q582 {y-24} 614 {y+16}',16,ink),'none':'','x':ln(f'M394 {y-20}l48 48m0-48l-48 48M558 {y-20}l48 48m0-48l-48 48',14,ink),'lash':''.join(flat(el(x,y+4,21,28),ink)+flat(el(x-6,y-7,7,8),'#ffffff',.85)+ln(f'M{x-s*22} {y-12}Q{x} {y-40} {x+s*25} {y-10}l{s*17} -9',10,ink) for x,s in((418,-1),(582,1)))}[eyes]
    b=ln(f'M382 {y-62}Q414 {y-86} 450 {y-66}M550 {y-66}Q586 {y-86} 618 {y-62}',15,brow) if brow else ''
    return s+lab('face',e+b+ln(f'M488 {y+72}Q500 {y+82} 512 {y+72}',11,dk,.8)+m)
def lum(c): c=c.lstrip('#'); r,g,b=[int(c[i:i+2],16)/255 for i in(0,2,4)]; return .3*r+.59*g+.11*b
def body(c,skin=Y,neck=True,x='',dk=None):
    return lab('shoulders',(limb('M500 600V760',150,shade(skin,-.06),shade(skin,-.42)) if neck else '')+bd('M90 1000C96 830 200 760 370 730Q500 840 630 730C800 760 904 830 910 1000Z',shade(c,.18),c,shade(c,-.2),dk=dk,w=20)+x)
def coat(c='#ffffff',shirt='#7ab4f0',tie='',dk=None): return body(shirt,x=tie+bd('M90 1000C96 830 200 760 360 728L470 1000Z',shade(c,.18),c,shade(c,-.1),dk=dk or shade(c,-.5),w=14)+bd('M910 1000C904 830 800 760 640 728L530 1000Z',shade(c,.18),c,shade(c,-.1),dk=dk or shade(c,-.5),w=14)+ln('M360 728L400 850L350 870L470 1000M640 728L600 850L650 870L530 1000',9,dk or shade(c,-.5),.55))
HB='#5a3418'
def hair(k='short',c=HB):
    d=shade(c,-.5)
    H={'short':'M270 440C240 230 350 130 500 130S760 230 730 440C710 390 690 330 640 290Q500 350 370 280C320 320 292 380 270 440Z',
       'side':'M268 450C220 220 360 120 520 126C700 130 770 250 732 450C716 390 700 350 670 320C560 330 450 300 400 240C380 310 300 350 268 450Z',
       'fringe':'M264 460C220 220 360 120 500 120S780 220 736 460L716 350Q500 320 284 350Z',
       'part':'M264 470C220 220 360 120 500 120S780 220 736 470C720 380 620 330 500 230C380 330 280 380 264 470Z'}
    return lab('hair',un(c,H[k],dk=d,w=16,y=(110,470),k=.24))
def long(c=HB,l=860,w=150): return lab('hair-back',un(c,f'M230 {l}C180 700 220 560 220 420C220 200 340 110 500 110S780 200 780 420C780 560 820 700 770 {l}Q700 {l+50} 640 {l-10}L360 {l-10}Q300 {l+50} 230 {l}Z',dk=shade(c,-.5),w=16,y=(110,l),k=.2))
def bust(n,*p,c='#4a90e2',skin=Y,hk='short',hc=HB,back='',bod=None,hd=None,**k):
    emo(n,back,bod if bod is not None else body(c,skin),hd if hd is not None else head(skin,**k),hair(hk,hc) if hk else '',*[q if q.startswith('<g id') else lab('extras' if i==0 else f'extras-{i+1}',q) for i,q in enumerate(p) if q])
glasses=lambda c='#26282e',y=424,r=58:ln(el(414,y,r)+el(586,y,r)+f'M{414+r} {y-6}Q500 {y-24} {586-r} {y-6}M{414-r} {y-6}L300 {y-20}M{586+r} {y-6}L700 {y-20}',15,c)+flat(el(414,y,r-6),'#ffffff',.18)+flat(el(586,y,r-6),'#ffffff',.18)
def cap(c,brim=None,band='',y=0): return lab('cap',at(bd('M262 330C260 180 360 90 500 90S740 180 738 330Q500 270 262 330Z',shade(c,.2),c,shade(c,-.2),w=15)+band+bd('M250 336Q500 250 750 336Q770 380 720 384Q500 320 280 384Q230 380 250 336Z',shade(brim or c,.1),brim or shade(c,-.12),w=12),0,y))
hnd=lambda x,y,c=Y,r=62:bd(el(x,y,r),shade(c,.2),c,shade(c,-.1),dk=shade(c,-.42),w=12)
def arm(d,c,hx,hy,skin=Y,w=110,r=60): return lab('arm',limb(d,w,c)+hnd(hx,hy,skin,r))
# ---------- full-body figures
def fig(n,h,nk,p,a1,a2,k1,k2,*front,shirt='#3a9af0',pants='#2f4a8a',shoe='#e8443a',skin=Y,hc=HB,look=1,back='',sleeve=.5,hr=92,f1=(44,6),f2=(44,6),hat='',tw=128,mouth='smile',hairk=None,lw=74,aw=56,bare=False,tail=''):
    """h head centre, nk neck, p hips; a1/a2 = (elbow, hand) far/near arm; k1/k2 = (knee, foot) far/near leg"""
    P=lambda *q:'M'+'L'.join(f'{x} {y}' for x,y in q)
    mid=lambda a,b,t:(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
    def A(e,hd,l):
        nk2=(round(nk0[0]+(1 if e[0]>nk0[0] else -1)*max(0,tw-128)*.55),round(nk0[1]+max(0,tw-128)*.25))
        s=limb(P(nk2,e,hd),aw,skin,y=(min(nk2[1],e[1],hd[1])-30,max(nk2[1],e[1],hd[1])+30))+hnd(hd[0],hd[1],skin,round(aw*.6))
        if sleeve: s+=limb(P(nk2,e,hd) if sleeve>1 and False else P(nk2,mid(nk2,e,min(1,sleeve*1.4))) if sleeve<1 else P(nk2,e,mid(e,hd,.78)),aw+16,shade(shirt,-.05) if l=='far-arm' else shirt)
        return lab(l,s)
    def L(k,ft,fv,l):
        end=mid(k,ft,.8); s=limb(P(p,k,ft),lw-16,skin)+limb(P(p,k,end),lw,shade(pants,-.12) if l=='far-leg' else pants) if not bare else limb(P(p,k,ft),lw-6,skin)
        return lab(l,s+(bd(f'M{ft[0]} {ft[1]}',shoe) if False else (limb(P(ft,(ft[0]+fv[0],ft[1]+fv[1])),lw*.78,shoe) if shoe else limb(P(ft,(ft[0]+fv[0],ft[1]+fv[1])),lw*.6,skin))))
    nk0=mid(nk,p,.1)
    x,y=h; r=hr; dx=look*r*.2
    f=''.join(flat(el(round(x+dx+s*r*.33),round(y+r*.02),round(r*.1),round(r*.14)),E_) for s in(-1,1))+{'smile':ln(f'M{x+dx-r*.3:.0f} {y+r*.38:.0f}Q{x+dx:.0f} {y+r*.66:.0f} {x+dx+r*.3:.0f} {y+r*.38:.0f}',r*.1,E_),'o':flat(el(round(x+dx),round(y+r*.5),round(r*.15),round(r*.2)),'#6a1a10'),'flat':ln(f'M{x+dx-r*.24:.0f} {y+r*.48:.0f}H{x+dx+r*.24:.0f}',r*.1,E_),'none':'','sad':ln(f'M{x+dx-r*.26:.0f} {y+r*.58:.0f}Q{x+dx:.0f} {y+r*.34:.0f} {x+dx+r*.26:.0f} {y+r*.58:.0f}',r*.1,E_)}[mouth]
    hs=hat or lab('hair',un(hc,(f'M{x-r*1.06:.0f} {y+r*.05:.0f}C{x-r*1.2:.0f} {y-r*1.5:.0f} {x+r*1.2:.0f} {y-r*1.5:.0f} {x+r*1.06:.0f} {y+r*.05:.0f}C{x+r*.9:.0f} {y-r*.3:.0f} {x+r*.6:.0f} {y-r*.45:.0f} {x+look*r*.3:.0f} {y-r*.5:.0f}Q{x-look*r*.3:.0f} {y-r*.35:.0f} {x-r*1.06:.0f} {y+r*.05:.0f}Z'),dk=shade(hc,-.5),w=9,y=(y-r,y),k=.2))
    emo(n,back,A(*a1,'far-arm'),L(*k1,f1,'far-leg'),lab('neck',limb(P(h,nk),r*.55,shade(skin,-.08))),lab('hips',limb(P(mid(nk,p,.9),p),tw*.92,pants)) ,lab('torso',limb(P(mid(nk,p,.26),mid(nk,p,.8)),tw,shirt)),L(*k2,f2,'near-leg'),tail,lab('head',bd(el(x,y,r,round(r*1.05)),'#ffe27a' if skin==Y else shade(skin,.2),skin,shade(skin,-.1),dk=shade(skin,-.42),w=12)+f),hs,A(*a2,'near-arm'),*[q if q.startswith('<g id') else lab(f'prop-{i+1}',q) for i,q in enumerate(front)])
