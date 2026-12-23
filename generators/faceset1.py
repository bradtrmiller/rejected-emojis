from faces import *
E_,Mo,B=eyes,mouth,brows
sh=lambda s,x='':f'<g filter="url(#sh)" {x}>{s}</g>'
fx=lambda f,s:f'<g filter="url(#{f})">{s}</g>'
# --- glasses, hats, gear
def shades(y=400):
    d='M70 {0}C200 {1} 400 {1} 478 {2}Q500 {3} 522 {2}C600 {1} 800 {1} 930 {0}L922 {4}Q896 {5} 884 {6}C868 {7} 800 {8} 716 {8}C620 {8} 560 {7} 540 {9}Q500 {10} 460 {9}C440 {7} 380 {8} 284 {8}C200 {8} 132 {7} 116 {6}Q104 {5} 78 {4}Z'.format(y-100,y-128,y-108,y-112,y-52,y-40,y+10,y+96,y+118,y-30,y-62)
    L='M150 {0}C240 {1} 390 {1} 436 {2}C440 {3} 380 {4} 286 {4}C196 {4} 150 {3} 150 {0}Z'.format(y-62,y-86,y-62,y+66,y+86)
    lens=lambda t:g(f'<path d="{L}" fill="url(#lens)"/><path d="M168 {y-52}C240 {y-74} 380 {y-74} 420 {y-54}C420 {y-20} 300 {y-24} 164 {y-6}Z" fill="#fff" opacity=".20"/><path d="M160 {y+10}C180 {y+66} 240 {y+80} 300 {y+78}" fill="none" stroke="#fff" stroke-width="9" opacity=".22" filter="url(#b4)"/>',t)
    return fx('rk',f'<path d="{d}" fill="#17181a"/>')+lens('')+lens('translate(1000 0) scale(-1 1)')
def specs(y=430,w=165,h=118,frame='url(#k)',fill='<none>',sw=34,tint='#dff1ff',o=.28):
    r=lambda x:f'<rect x="{x-w}" y="{y-h}" width="{2*w}" height="{2*h}" rx="{h*.78}"'
    a=''.join(r(x)+f' fill="{tint}" opacity="{o}"/>' for x in(300,700)); 
    a+=''.join(f'<path d="M{x-w*.55} {y+h*.1}L{x-w*.05} {y-h*.75}H{x+w*.28}L{x-w*.4} {y+h*.55}Z" fill="#fff" opacity=".34"/>' for x in(300,700))
    b=''.join(r(x)+f' fill="none" stroke="#1b1c1f" stroke-width="{sw}"/>' for x in(300,700))+st(f'M{300+w} {y-h*.25}Q500 {y-h*.75} {700-w} {y-h*.25}',sw*.85,'#1b1c1f')+st(f'M{300-w} {y-h*.3}L66 {y-h*.62}M{700+w} {y-h*.3}L934 {y-h*.62}',sw*.8,'#1b1c1f')
    return a+fx('rk',b)
def phones(c1,c2,cup):
    b='M96 560V480A404 404 0 0 1 904 480V560'
    o=fx('rn2',st(b,58,c1))+st('M150 420A356 356 0 0 1 500 104',12,'#fff','opacity=".55" filter="url(#b8)"')
    for sx in('','translate(1000 0) scale(-1 1)'): o+=g(fx('rn2',f'<path d="M22 480Q22 410 92 410H128Q176 410 176 470V680Q176 742 128 742H92Q22 742 22 672Z" fill="{cup}"/>')+fx('rk',f'<rect x="140" y="418" width="62" height="316" rx="31" fill="url(#k)"/>')+'<rect x="46" y="446" width="22" height="220" rx="11" fill="#fff" opacity=".55" filter="url(#b4)"/>',sx)
    return o
import faces

