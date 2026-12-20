"""Original Christmas Eve illustration, drawn entirely with Pillow primitives."""
from pathlib import Path
import math
import random
from PIL import Image, ImageDraw

SIZE = 1024
SCALE = 3
im = Image.new('RGB', (SIZE * SCALE, SIZE * SCALE), '#172b4b')
d = ImageDraw.Draw(im)
C = {'ink': '#492e32', 'fur': '#bd7951', 'light': '#dda477',
     'cream': '#f7ddad', 'red': '#d34443', 'darkred': '#922d3d',
     'gold': '#f6c65e', 'snow': '#f4f8f9', 'blue': '#c7dfeb'}

def box(b):
    return tuple(round(v * SCALE) for v in b)

def ellipse(b, fill, outline=None, width=1):
    d.ellipse(box(b), fill, outline, round(width * SCALE))

def poly(points, fill):
    d.polygon([(round(x*SCALE), round(y*SCALE)) for x, y in points], fill)

def line(points, fill, width=1):
    pts = [(round(x*SCALE), round(y*SCALE)) for x, y in points]
    d.line(pts, fill, round(width*SCALE), joint='curve')
    r = width/2
    for x,y in (points[0], points[-1]):
        ellipse((x-r,y-r,x+r,y+r), fill)

def curve(points, fill, width=1):
    # Cubic Bezier; a polyline at supersampled resolution has smooth joins.
    a,b,c,e = points
    path=[]
    for i in range(101):
        t=i/100; u=1-t
        path.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0],
                     u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    line(path, fill, width)

def rounded(b, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box(b), round(radius*SCALE), fill, outline, round(width*SCALE))

# Quiet, snowy midnight, with a subtle vertical sky gradient.
for y in range(SIZE):
    t=y/SIZE
    rgb=tuple(round(a+(b-a)*t) for a,b in zip((20,34,65),(49,83,106)))
    d.rectangle((0,y*SCALE,SIZE*SCALE,(y+1)*SCALE), fill=rgb)

ellipse((690,75,869,254), '#263d5b')
ellipse((705,88,857,240), '#ffedbd')
ellipse((731,119,752,140), '#efdaa9')
ellipse((805,166,832,193), '#efdaa9')
ellipse((745,199,759,213), '#efdaa9')

random.seed(23)
for _ in range(58):
    x=random.randint(40,985); y=random.randint(40,630)
    if 680 < x < 880 and y < 260:
        continue
    r=random.choice([1.5,2,2.5,3])
    ellipse((x-r,y-r,x+r,y+r), '#d8e6ec')
for x,y,r in [(119,139,8),(464,97,7),(595,241,7),(913,319,7),(76,370,6)]:
    poly([(x,y-r),(x+2,y-2),(x+r,y),(x+2,y+2),(x,y+r),(x-2,y+2),(x-r,y),(x-2,y-2)], '#fce7b7')

# Distant evergreen silhouettes.
def pine(x,y,h,color):
    line([(x,y-h*.5),(x,y+8)],color,8)
    for level in range(3):
        top=y-h+level*h*.22
        w=h*(.24+level*.055)
        poly([(x,top),(x-w,top+h*.52),(x+w,top+h*.52)],color)
for x,y,h in [(30,696,220),(115,700,156),(190,689,206),(663,689,192),(961,705,244),(1018,710,188)]:
    pine(x,y,h,'#213f54')
for x,y,h in [(55,731,143),(598,714,119),(917,733,145)]:
    pine(x,y,h,'#2b5061')
poly([(0,750),(120,720),(251,738),(409,711),(558,732),(736,715),(896,730),(1024,709),(1024,1024),(0,1024)], C['snow'])
curve([(0,852),(312,783),(710,938),(1024,816)], '#e7f0f5', 36)
ellipse((131,755,688,862), C['blue'])
ellipse((703,776,998,827), C['blue'])

# Waiting sleigh: brass runners, red curled prow, upholstered seat.
curve([(703,800),(765,831),(918,827),(974,783)], C['ink'], 14)
curve([(703,800),(765,831),(918,827),(974,783)], C['gold'], 8)
line([(767,753),(761,804)],C['gold'],8)
line([(903,755),(920,805)],C['gold'],8)
rounded((785,597,944,744),24,C['darkred'],C['ink'],5)
rounded((802,609,929,697),17,'#b83c46')
line([(922,615),(942,594)],C['gold'],7)

# Santa, seated in profile-ish view with an unmistakably grumpy eyebrow.
# Legs, one planted boot, one raised/tapping boot.
line([(843,680),(810,729),(817,765)],C['ink'],34)
line([(843,680),(810,729),(817,757)],C['red'],25)
rounded((787,751,838,775),10,'#303442')
line([(883,683),(901,722),(932,750)],C['ink'],32)
line([(883,683),(901,722),(927,745)],C['red'],24)
line([(922,747),(932,756)],'#fff3dc',20)
rounded((921,750,969,772),10,'#303442')

