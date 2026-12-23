"""Extras, part 2: faces."""
import shapes16 as s16
from shapes16 import *
from kit import G,gem,H_,ug
F.clear()
def pointer(k=.62): return at(point(L=300),0,0,k)
face('interesting-face',E_('dot',y=420,sides=(-1,)),g(E_('wide',y=0,dx=0,sides=(1,),s=.95) if False else '<circle cx="650" cy="420" r="118" fill="#eaf6ff" fill-opacity=".55" stroke="#d8a010" stroke-width="28"/><ellipse cx="650" cy="420" rx="42" ry="58" fill="#5a3410"/><circle cx="634" cy="396" r="15" fill="#fff"/><path d="M588 366Q610 334 646 326" stroke="#fff" stroke-width="18" stroke-linecap="round" fill="none" opacity=".9"/><path d="M750 480Q800 620 770 760" stroke="#d8a010" stroke-width="14" fill="none"/>','translate(0 0)'),B(('flat','up'),235,.9),Mo('smirk',690,140),K(at(un(Y,'M-130-20Q-120-80-50-80H60Q130-70 130 10Q120 130 60 170L80 330Q0 360-80 330L-70 170Q-130 100-130-20Z',('M-60-40L-190-150',80),('M40-60L20-120',84),dk=YD,w=15,y=(-190,340),k=.13)+''.join(bd(rr(-60+i*62,-70,58,130,28),'#ffd95e',Y,'#f5b418',dk=YD,w=9) for i in range(3)),470,880,.72)),scale=.92,ty=-20)
face('not-it-face',E_('wide',y=400,dx=165,look=(0,30)),B('up',215,.9),Mo('smile',770,110),K(at(rot(point(L=330),-90,0,0) if False else un(Y,('M0 60L0-250',96),'M-120 40Q-120-30-50-30H70Q150-20 150 60C150 160 120 220 90 260L100 420Q0 450-100 420L-90 260C-120 200-130 120-120 40Z',dk=YD,w=15,y=(-300,430),k=.13)+''.join(bd(rr(50+i*0-10+i*48,-20+i*10,50,130,25),'#ffd95e',Y,'#f5b418',dk=YD,w=9) for i in range(2))+bd('M-140 90C-130 40-80 50-50 74L30 100Q70 120 60 150Q40 180 0 168L-60 154C-90 200-150 190-140 90Z','#ffe07a',Y,'#f0b01e',dk=YD,w=10)+ln('M-24-268Q0-284 24-268V-236Q0-222-24-236Z',7,YD,.5),668,800,.86,-34)),scale=.9,ty=-40)
face('pleasure-face',E_('closed',y=420,dx=165),B('up',280,.9),blush(570,1.1),Mo('smile',670,170),K(''.join(at(ln('M0 0C-30-30 30-60 0-90',18,'#ffb0c8',.9),x,y) for x,y in((130,150),(870,150)))+at(G(gem(H_,ug('#ff9ab8','#f8558a',150,900),'#b8285a',o=.7),'translate(-500 -520)'),500,90,.13)),scale=.9,ty=30)
_i='<g><clipPath id="imo"><circle cx="500" cy="500" r="470"/></clipPath><g clip-path="url(#imo)">'+''.join(f'<path d="M500 500L{500+700*math.cos(math.radians(a-90)):.0f} {500+700*math.sin(math.radians(a-90)):.0f}L{500+700*math.cos(math.radians(a+61-90)):.0f} {500+700*math.sin(math.radians(a+61-90)):.0f}Z" fill="{c}"/>' for a,c in zip(range(0,360,60),('#ff7a5a','#ffc83a','#7ad05a','#4ac0e8','#8a7af0','#f07ac8')))+'</g></g>'
face('imoji-colored-face',g(_i,'translate(0 0)','opacity=".78"'),E_('dot',y=410),B('up',265,.85),Grin(600,280,260),scale=1)
save_=lambda: None
os.makedirs('build/shapes20',exist_ok=True)
D=re.sub(r'id="','id="k_',re.sub(r'url\(#','url(#k_',''.join(draw._d)))
# a puzzled little creature for "What even is this"
if __name__=='__main__':
    for n,s in F.items(): open(f'build/shapes20/{n}.svg','w').write(s.replace('</defs>',D+'</defs>',1))
    print(len(F),'svgs')