G_=faces._g; faces.DEFS=faces.DEFS.replace('</defs>',relief('rn2','#4b5563',16,.6,.7)+relief('rkn','#8a0d18',22,.6,.35)+G_('lens',(0,'#55585e'),(.5,'#1e1f22'),(1,'#060607'))+G_('alu',(0,'#ffffff'),(.5,'#dfe3e8'),(1,'#a7afba'))+G_('rd',(0,'#ff5a55'),(1,'#d8141f'))+G_('bu',(0,'#4aa3ff'),(1,'#1261dd'))+G_('wat',(0,'#b8efff',.30),(.5,'#4cc0ff',.46),(1,'#0b74e6',.74))+G_('silver',(0,'#ffffff'),(.4,'#cfd5dc'),(.7,'#9aa3ae'),(1,'#d5dae0'))+G_('paper',(0,'#dfb37a'),(.5,'#cc985c'),(1,'#ab773f'))+G_('laser',(0,'#ff2a1a',.95),(.5,'#ff5a46',.9),(1,'#ff2a1a',.95))+'</defs>')
# --- faces
c3='M70 330H930Q948 330 946 352L934 500Q930 536 896 536H600Q566 536 552 508L526 462H474L448 508Q434 536 400 536H104Q70 536 66 500L54 352Q52 330 70 330Z'
def lens3(x,c,c2): return f'<rect x="{x}" y="366" width="300" height="134" rx="16" fill="{c}"/><rect x="{x}" y="366" width="300" height="134" rx="16" fill="none" stroke="{c2}" stroke-width="9" opacity=".8"/><path d="M{x+18} 486L{x+118} 378H{x+190}L{x+84} 486Z" fill="#fff" opacity=".28"/>'
face('3d-glasses-face',fx('rm',f'<path d="{c3}" fill="#fbfbfc"/>'),lens3(108,'#ee2a30','#8e0a12'),lens3(592,'#1590f0','#08509c'),Grin(622,240,235))
pen('r')
face('angry-crying-face',streams(480,((238,376),),960),E_('squint',y=430,dx=185,s=.86),B('angry',330,.95),Mo('shout',735,115),head_='fr')
pen('t')
face('angry-disbelief-face',E_('wide',dx=185,y=440,s=.94),B('angry',262,1.05),Mo('teeth',752,165,130))
face('annoyed',E_('side',dx=185,y=425,look=(1,0)),B('flat',300),Mo('skew',690,170))
face('arrogant-face',E_('side',dx=185,y=440,look=(-1,0)),B('up',290),Mo('smirk',660,170))
face('awesome-face',''.join(f'<ellipse cx="{x}" cy="352" rx="112" ry="166" fill="#a65d00" opacity=".5" filter="url(#b4)"/><ellipse cx="{x}" cy="350" rx="106" ry="160" fill="url(#ew)"/><ellipse cx="{x+d}" cy="392" rx="50" ry="78" fill="url(#pu)"/><circle cx="{x+d+12}" cy="362" r="17" fill="#fff"/>' for x,d in((388,28),(612,-28))),Open(585,345,300),f'<clipPath id="aw"><path d="M170 590C300 640 700 640 845 590C840 790 680 876 500 876S160 790 155 590Z"/></clipPath><g clip-path="url(#aw)" data-nofit="1"><g filter="url(#rp)"><path d="M290 900C300 780 420 742 500 772C580 742 700 780 710 900Z" fill="#ff62a5"/></g><path d="M500 780V870" stroke="#c21c66" stroke-width="9" opacity=".5" stroke-linecap="round"/></g>')
face('baffled-face',E_('wide',dx=185,y=440,s=.92,look=(0,-4)),B(('sad','up'),(232)),wavy(745,150,2,24,46))
face('biting-lip-face',E_('side',dx=185,y=425,look=(1,0)),B('up',275),eng('<path d="M300 652C420 700 580 700 700 652Q716 650 710 676C680 770 600 812 500 812S320 770 290 676Q284 650 300 652Z"/>'),teeth('M348 684C440 712 560 712 652 684Q640 742 604 750C540 764 460 764 396 750Q360 742 348 684Z','bl1',0,0,[st('M500 690V770M424 690V766M576 690V766',6,'#9a9fa9')]),fx('rp','<path d="M352 752C440 792 560 792 648 752Q640 838 500 838T352 752Z" fill="#ff8fa0"/>'))
face('blissful-face',E_('closed',y=430,dx=170),B('up',300,.9),blush(580),Mo('smile',690,205))
face('blowing-raspberry-face',E_('squint',y=410,dx=185),eng('<path d="M330 660Q500 610 670 660Q700 700 650 720Q500 760 350 720Q300 700 330 660Z"/>'),tongue(500,672,190,250),*[tear(x,y,s,r) for x,y,s,r in((300,800,.42,40),(705,795,.46,-45),(235,700,.32,70),(772,690,.34,-70))])
face('face-blowing-bubble-gum',E_('happy',y=390,dx=175),blush(560),sh('<circle cx="500" cy="735" r="215" fill="url(#gum)"/>'),'<circle cx="500" cy="735" r="205" fill="none" stroke="#fff" stroke-width="10" opacity=".25" filter="url(#b8)"/><path d="M350 690C366 600 430 556 500 548C540 548 540 580 510 588C450 600 410 640 392 700C380 724 346 720 350 690Z" fill="#fff" opacity=".85" filter="url(#b4)"/><ellipse cx="600" cy="866" rx="60" ry="26" fill="#fff" opacity=".45" transform="rotate(-24 600 866)" filter="url(#b14)"/>')
def braces(y,w=290,h=295):
    q=lambda x:y+42+h*.14*(1-((x-500)/w)**2)*1.0
    wire=st('M'+'L'.join(f'{x} {q(x)+8:.0f}' for x in range(220,790,20)),9,'#7d8591')
    br=''.join(f'<g transform="translate({x} {q(x)+8:.0f})"><rect x="-20" y="-20" width="40" height="40" rx="8" fill="url(#silver)" stroke="#6b737f" stroke-width="5"/><path d="M-12-6H12M-12 6H12" stroke="#6b737f" stroke-width="4"/></g>' for x in range(262,760,68))
    return Grin(y,w,h,.44,(st(''.join(f'M{x} {y}V{y+190}' for x in range(296,730,68)),4,'#b5bac3'),wire,br))