ellipse((786,543,923,716),C['red'],C['ink'],5)
rounded((799,683,909,710),10,'#fff0d8')
line([(804,677),(906,679)],'#53363a',14)
rounded((848,668,872,690),4,C['gold'])
rounded((854,673,866,685),2,'#53363a')
# Ears, face, hat.
ellipse((788,477,815,516),'#e7ab85',C['ink'],4)
ellipse((801,453,892,554),'#efbc95',C['ink'],4)
poly([(803,473),(801,433),(823,395),(863,404),(894,449),(907,453),(893,471)],C['red'])
curve([(816,421),(847,397),(875,408),(904,439)],C['red'],23)
ellipse((892,428,922,458),'#fff1d9',C['ink'],3)
rounded((796,450,897,476),10,'#fff1d9',C['ink'],3)
# Beard silhouette, little face inset, nose, moustache.
poly([(808,505),(817,541),(834,567),(854,583),(878,552),(890,516),(869,509),(850,529),(830,514)],'#fff2dc')
ellipse((807,490,836,516),'#efbc95')
ellipse((807,492,828,508),'#e39a7b')
line([(827,486),(839,490)],C['ink'],4)
line([(864,489),(875,485)],C['ink'],4)
ellipse((829,495,833,501),C['ink'])
ellipse((866,495,870,501),C['ink'])
ellipse((838,502,858,518),'#df9676')
curve([(815,522),(831,508),(838,517),(847,519)],'#fff6e6',13)
curve([(847,519),(858,512),(865,516),(875,523)],'#fff6e6',13)
line([(839,538),(852,536)],'#906352',3)
# Crossed sleeves, cream cuffs, mittens on opposite arms.
line([(807,578),(838,616),(892,596)],C['ink'],31)
line([(807,578),(838,616),(892,596)],C['darkred'],23)
line([(896,577),(870,616),(815,602)],C['ink'],31)
line([(896,577),(870,616),(815,602)],C['red'],23)
line([(825,599),(820,613)],'#fff0d8',15)
ellipse((801,592,825,612),'#e9b58c',C['ink'],2)
line([(884,590),(891,603)],'#fff0d8',15)
ellipse((889,580,911,601),'#e9b58c',C['ink'],2)
# Sleigh's side panel in front of Santa's legs.
poly([(736,687),(764,704),(933,704),(949,683),(950,749),(923,778),(778,778),(751,751)],C['red'])
curve([(736,687),(755,721),(914,714),(949,683)],C['gold'],6)
curve([(757,747),(809,779),(896,770),(927,745)],C['darkred'],5)
curve([(940,703),(948,665),(982,664),(977,687)],C['ink'],8)
curve([(940,703),(948,665),(982,664),(977,687)],C['gold'],5)
# A simple ornamental swoosh, not writing.
curve([(799,738),(833,713),(891,758),(908,731)],'#f0ac58',4)
# The impatient boot projects beyond the sleigh, with room for tap marks.
line([(944,731),(958,741)],C['red'],22)
line([(952,733),(955,749)],'#fff0d8',13)
rounded((956,733,997,755),9,'#303442')
line([(965,769),(969,763)],'#7c9bad',3)
line([(990,763),(996,769)],'#7c9bad',3)
line([(979,777),(979,770)],'#7c9bad',3)

# Slack reins visibly sag between the animal and the waiting sleigh.
curve([(340,620),(470,844),(667,809),(756,680)],C['ink'],6)
curve([(346,631),(493,876),(691,824),(766,682)],'#a77c61',4)

# Pillow: a lumpy green gift sack with a tied mouth, not a bed.
ellipse((147,669,355,789),'#397b65',C['ink'],5)
curve([(168,749),(222,780),(288,768),(316,741)],'#28614f',7)
poly([(304,710),(342,658),(354,694),(382,685),(356,732)],'#4b9573')
line([(319,716),(350,734)],'#e8bd61',8)
line([(335,723),(359,753)],'#e8bd61',4)
line([(338,724),(366,717)],'#e8bd61',4)

# Rear legs lie relaxed, with dark hooves pointing to the right.
line([(532,733),(615,790),(674,794)],C['ink'],47)
line([(532,733),(615,790),(674,794)],'#9e6148',38)
line([(658,793),(680,793)],'#4a3436',39)
line([(489,753),(550,823),(613,825)],C['ink'],48)
line([(489,753),(550,823),(613,825)],C['fur'],39)
line([(600,825),(624,825)],'#4a3436',40)
# Body, rump and tiny tail.
ellipse((298,581,661,791),C['fur'],C['ink'],5)
ellipse((348,635,621,782),C['light'])
ellipse((614,612,669,650),C['cream'],C['ink'],4)
# One complete chest strap, including visible buckle and bells.
curve([(451,588),(463,643),(445,718),(417,771)],C['ink'],26)
curve([(451,588),(463,643),(445,718),(417,771)],C['red'],18)
rounded((433,660,463,697),5,C['gold'],C['ink'],3)
rounded((440,667,456,689),2,C['darkred'])
line([(444,677),(461,680)],C['gold'],3)
for x,y in [(454,621),(437,721),(423,754)]:
    ellipse((x-13,y-10,x+13,y+16),C['gold'],C['ink'],2)
    line([(x-6,y+8),(x+6,y+8)],'#9a663c',2)
    ellipse((x-2,y+5,x+2,y+10),'#9a663c')
