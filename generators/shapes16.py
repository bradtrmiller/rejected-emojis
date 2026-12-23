"""Batch 4i: more faces - the classic face kit plus vector hands from hkit.py."""
import re,os,math
import hkit as h, draw
from hkit import openh,fist,point,mot,bd,ln,flat,lnb,un,el,rr,at,rot,flip,Y,YD
import faces
from faces import *
from faces import lab as flab
E_,Mo,B=eyes,mouth,brows
F.clear()
K=lambda s,l='hand':flab(re.sub(r'url\(#',r'url(#k_',s),l)
R=lambda s:flip(s,0)
fan=lambda *p:K(''.join(p),'extras')
pinch=un(Y,('M-60 40Q-120-60-20-170',92),('M20-20Q30-120-6-190',84),('M70 0Q80-110 10-190',80),('M116 40Q130-80 30-180',74),'M-90 0H150C160 120 120 190 100 230L112 380Q0 410-90 380L-80 230C-130 160-120 60-90 0Z',dk=YD,w=15,y=(-230,390),k=.13)+''.join(ln(d,8,YD,.45) for d in('M2-10Q12-90-4-150','M48-6Q56-90 14-150','M96 6Q104-70 40-140'))
heart=lambda x,y,k,a=0:g(hrt(0,0),f'translate({x} {y}) rotate({a}) scale({k})')
face('chefs-kiss',E_('closed',y=400,dx=165),B('up',270,.85),blush(560,.6),Mo('pout_o',640,56),K(at(pinch,640,800,.72,-24)),hrt(860,430,.5,14),hrt(930,250,.32,-10),scale=.9,tx=-20)
face('secret-face',E_('side',y=410),B('up',270,.85),Mo('smirk',690,120),K(at(openh(back=True,thumb=(-230,60)),800,640,.74,-28)),scale=.93)
face('self-assured-face',E_('half',y=420),B(('flat','up'),270),Mo('smirk',690,170),K(at(R(un(Y,'M-150-60Q-150-130-70-130H90Q160-130 160-50V80Q150 190 40 200H-60Q-150 190-150 70Z',('M-80-60Q-110-190-60-270',100),dk=YD,w=15,y=(-320,200),k=.13)+''.join(bd(rr(-20-i*6,-126+i*78,190,80,38),'#ffd95e',Y,'#f5b418',dk=YD,w=9) for i in range(4))),820,800,.72)),scale=.93)
face('eyelid-pull-face',E_('dot',y=410,sides=(-1,)),'<ellipse cx="650" cy="430" rx="92" ry="124" fill="#fff"/><ellipse cx="650" cy="520" rx="78" ry="40" fill="#f0707e"/><ellipse cx="650" cy="410" rx="46" ry="56" fill="#3a1c08"/><circle cx="632" cy="388" r="15" fill="#fff"/>',B(('flat','up'),240,.9),Mo('flat',720,110,46),K(at(R(point(L=230)),880,650,.56,24)),scale=.93)
wall='<rect x="560" y="-40" width="480" height="1080" fill="#c98a5a"/><path d="M560 120H1040M560 300H1040M560 480H1040M560 660H1040M560 840H1040M720-40V120M900 120V300M720 300V480M900 480V660M720 660V840M900 840V1040" stroke="#8a4f28" stroke-width="16" fill="none"/><rect x="546" y="-40" width="26" height="1080" fill="#8a4f28"/>'
face('peeking-out-face',E_('dot',y=410,dx=190),B('up',260,.8),Mo('smile',690,120),K(bd(rr(560,40,400,920,30),'#d89a6a','#b8743e','#7a4418',a=0,w=18)+''.join(ln(f'M572 {y}H948',12,'#7a4418',.55) for y in range(190,940,150))+''.join(ln(f'M{x} {y}v150',12,'#7a4418',.55) for i,y in enumerate(range(40,900,150)) for x in((690,860) if i%2 else (770,)))+''.join(bd(rr(530,y,130,66,32),'#ffe27a',Y,'#f5b418',dk=YD,w=10) for y in(560,632,704,776)),'wall-and-fingers'),scale=.94,tx=-30)
face('face-peeking-into-bag',g(E_('wide',y=0,dx=165,s=.95,look=(0,22)),'translate(0 430)'),B('up',230,.9),K(bd('M160 640H840L890 1010Q500 1050 110 1010Z','#e8b878','#c48e4c','#8a5a20',w=18)+bd('M160 640L240 590L320 640L400 590L480 640L560 590L640 640L720 590L800 640L840 612V690H160Z','#f4d09a','#d8a05a',w=9)+ln('M260 720L240 980M740 720L760 980',10,'#8a5a20',.45)+''.join(bd(rr(x,650,60,110,30),'#ffe27a',Y,'#f5b418',dk=YD,w=9) for x in(130,186,752,808)),'bag'),scale=.9,ty=-30)
fork=h.bd('M-12 0H12L16 300Q0 316-16 300Z',*h.SV,a=0,dk='#3a424c',w=8)+h.bd('M-60-170V-40Q-56 10 0 14Q56 10 60-40V-170H36V-60H14V-170H-14V-60H-36V-170Z',*h.SV,dk='#3a424c',w=9)
bowl_=bd('M250 780H750C740 920 640 980 500 980S260 920 250 780Z','#7ab4f8','#3a78e0','#1a48a0',w=14)+un('#ffd86a',*[(f'M{x} 780Q{x+40} {700-abs(x-500)//-6} {x+80} 780',26) for x in range(290,650,46)],dk='#a86c08',w=8,y=(680,790))+bd(el(420,744,44,38),'#b8643a','#7a3a1a',w=7)+bd(el(580,740,44,38),'#b8643a','#7a3a1a',w=7)
face('frustrated-face-with-food',E_('squint',y=360,dx=175),B('angry',235,.95),Mo('frown',600,130),K(bowl_,'bowl'),K(at(fork,860,620,.9,18),'fork'),scale=.94)
face('face-eating-with-hand',E_('happy',y=380,dx=175),B('up',250,.8),blush(560,.7),Mo('o',650,80),K(at(pinch,620,850,.6,-12)+bd(el(560,700,70,52),'#f4d08a','#d89a3e','#94601a',w=11)+ln('M520 690q20-20 40 0t40 0',8,'#94601a',.6),'hand-and-food'),scale=.94)
face('face-shaking-fist',E_('dot',y=420),B('angry',300),Mo('teeth',710,170,110),K(at(fist(),820,740,.72,8)+mot('M960 560Q1000 660 980 780M640 600Q620 660 630 720',c='#a8690a',w=18)),scale=.9)
face('shrugging-face',E_('up',y=420,dx=165),B(('up','flat'),270),Mo('skew',700,120),K(at(openh(ang=(-20,-6,8,24),thumb=(-280,60)),140,820,.52,-50)+at(R(openh(ang=(-20,-6,8,24),thumb=(-280,60))),860,820,.52,50),'hands'),scale=.88,ty=-30)
face('mustache-twirling-face',E_('side',y=400),B(('angry','up'),270),Mo('smirk',760,110),K(bd('M500 620C420 560 300 580 220 660C180 640 160 590 180 550C110 600 140 740 250 740C370 740 460 720 500 670C540 720 630 740 750 740C860 740 890 600 820 550C840 590 820 640 780 660C700 580 580 560 500 620Z','#4a2c18','#241208',w=11),'moustache'),K(at(R(pinch),900,770,.5,20)),scale=.93)
face('headbanging-face',g(E_('squint',y=0,dx=175),'translate(0 470)'),B('angry',330),Mo('shout',740,150),K(un('#5a3418',*[(d,90) for d in('M500 60C300-20 120 80 40 300','M500 60C360 60 200 180 170 380','M520 60C700-20 880 80 960 300','M520 60C640 60 800 180 830 380')],'M200 260C240 60 420 10 500 20S760 60 800 260Q500 60 200 260Z',dk='#241208',w=15,y=(0,400),k=.22),'hair'),K(at(openh(up='1001',thumb=(-280,60)),840,790,.52,10)+mot('M40 480Q-10 580 30 680M960 480Q1000 560 980 620',c='#8a94a2',w=20)),scale=.86,ty=20)
face('dabbing-face',Mo('smile',760,130),K(rot(un('#4a90e2','M-40 250H760Q820 330 760 420H-40Z',dk='#1f4f98',w=18,y=(240,430))+bd(el(800,335,96),'#ffe27a',Y,'#f0a81a',dk=YD,w=15),-24,400,340).replace('<g ','<g transform="translate(0 110)"><g ',1)+'</g>','arm'),scale=.9,ty=40)
face('blank-face')
face('x-eyes-face',E_('x',y=430),Mo('o',710,90))
face('fainting-face',E_('closed',y=520,dx=170),B('sad',400,.85),Mo('o',740,80),K(at(openh(back=True,thumb=(-250,10)),640,230,.62,-74)),scale=.92,ty=30)
face('tickled-face',E_('happy',y=410),Grin(600,280,270),K(at(bd('M0 340C-20 200-90 80-60-120C-40-240 20-300 70-330C110-240 110-100 70 20C40 120 14 200 14 340Z','#ff9ad0','#f0509a','#a8185e',w=14)+ln('M8 330C4 160 20-60 60-290M0 120L-60 40M8 40L-62-50M14-40L-50-130M10 120L70 40M22 30L92-60M34-60L98-150',9,'#ffe0f0',.8),880,700,.9,-50),'feather'),scale=.92)
os.makedirs('build/shapes16',exist_ok=True)
D=re.sub(r'id="','id="k_',re.sub(r'url\(#','url(#k_',''.join(draw._d)))
for n,s in F.items(): open(f'build/shapes16/{n}.svg','w').write(s.replace('</defs>',D+'</defs>',1).replace('</defs>','</defs>'))
print(len(F),'svgs')
