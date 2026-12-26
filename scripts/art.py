"""Small, original editorial prints that travel with each edition."""
from market import MARKET
PALETTES=['173435 b1efe2 ff894f fff1c6','292054 c7c4ff ff754e fff5d1','263c75 98d9fe ffc537 fff9e7','65213c ffd2bb e54c59 ffe590','412c23 f5da9c ec692d fff4dd','10345c addbc1 008971 f9f5b8','153339 d3e58b ff7854 fff7da','34285f f9c4da 8265e6 fff0c6','002d53 8ae4ef 0076ae fbe88d','632933 f5ada0 dc5131 ffedd2']
def printart(a,code):
    i=next(i for i,v in enumerate(list(MARKET.values())[code]) if v==a)
    ink,sky,wall,light=['#'+x for x in PALETTES[(code*3+i)%10].split()]
    def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
    def path(d,c):return f'<path d="{d}" fill="{c}"/>'
    def disc(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    def tower(x,y,w):
        return rect(x,y,w,160-y,wall)+path(f'M{x+w} {y}l20 10V160h-20Z',ink)+''.join(rect(x+5,y+6+k*13,w-10,5,light) for k in range((156-y)//13))
    def house(x,y,w):
        return rect(x,y,w,78,light)+path(f'M{x} {y}l{w/2} -28 {w/2} 28Z',light)+path(f'M{x+w/2} {y-28}h60l{w/2} 28h-60Z',ink)+rect(x+w,y,60,70,wall)+rect(x+w/2-6,y+9,12,40,ink)+rect(x+w+7,y+8,40,10,ink)
    def tree(x,y):
        return rect(x-2,y,4,70,ink)+disc(x,y,13,ink)+disc(x,y-10,9,ink)
    s=rect(0,0,320,160,sky)+disc(245 if i%2==0 else 72,55,37,light)
    s+=path('M0 95Q60 51 152 105T320 78V160H0Z',wall)
    s+=path('M0 119Q65 94 164 131T320 92V160H0Z',ink)
    if i in [0,2,5]:
        s+=''.join(tower(x,y,w) for x,y,w in [[(30,68,40),(85,24,64),(170,88,55)],[],[(54,44,55),(135,15,44),(200,83,30)],[],[],[(100,80,76),(195,40,71),(275,77,44)]][i])+tree(15,110)+tree(287,116)
    elif i in [1,3,9]:
        if i==9:s+=tower(129,30,50)+tower(199,47,48)
        s+=''.join(house(x,105 if i!=1 else 95,w) for x,w in ([ (100,92)] if i==1 else [(19,45),(116,45),(213,45)]))+tree(66,106)+tree(297,97)
    elif i==6:
        s+=path('M40 145V80L110 47V80L180 47V80L250 47V145Z',light)+rect(250,47,37,100,ink)+rect(60,98,159,50,wall)+rect(253,21,13,70,ink)
    else:
        s+=path('M0 155L192 99L320 132V160H0Z',light)+path('M52 160L193 103L110 160ZM140 160L201 105L213 160ZM246 160L207 105L312 160Z',wall)
        if i==7:s+=house(145,84,35)+tree(123,83)
        if i==4:s+=tower(34,45,48)+tower(103,75,39)+house(141,108,42)
        if i==8:s+=rect(83,26,5,124,ink)+rect(42,33,183,5,ink)+rect(192,33,2,50,ink)+rect(178,79,32,13,ink)
    return f'<svg class="print" aria-hidden="true" viewBox="0 0 320 160" preserveAspectRatio="xMidYMid slice"><g transform="{"translate(320 0) scale(-1 1)" if code%2 else ""}">{s}{rect(0,146,320,14,ink)}</g></svg>'