face('braces',E_('dot',y=372,ry=1.1),braces(588)); face('heart-eyes-braces-face',E_('heart',y=408),braces(610,265,270))
def blanket(): return '<g filter="url(#rc)"><path d="M10 990C6 800 60 660 176 596C300 720 700 720 824 596C940 660 994 800 990 990Z" fill="url(#rd)"/></g>'+''.join(st(d,w,c,'opacity=".5" filter="url(#b8)"') for d,w,c in(('M250 700C200 790 180 880 190 985',18,'#7a0a14'),('M400 745C380 830 380 900 390 985',16,'#7a0a14'),('M610 745C640 830 640 900 620 985',16,'#7a0a14'),('M760 700C810 790 830 880 815 985',18,'#7a0a14'),('M300 730C260 810 250 890 256 985',14,'#ffb0a8'),('M700 730C740 810 752 890 748 985',14,'#ffb0a8')))+'<g filter="url(#rc)"><path d="M150 640C110 560 160 520 200 560C330 690 670 690 800 560C840 520 890 560 850 640C720 800 280 800 150 640Z" fill="url(#rd)"/></g>'
face('cozy-face',E_('closed',y=390,dx=170),blush(530),Mo('smile',592,110,44),blanket())
face('cringe-face',E_('squint',y=425,dx=185),B('sad',262),Mo('teeth',710,215,165))
face('crossed-eyes-face',E_('cross',dx=165,y=420),Mo('smile',735,110,46))
kitty=lambda y,s=1:eng(brush([(500,y-26),(490*1.0,y+58*s),(500-86*s,y+58*s),(500-100*s,y-20)],38*s,.5,.45)+brush([(500,y-26),(510,y+58*s),(500+86*s,y+58*s),(500+100*s,y-20)],38*s,.5,.45))
face('cute-face',blush(640),E_('shine',dx=190,y=460),B('up',255,.8),kitty(700))
cloud='M640 200C580 206 556 128 616 100C612 26 706 0 752 46C800-6 896 22 896 92C964 104 964 200 896 204C858 244 690 244 640 200Z'
face('daydreaming-face',E_('up',dx=180,y=440,s=.95),B('up',222,.95),Mo('smile',740,120,46),g(sh(f'<path d="{cloud}" fill="#fff"/><circle cx="640" cy="278" r="30" fill="#fff"/><circle cx="588" cy="330" r="18" fill="#fff"/>')+f'<path d="{cloud}" fill="#9cc4e6" opacity=".0"/><path d="M640 205C700 240 850 240 900 200" fill="none" stroke="#b9cfe4" stroke-width="20" opacity=".7" filter="url(#b8)"/>'+hrt(762,120,.62),'translate(70 -20)'))
sw=lambda x,m=1:eng(st('M'+'L'.join(f'{x+m*(8+i*1.62)*math.cos(i*.27):.1f} {415+(8+i*1.62)*math.sin(i*.27):.1f}' for i in range(76)),23,TK['t'][0]))
face('dazed-face',sw(312),sw(688,-1),wavy(745,150,2,26,48))
def droopy(y=440,dx=170): return ''.join(eng(g(f'<path d="M-92 26C-60-14 20-46 78-34C96-30 92-12 82 0C84 60 50 78 14 74C-22 70-36 44-34 20C-52 26-68 38-80 46C-98 54-106 40-92 26Z"/>',f'translate({500+s*dx} {y}) scale({-s} 1)')) for s in(-1,1))
face('dejected-face',droopy(450,175),B('sad',300),Mo('frown',730,140))
face('determined-face',E_('dot',y=450),B('angry',322,1.05),Mo('flat',700,175))
face('disapproving-face',E_('side',dx=185,y=440,look=(-1,0)),B('angry',300,.95),Mo('frown',725,140))
pen('g')
face('disgusted-face',E_('squint',y=430,dx=180),B('sad',270),blush(610,.5),eng('<path d="M300 690C350 630 430 640 500 676C570 640 650 630 700 690C712 730 670 770 600 752C540 736 460 736 400 752C330 770 288 730 300 690Z"/>'),tongue(500,716,130,170),head_='fg')
pen('t')
face('disturbed-face',E_('wide',dx=195,y=430,s=1.04),B('sad',205),wavy(752,175,3,24,46))
drool=g(fx('rt','<path d="M-34 0H34C40 40 30 60 32 110C34 170 44 180 40 214A40 40 0 0 1-40 214C-40 170-22 150-24 100C-26 60-40 40-34 0Z" fill="url(#w)"/>')+'<path d="M-6 40V150" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/><ellipse cx="-10" cy="206" rx="12" ry="18" fill="#fff" opacity=".8"/>','translate(640 716)')
face('drooling-face-with-heart-eyes',E_('heart',y=420),Open(612,235,225),drool)
face('embarrassed-face',blush(585,1,275,1.15),blush(585,.6),E_('dot',y=430,s=.95),B('sad',275),wavy(735,95,2,20,42))
face('exhausted-tired-face',E_('closed',y=440,dx=175),''.join(eng(brush([(500+s*175-72,520),(500+s*175,556),(500+s*175,556),(500+s*175+72,520)],20,.3,.3)) for s in(-1,1)),B('sad',300),Mo('o',740,88),tear(815,300,1.0))
face('eye-twitch-face',eye1('wide',-1,dx=185,y=430,s=1.08),eng(brush([(600,430),(650,404),(730,404),(790,430)],44,.4,.4)+brush([(622,476),(670,500),(720,500),(764,476)],20,.3,.3)),eng(''.join(st(d,20,TK['t'][0]) for d in('M838 372L884 340','M856 430H912','M838 488L884 520'))),B(('up','angry'),(232)),zig(735,165,3,28,42))
face('face-underwater',E_('wide',dx=185,y=440,s=1.0),'<ellipse cx="214" cy="632" rx="120" ry="96" fill="#ffe45c" opacity=".35" filter="url(#b14)"/><ellipse cx="786" cy="632" rx="120" ry="96" fill="#ffe45c" opacity=".35" filter="url(#b14)"/>',Mo('o',735,56),'<g data-nofit="1" clip-path="url(#fc)"><path d="M0 235Q125 175 250 235T500 235T750 235T1000 235V1000H0Z" fill="url(#wat)"/><path d="M0 235Q125 175 250 235T500 235T750 235T1000 235" fill="none" stroke="#fff" stroke-width="20" opacity=".9"/><path d="M0 258Q125 198 250 258T500 258T750 258T1000 258" fill="none" stroke="#bff0ff" stroke-width="22" opacity=".55" filter="url(#b8)"/><path d="M120 330L30 900M300 320L240 960" stroke="#fff" stroke-width="60" opacity=".10" filter="url(#b14)"/></g>',*[f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff6ff" opacity=".45"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/><circle cx="{x-r*.35}" cy="{y-r*.4}" r="{r*.24}" fill="#fff"/>' for x,y,r in((612,640,34),(668,556,24),(500,330,28),(560,268,18),(590,470,14))])
band='M50 378Q500 270 950 378L948 536Q500 424 52 536Z'
face('face-wearing-blindfold',fx('rk',f'<path d="M905 400C960 330 1010 310 1035 330C1030 380 990 430 940 470Z M905 440C970 460 1020 520 1030 590C990 600 930 560 900 500Z" fill="#26272b"/><path d="{band}" fill="url(#k)"/>'),*[st(d,10,'#000','opacity=".45" filter="url(#b4)"') for d in('M120 440Q500 340 880 440','M200 496Q500 420 800 496')],st('M150 395Q500 312 850 395',9,'#fff','opacity=".25" filter="url(#b4)"'),Mo('smile',705,130,46))
face('face-wearing-headphones',E_('dot',y=430),Mo('smile',670,190),phones('url(#alu)','','url(#rd)'),scale=.94,ty=14)
face('smiling-with-headphones',blush(575,.8),E_('happy',y=420,dx=165),Grin(610,220,230),phones('url(#alu)','','url(#bu)'),scale=.94,ty=14)
face('face-with-censored-eyes','<rect x="78" y="330" width="844" height="176" fill="#0a0a0b" filter="url(#sh)"/><rect x="78" y="330" width="844" height="60" fill="#fff" opacity=".10"/>',Mo('flat',685,190))
face('face-with-flame-eyes',E_('flame',y=410,dx=180),Grin(612,265,265))
face('face-with-vr-headset',fx('rk','<path d="M46 430L180 372V560L70 560ZM954 430L820 372V560L930 560Z" fill="#3a3c42"/>'),fx('rn2','<path d="M250 250H750Q880 250 884 380V470Q884 600 760 600H640Q590 600 560 560Q500 500 440 560Q410 600 360 600H240Q116 600 116 470V380Q120 250 250 250Z" fill="#f4f5f7"/>'),'<path d="M262 292H738Q838 292 842 384V430Q842 508 740 508H260Q158 508 158 430V384Q162 292 262 292Z" fill="url(#lens)"/><path d="M262 292H738Q838 292 842 384V430Q842 508 740 508H260Q158 508 158 430V384Q162 292 262 292Z" fill="none" stroke="#000" stroke-width="8" opacity=".5"/><path d="M190 390C190 320 240 312 300 312H700C500 340 330 360 210 440Z" fill="#fff" opacity=".28"/><path d="M400 500Q620 470 810 400Q800 500 700 500Z" fill="#4aa8ff" opacity=".35" filter="url(#b14)"/>',Grin(662,205,205))
face('face-with-musical-notes',E_('closed',y=430,dx=170),blush(570,.7),Grin(640,210,220),note(120,180,1.25,-8),note(850,170,1.2,8,True),scale=.95,ty=20)
face('whistling-face-with-music-notes',E_('closed',y=420,dx=170),B('up',285,.9),blush(590,.8),Mo('o',735,58),note(855,560,1.05,6),note(905,250,1.25,-4),scale=.96)
puff=''.join(f'<ellipse cx="{x}" cy="640" rx="200" ry="190" fill="url(#f_c)"/>' for x in(208,792))
faces.DEFS=faces.DEFS.replace('</defs>',faces._r('f_c',(0,'#ffe75a'),(.45,'#ffd23a'),(.78,'#fdac1b'),(.94,'#ec8708'),(1,'#c86400'),c=(.5,.40,.60))+'</defs>')
face('face-with-puffed-cheeks',puff,'<ellipse cx="500" cy="585" rx="300" ry="170" fill="#ffd035" filter="url(#b34)"/><ellipse cx="300" cy="640" rx="110" ry="130" fill="#ffc936" filter="url(#b34)"/><ellipse cx="700" cy="640" rx="110" ry="130" fill="#ffc936" filter="url(#b34)"/>',E_('dot',y=390),B('up',235,.85),blush(650,.9,300),Mo('pout_o',715,64),eng(brush([(368,600),(410,650),(410,730),(368,780)],22,.2,.2)+brush([(632,600),(590,650),(590,730),(632,780)],22,.2,.2)))
face('face-with-question-mark',E_('dot',y=430),B(('sad','up'),285),Mo('skew',705,130),g(fx('rh','<path d="M-120-60C-124-160-60-210 20-210C110-210 160-150 160-84C160-10 100 20 76 54C62 74 62 92 62 116H-30C-34 70-26 40 0 8C24-20 60-40 60-80C60-112 44-130 14-130C-16-130-34-104-34-60Z" fill="url(#h)"/><circle cx="16" cy="196" r="56" fill="url(#h)"/>'),'translate(850 215) scale(.84) rotate(8)'),scale=.95,ty=20)
face('wry-smile',E_('dot',y=420),B(('flat','up'),270),Mo('smirk',665,170))
face('flushed-shouting-face',blush(600,1,275,1.1),E_('wide',s=1.0,y=400,dx=190),B('up',180,.95),Mo('shout',755,125))
face('gap-tooth-face',E_('happy',y=390,dx=170),Grin(588,290,300,.42,('<rect x="470" y="560" width="60" height="220" fill="#7d4604"/><rect x="462" y="560" width="10" height="220" fill="#777d88" opacity=".5" filter="url(#b4)"/><rect x="528" y="560" width="10" height="220" fill="#777d88" opacity=".5" filter="url(#b4)"/>',)))
face('happy-crying-with-hearts',E_('happy',y=405,dx=170),Grin(590,280,290),tear(130,600,1.2,24),tear(870,600,1.2,-24),hrt(150,170,1.5,-16),hrt(860,150,1.75,14),scale=.95,ty=20)
pen('g')
face('jealous-face',E_('side',dx=185,y=440,look=(-1,0)),B('angry',300),zig(735,150,3,26,42),head_='fg')
pen('t')
def beam(y0): return f'<path d="M330 {y0-46}L1130 {y0-92}V{y0+92}L330 {y0+46}Z" fill="#ff3a22" opacity=".55" filter="url(#b14)"/>'
def laser(x,y): return f'<path d="M{x} {y-34}L1120 {y+16}V{y+108}L{x} {y+34}Z" fill="#ff2a16" opacity=".6" filter="url(#b20)"/><path d="M{x} {y-30}L1120 {y+26}V{y+98}L{x} {y+30}Z" fill="url(#laser)"/><path d="M{x} {y-11}L1120 {y+48}V{y+76}L{x} {y+11}Z" fill="#fff" opacity=".92" filter="url(#b4)"/>'
glow=lambda x,y:f'<circle cx="{x}" cy="{y}" r="120" fill="#ff2a16" opacity=".55" filter="url(#b20)"/><circle cx="{x}" cy="{y}" r="74" fill="#ff3b26"/><circle cx="{x}" cy="{y}" r="50" fill="#fff" filter="url(#b8)"/>'
face('laser-eyes-face',Mo('teeth',735,170,135),laser(330,430),laser(670,430),glow(330,430),glow(670,430),B('angry',285,1.05))
face('looking-over-glasses-face',E_('wide',y=385,s=.86,dx=180,look=(0,0)),B(('flat','up'),215),specs(560,160,98),Mo('flat',775,110,44))
face('neutral-face-closed-eyes',E_('closed',y=420,dx=165),Mo('flat',670,200))
crk=lambda d,w:eng(''.join(st(x,w,TK['t'][0]) for x in d))
def crack(P,w):
    up=[];dn=[]
    for i,(x,y) in enumerate(P):
        a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)]; l=math.hypot(b[0]-a[0],b[1]-a[1]); k=w/2*(1-i/(len(P)-1))+1.2; nx,ny=-(b[1]-a[1])/l*k,(b[0]-a[0])/l*k; up.append((x+nx,y+ny));dn.append((x-nx,y-ny))
    return '<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in up+dn[::-1])+'Z"/>'