# The second strap is attached only at its upper end and spills onto the snow.
curve([(492,597),(551,646),(514,781),(560,839)],C['ink'],19)
curve([(492,597),(551,646),(514,781),(560,839)],C['red'],12)
curve([(560,839),(582,865),(641,860),(665,871)],C['ink'],19)
curve([(560,839),(582,865),(641,860),(665,871)],C['red'],12)
# Open, C-shaped gold buckle and projecting tongue, visibly disconnected.
line([(670,858),(690,863),(684,887),(662,881)],C['ink'],9)
line([(670,858),(690,863),(684,887),(662,881)],C['gold'],5)
line([(685,874),(702,863)],C['gold'],5)
for x,y in [(611,858),(629,862),(647,867)]:
    ellipse((x-2,y-2,x+2,y+2),'#692f37')

# Near foreleg bent comfortably under the chin.
line([(365,704),(391,772),(329,789)],C['ink'],44)
line([(365,704),(391,772),(329,789)],C['light'],35)
line([(318,790),(339,787)],'#4a3436',34)

# Large branching antlers behind the head.
for pts in [[(285,562),(277,510),(246,472),(232,414),(238,363)],
            [(311,554),(330,495),(366,456),(374,395),(365,354)]]:
    line(pts,C['ink'],21)
    line(pts,'#e7c18a',13)
for pts in [[(244,465),(205,449),(190,419)],[(233,420),(200,393),(199,367)],
            [(278,510),(291,473),(285,442)],[(332,493),(322,449),(330,425)],
            [(370,438),(404,412),(415,377)],[(374,398),(398,375),(398,353)]]:
    line(pts,C['ink'],15)
    line(pts,'#e7c18a',9)
# Floppy ears.
ellipse((300,525,375,563),C['fur'],C['ink'],4)
ellipse((319,535,360,548),'#e9b294')
poly([(255,544),(215,517),(201,531),(217,562),(255,572)],C['fur'])
line([(215,533),(242,554)],'#e9b294',10)
# Neck merges into cheek; muzzle sinks into sack.
ellipse((245,550,391,705),C['fur'],C['ink'],5)
ellipse((179,567,326,703),C['light'],C['ink'],5)
ellipse((165,622,274,699),C['cream'])
# Sleepy closed eye with relaxed lashes and tiny smile.
curve([(234,604),(245,618),(263,620),(277,606)],C['ink'],5)
line([(242,613),(237,620)],C['ink'],3)
line([(252,617),(251,624)],C['ink'],3)
curve([(202,670),(217,678),(228,675),(237,668)],C['ink'],3)
ellipse((204,636,227,650),'#d98b77')
# Red nose and attached translucent-looking sleep bubble.
ellipse((151,610,198,651),C['red'],C['ink'],4)
ellipse((160,616,173,624),'#f78a7b')
ellipse((100,568,157,625),'#a8cfdd','#e0f4f7',3)
ellipse((110,577,124,586),'#ecf8f6')
line([(150,617),(157,624)],'#e0f4f7',3)

# Exactly three Zs, built from polygons rather than font glyphs.
def zed(x,y,w,h):
    t=w*.22
    pts=[(x,y),(x+w,y),(x+w,y+t),(x+t*1.3,y+h-t),
         (x+w,y+h-t),(x+w,y+h),(x,y+h),(x,y+h-t),
         (x+w-t*1.3,y+t),(x,y+t)]
    poly(pts,'#e4edf2')
zed(118,483,35,44)
zed(125,389,48,59)
zed(178,265,66,77)

# A few foreground flakes and drifts, leaving all expressions unobstructed.
for x,y,r in [(68,649,4),(418,313,4),(577,483,4),(706,568,3),(958,544,4),(88,832,4),(747,908,4),(424,916,3)]:
    ellipse((x-r,y-r,x+r,y+r),'#f4f8f9')
curve([(101,811),(131,803),(159,806),(178,812)],'#ddeaf1',5)
curve([(705,864),(729,858),(750,860),(770,863)],'#ddeaf1',4)

im = im.resize((SIZE,SIZE), Image.Resampling.LANCZOS)
im.save(Path(__file__).with_name('entry.png'), optimize=True)
print(f'entry.png: {im.width}x{im.height}, {Path(__file__).with_name("entry.png").stat().st_size} bytes')