face('neutral-face-with-cracks',E_('dot'),Mo('flat',672,200),eng(crack([(585,58),(560,130),(600,190),(548,262),(585,330),(530,392),(560,450),(535,500)],42)+crack([(600,190),(660,222),(690,280),(740,300)],22)+crack([(548,262),(490,275),(455,320)],18)+crack([(205,838),(250,790),(238,740),(300,700),(300,650)],38)+crack([(238,740),(190,715),(175,670)],18)+crack([(905,690),(850,680),(810,720),(760,710)],30)))
face('neutral-face-with-tear',E_('dot'),Mo('flat',690,170),tear(248,600,1.15))
face('neutral-face-with-tongue',E_('dot'),Mo('flat',652,210),tongue(500,664,175,215))
face('open-eyed-face-with-tears-of-joy',E_('dot',y=390,ry=1.05),B('up',235),Grin(600,285,285),tear(118,610,1.35,24),tear(882,610,1.35,-24),scale=.97)
lip=fx('rp','<path d="M392 716C420 668 462 650 500 676C538 650 580 668 608 716C570 726 540 714 500 716C460 714 430 726 392 716Z" fill="#ee5a86"/><path d="M392 716C430 726 460 714 500 716C540 714 570 726 608 716C580 790 540 800 500 800S420 790 392 716Z" fill="#ff80a4"/>')+'<ellipse cx="490" cy="752" rx="46" ry="12" fill="#fff" opacity=".6" filter="url(#b4)"/>'
face('pouty-face',blush(600,.9),E_('dot',y=440),B('angry',315),lip)
pen('r')
puffc='M20 300C-50 260-20 160 60 180C70 90 190 90 204 170C290 160 310 270 236 300C230 370 130 390 104 336C70 366 10 350 20 300Z'
steam=lambda t:g(sh(f'<path d="{puffc}" fill="#fbfcfd"/>')+'<path d="M30 310C70 350 200 360 240 290" fill="none" stroke="#a9b7c6" stroke-width="26" opacity=".6" filter="url(#b14)"/>',t)
face('raging-face',E_('dot',y=460),B('angry',335),Mo('teeth',735,195,150),steam('translate(-90 70) scale(.9)'),steam('translate(1090 70) scale(-.9 .9)'),head_='fr',scale=.95)
pen('t')
dol='M-6-118H20V-92C58-86 80-64 84-30H46C42-48 32-58 16-60V-16C62-6 90 12 90 48C90 84 62 104 20 108V134H-6V108C-52 102-78 78-80 38H-40C-36 60-26 72-4 76V26C-46 16-74 2-74-36C-74-66-50-88-6-92ZM-4-60C-26-56-34-48-34-36C-34-24-24-16-4-12ZM18 76C40 74 50 64 50 50C50 38 42 32 18 26Z'
dollar=lambda x,y,s=1:eng(g(f'<path fill-rule="evenodd" d="{dol}"/>',f'translate({x} {y}) scale({s})'))
face('sad-money-mouth-face',dollar(315,440),dollar(682,440),B('sad',255),eng('<path d="M250 790C300 620 700 620 750 790Q756 830 720 812C620 760 380 760 280 812Q244 830 250 790Z"/>'),fx('rg','<path d="M396 730H604V856C604 966 396 966 396 856Z" fill="url(#gn)"/>'),g(f'<path fill-rule="evenodd" d="{dol}" fill="#0b4d1c"/>','translate(497 826) scale(.62)'))
face('seeing-stars-face',E_('x',y=440,dx=165),Mo('o',730,84),star(150,150,105,rot=-.2),star(500,62,120),star(850,150,105,rot=.2),scale=.9,ty=50)
face('side-eye',E_('wide',dx=190,y=420,look=(72,6)),Mo('flat',720,130))
face('smiling-face-with-leftward-eyes',E_('wide',dx=190,y=410,look=(-72,4)),Mo('smile',715,190))
kn='M84 372C70 130 270 40 500 40S930 130 916 372Z'
ribs=''.join(f'<path d="M{500+d*.98:.0f} 372C{500+d*1.02:.0f} 230 {500+d*.72:.0f} 110 {500+d*.18:.0f} 44" fill="none" stroke="#8f0e1a" stroke-width="13" opacity=".55" filter="url(#b4)"/><path d="M{500+d*.98-22:.0f} 372C{500+d*1.02-20:.0f} 230 {500+d*.72-14:.0f} 110 {500+d*.18-4:.0f} 44" fill="none" stroke="#ffb0a6" stroke-width="10" opacity=".5" filter="url(#b4)"/>' for d in(-360,-270,-180,-90,0,90,180,270,360))
cuff=''.join(f'<rect x="{x}" y="316" width="50" height="138" rx="25" fill="#fdfbf5"/><path d="M{x+44} 330V440" stroke="#b7a98e" stroke-width="9" stroke-linecap="round" opacity=".7" filter="url(#b4)"/>' for x in range(58,900,46))
import random; random.seed(3)
pom='<circle cx="500" cy="16" r="96" fill="#fdfbf5"/>'+''.join(st(f'M{500+r*.55*math.cos(a):.0f} {16+r*.55*math.sin(a):.0f}L{500+r*math.cos(a+.2):.0f} {16+r*math.sin(a+.2):.0f}',9,c) for a,r,c in((random.random()*6.28,random.uniform(60,108),random.choice(('#fff','#efe8d8','#e2d8c2'))) for _ in range(120)))
face('smiling-face-with-beanie',E_('dot',y=560,s=.95),Mo('smile',760,180),fx('rkn',f'<path d="{kn}" fill="url(#rd)"/>')+f'<g data-nofit="1">{ribs}</g>',fx('rn',f'<rect x="54" y="314" width="892" height="142" rx="66" fill="#f4eee0"/>'),cuff,sh(pom),'<ellipse cx="500" cy="76" rx="70" ry="24" fill="#9a8a68" opacity=".35" filter="url(#b14)"/>',scale=.94,ty=36)
face('smiling-face-with-bloody-nose',E_('dot',y=390),Mo('smile',760,180),eng(brush([(452,556),(462,592),(486,588),(500,566)],22,.4,.4)+brush([(500,566),(514,588),(538,592),(548,556)],22,.4,.4)),fx('rh','<path d="M462 578C484 578 492 594 488 622C484 652 498 668 496 700A25 25 0 0 1 446 700C446 668 452 640 450 612C448 592 450 578 462 578Z" fill="url(#h)"/>'),'<path d="M462 640V694" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/>')
face('snorkel-face',fx('rn2','<path d="M905 120V520Q905 742 690 742H560" fill="none" stroke="url(#rd)" stroke-width="64" stroke-linecap="round"/><path d="M873 40H937V200H873Z" fill="#ffb12a"/>'),E_('dot',y=420),'<rect x="146" y="262" width="708" height="312" rx="132" fill="#e2f6ff" opacity=".62"/><path d="M220 430L340 296H440L262 500Z M480 500L640 296H680L520 520Z" fill="#fff" opacity=".5"/>',fx('rb','<path d="M278 236H722Q880 236 880 410Q880 598 722 598H610Q560 598 540 556Q500 500 460 556Q440 598 390 598H278Q120 598 120 410Q120 236 278 236ZM290 292Q178 292 178 410Q178 542 290 542H380Q400 542 414 520Q500 410 586 520Q600 542 620 542H710Q822 542 822 410Q822 292 710 292Z" fill-rule="evenodd" fill="url(#bu)"/>'),fx('rk','<rect x="372" y="674" width="250" height="124" rx="58" fill="url(#k)"/>'),scale=.95,ty=10)
face('sparkly-eyes-face',blush(610,.9),E_('shine',dx=185,y=410),B('up',215,.85),Grin(640,205,220))
face('sunglasses-face-with-tear',shades(400),Mo('frown',755,150),tear(262,640,1.15))
foil='M500-90L700 60L860 330Q880 372 836 384C640 430 360 430 164 384Q120 372 140 330L300 60Z'
fac=[('M500-90L300 60L390 210Z','#f7f9fb'),('M500-90L390 210L540 120Z','#b9c1cb'),('M500-90L540 120L700 60Z','#e6eaee'),('M300 60L140 330L300 290Z','#a5aeba'),('M300 60L300 290L390 210Z','#dfe4e9'),('M390 210L300 290L430 400Z','#99a3b0'),('M390 210L430 400L560 270Z','#f2f5f7'),('M390 210L560 270L540 120Z','#cfd5dc'),('M540 120L560 270L690 230Z','#8f99a6'),('M540 120L690 230L700 60Z','#c3cad2'),('M700 60L690 230L860 330Z','#f4f6f8'),('M560 270L430 400L640 410Z','#b2bac4'),('M560 270L640 410L690 230Z','#e3e7eb'),('M690 230L640 410L860 384L860 330Z','#a9b2bd'),('M300 290L140 330L164 384L430 400Z','#e9edf0')]
face('tin-foil-hat-face',E_('wide',s=.92,y=540,dx=180,look=(44,-6)),wavy(790,130,2,22,44),sh(f'<path d="{foil}" fill="#cdd3da"/>'+''.join(f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>' for d,c in fac)),f'<path d="{foil}" fill="none" stroke="#5f6977" stroke-width="12" opacity=".45" filter="url(#b4)"/>',scale=.88,ty=70)
face('third-eye-face',E_('closed',y=500,dx=170),Mo('smile',735,130,48),eng('<path d="M330 262Q500 96 670 262Q500 400 330 262Z"/>'),'<clipPath id="tei"><path d="M352 262Q500 124 648 262Q500 376 352 262Z"/></clipPath><g data-nofit="1" clip-path="url(#tei)"><rect x="300" y="100" width="400" height="320" fill="url(#ew)"/><circle cx="500" cy="250" r="70" fill="#7a35d8"/><circle cx="500" cy="250" r="70" fill="none" stroke="#3c0f86" stroke-width="12"/><ellipse cx="500" cy="284" rx="40" ry="22" fill="#c79bff" opacity=".8" filter="url(#b8)"/><circle cx="500" cy="250" r="33" fill="#0c0616"/><circle cx="522" cy="228" r="14" fill="#fff"/></g>')
face('uwu-face',blush(580),blush(580,.5),*[eng(brush([(x-84,372),(x-76,512),(x+76,512),(x+84,372)],52,.5,.5)) for x in(320,680)],kitty(690,1.05))
face('wide-eyed-face',E_('wide',s=1.22,dx=190,y=420),Mo('flat',765,80,44))
face('wide-eyed-face-with-sweat',E_('wide',s=1.05,dx=190,y=440),B('sad',215,.95),wavy(760,130,2,22,44),tear(850,235,1.15))
therm=g(fx('rm','<rect x="0" y="-40" width="430" height="80" rx="40" fill="#fbfbfc"/>')+'<rect x="10" y="-22" width="330" height="44" rx="22" fill="#dfe4ea"/>'+'<rect x="-6" y="-24" width="230" height="48" rx="24" fill="url(#h)"/><rect x="14" y="-15" width="200" height="11" rx="5" fill="#fff" opacity=".5"/>'+st('M120-38V-14M170-38V-14M220-38V-14M270-38V-14M320-38V-14',7,'#3a3f47'),'translate(600 742) rotate(-34)')
face('winking-face-with-thermometer',eye1('dot',-1),eye1('happy',1,dx=165,y=420,s=.95),eng(brush([(350,700),(430,770),(540,780),(630,735)],50,.34,.5)),therm)
face('winking-shush-face',eye1('dot',-1,y=350,dx=160),eye1('happy',1,y=360,dx=165,s=.92),eng('<path d="M390 560Q500 530 610 560Q622 566 612 576Q560 630 500 630T388 576Q378 566 390 560Z"/>'),hand('point','translate(560 760) rotate(4)',620))
face('face-with-finger-on-nose',E_('cross',dx=165,y=400,s=.95),Mo('smile',735,150,46),hand('point','translate(590 850) rotate(-6)',680))
face('face-with-hand-to-ear',E_('wide',s=.95,dx=175,y=420,look=(60,0)),B(('flat','up'),215),Mo('o',725,80),hand('wave','translate(985 560) rotate(14) scale(-1 1)',560),scale=.94)
face('face-with-hands-over-ears',E_('squint',y=430,dx=165),B('sad',285,.9),wavy(740,140,2,24,46),hand('flat','translate(82 560) rotate(16)',600),hand('flat','translate(918 560) rotate(-16) scale(-1 1)',600),scale=.94)
face('face-with-palms-on-cheeks',blush(560),E_('shine',dx=160,y=380),B('up',215,.8),Mo('smile',640,115,46),hand('flat','translate(190 770) rotate(14)',540),hand('flat','translate(810 770) rotate(-14) scale(-1 1)',540))
face('thumbs-up-smiley',E_('happy',y=390,dx=170),Grin(578,280,280),hand('thumb','translate(800 800) rotate(-6)',560))
import subprocess
ray=lambda k,r0,r1,w,off:''.join(f'<path d="M{500-w} {500-r0}Q{500-w*.3:.0f} {500-r0-(r1-r0)*.5:.0f} {500+(10 if i%2 else -10)} {500-r1}Q{500+w*.3:.0f} {500-r0-(r1-r0)*.5:.0f} {500+w} {500-r0}Z" transform="rotate({360/k*i+off} 500 500)" fill="url(#sr)"/>' for i in range(k))
faces.DEFS=faces.DEFS.replace('</defs>',G_('sr',(0,'#ffc21f'),(1,'#ff9a0c'))+relief('rsr','#b45a00',10,.6,.4)+'</defs>')
face('sun-with-heart-eyes',E_('heart',y=420),Open(610,235,225),under=fx('rsr',ray(20,420,560,44,0)+ray(20,420,630,34,9)),scale=.80)
def coast(d,amp=15,seed=4):
    """turn a smooth outline into a ragged coastline made of plain points"""
    import re,numpy as np
    rs=np.random.RandomState(seed); o=''
    for sub in d.split('M')[1:]:
        v=list(map(float,re.findall(r'-?\d+\.?\d*',sub))); P=[]; p=np.array(v[:2])
        for i in range(2,len(v),6):
            a,b,c=[np.array(v[i+j:i+j+2]) for j in(0,2,4)]; n=max(3,int(np.hypot(*(c-p))/11))
            P+=[p*(1-t)**3+3*a*t*(1-t)**2+3*b*t*t*(1-t)+c*t**3 for t in np.arange(n)/n]; p=c
        P=np.array(P); n=len(P); T=np.roll(P,-1,0)-np.roll(P,1,0); N=np.stack([T[:,1],-T[:,0]],1)/np.maximum(np.hypot(*T.T),1e-6)[:,None]; w=np.zeros(n)
        for f,k in((max(2,n//9),.6),(max(3,n//4),.5),(max(4,n//2),.3)): w+=k*np.interp(np.arange(n)/n*f,np.arange(f+1),np.append(q:=rs.uniform(-1,1,f),q[0]))
        P=P+N*(amp*w)[:,None]; o+='M'+'L'.join('%.1f %.1f'%tuple(x) for x in P)+'Z'
    return o
def land():
    a='M250 118C330 62 440 40 520 58C560 90 500 120 470 128C500 150 470 190 430 196C400 230 420 260 380 286C340 300 320 270 300 296C290 330 330 340 330 366C300 380 270 350 240 352C190 350 170 300 130 330C110 300 180 170 250 118Z M330 372C400 356 470 400 510 440C560 470 560 520 520 560C500 640 440 700 410 780C390 830 360 820 356 780C350 700 310 640 300 570C280 500 270 410 330 372Z M640 96C740 120 860 220 910 330C940 420 940 500 920 560C880 540 890 470 850 440C800 440 760 400 720 420C690 390 640 400 620 360C610 310 660 300 650 260C620 240 600 200 630 180C610 150 610 110 640 96Z M700 700C750 660 830 660 850 700C840 760 780 820 720 810C690 780 680 730 700 700Z'
    a=coast(a); return f'<g id="continents" data-nofit="1" clip-path="url(#fc)"><path d="{a}" fill="#0a3a1e" opacity=".5" transform="translate(6 10)" filter="url(#b8)"/><path d="{a}" fill="url(#ld)" stroke="url(#ld)" stroke-width="3" stroke-linejoin="round"/><path d="M330 100Q420 60 500 70L460 110Z" fill="#f4f0dc" opacity=".8" filter="url(#b8)"/></g>'
faces.DEFS=faces.DEFS.replace('</defs>',G_('ld',(0,'#d9d48a'),(.35,'#8fbf4a'),(.7,'#57a03c'),(1,'#2f7a34'))+'<filter id="rough" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="4" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="46"/></filter>'+faces._r('eg',(0,'#041a55',0),(.72,'#041a55',0),(.92,'#041a55',.42),(1,'#020d33',.85),c=(.46,.42,.60))+'</defs>')
face('earth-with-heart-eyes','<circle cx="500" cy="500" r="450" fill="url(#earth)"/>',land(),'<circle cx="500" cy="500" r="450" fill="url(#eg)"/><g data-nofit="1" clip-path="url(#fc)"><ellipse cx="430" cy="200" rx="270" ry="130" fill="#fff" opacity=".28" filter="url(#b34)"/></g>',E_('heart',y=420),Grin(612,250,250),head_=None)
bagp='M176 76L236 40L296 78L356 40L416 78L476 40L536 78L596 40L656 78L716 40L776 78L826 48L846 950Q846 975 820 975H180Q154 975 154 950Z'
bagt='<filter id="crumple" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".007 .006" numOctaves="4" seed="8" result="n"/><feDiffuseLighting in="n" surfaceScale="15" lighting-color="#fff" result="l"><feDistantLight azimuth="250" elevation="52"/></feDiffuseLighting><feComposite in="l" in2="SourceGraphic" operator="arithmetic" k1="1.22" k2="0" k3=".06" k4="0" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in"/></filter>'
faces.DEFS=faces.DEFS.replace('</defs>',bagt+relief('rbag','#5a3208',20,.6,.25)+'</defs>')
hole=lambda x:f'<ellipse cx="{x}" cy="450" rx="112" ry="118" fill="#5a3208" opacity=".7" filter="url(#b8)"/><ellipse cx="{x}" cy="452" rx="104" ry="110" fill="#f7b32a"/><ellipse cx="{x}" cy="412" rx="100" ry="64" fill="#7a4200" opacity=".6" filter="url(#b20)"/>'
def creases(seed=5):
    import numpy as np; from scipy.spatial import Delaunay
    rs=np.random.RandomState(seed); P=[]
    for _ in range(4000):
        q=rs.uniform((120,20),(880,1000))
        if all(np.hypot(*(q-r))>74 for r in P): P.append(q)
    P=np.array(P); H=rs.uniform(-1,1,len(P))*30; L=np.array([-.45,-.62,.64]); o=''
    for t in Delaunay(P).simplices:
        a,b,c=[np.array([*P[i],H[i]]) for i in t]; n=np.cross(b-a,c-a); n=n/np.linalg.norm(n); n=n*np.sign(n[2]); k=float(n@L)-.64
        o+=f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}L{c[0]:.0f} {c[1]:.0f}Z" fill="{"#fff3d8" if k>0 else "#4a2806"}" opacity="{min(.34,abs(k)*(.8 if k>0 else .75)):.2f}"/>'
    return f'<clipPath id="bagclip"><path d="{bagp}"/></clipPath><g id="paper-creases" data-nofit="1" clip-path="url(#bagclip)"><g filter="url(#b4)">{o}</g></g>'
face('paper-bag-face',fx('rbag',f'<path d="{bagp}" fill="url(#paper)"/>'),creases(),'<path d="M700 60L826 48L846 950Q846 975 820 975H742Z" fill="#6b3f10" opacity=".22"/><path d="M700 70L742 970" stroke="#fff0cf" stroke-width="7" opacity=".45" filter="url(#b4)"/><path d="M154 830L742 846L846 800" fill="none" stroke="#6b3f10" stroke-width="8" opacity=".35" filter="url(#b4)"/>',hole(320),hole(580),eng('<ellipse cx="320" cy="456" rx="44" ry="66"/><ellipse cx="580" cy="456" rx="44" ry="66"/>'),eng('<rect x="330" y="690" width="240" height="46" rx="23"/>'),head_=None)
if __name__=='__main__': save('build/faces1')
