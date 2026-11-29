from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W,H=1024,1024
BG=(11,18,32); PANEL=(20,32,54); CARD=(26,42,70); LINE=(56,84,128)
TXT=(240,244,250); MUT=(168,184,208); ACC=(255,196,64); RED=(255,92,92); GRN=(92,220,150); BLU=(96,180,255); ORG=(255,150,80)

def F(sz,b=False):
    names=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
           "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if b else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    for n in names:
        if os.path.exists(n): return ImageFont.truetype(n,sz)
    return ImageFont.load_default()

img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)

# header
d.rectangle([0,0,W,86],fill=(8,12,24))
d.text((22,10),"THE WORLD IN ONE DAY",font=F(30,True),fill=ACC)
d.text((22,46),"Sunday 29 November 2026  •  32 verified stories  •  all dated 29 Nov 2026",font=F(15,True),fill=TXT)
d.text((W-22,16),"29 NOV",font=F(26,True),fill=TXT,anchor="ra")
d.text((W-22,46),"2026",font=F(18,True),fill=MUT,anchor="ra")
d.rectangle([0,86,W,90],fill=ACC)

# map strip with pins
d.rounded_rectangle([14,98,W-14,196],radius=10,fill=PANEL,outline=LINE,width=1)
d.text((26,106),"WORLD MAP — WHERE IT HAPPENED (numbered pins = cards below)",font=F(12,True),fill=MUT)
# stylized continents as blobs
blobs=[(60,150,70,26),(170,165,46,34),(300,145,60,28),(380,140,40,24),(450,150,90,30),(560,150,60,34),(660,145,80,30),(770,160,70,28),(880,150,60,24),(950,170,36,22)]
for x,y,w,h in blobs: d.ellipse([x-w//2,y-h//2,x+w//2,y+h//2],fill=(38,64,102),outline=LINE)
pins=[(1,318,148),(2,452,150),(3,505,158),(4,400,142),(5,430,158),(6,565,152),(7,445,162),(8,448,166),(9,95,152),(10,640,140),(11,432,156),(12,130,150),(13,330,150)]
for n,x,y in pins:
    d.ellipse([x-10,y-10,x+10,y+10],fill=RED,outline=(255,255,255),width=1)
    d.text((x,y),str(n),font=F(11,True),fill=(255,255,255),anchor="mm")

# 13 lead cards: 3 cols x 5 rows minus map? grid 3x5=15 slots, 13 cards + 2 info
cards=[
 ("1","SPAIN VOTES","38.7M","voters • 350 seats\n176 = majority\nPP 31.4% v PSOE 29.1%","Reuters","CONFIRMED",RED),
 ("2","AFGHANISTAN BLAST","10 dead","110 wounded, mostly\nchildren, Kunar school","The Hindu","CONFIRMED",RED),
 ("3","MYANMAR STRIKES","~60 killed","3 days airstrikes\n21 at Moe Bye wedding","Witnesses","REPORTED",RED),
 ("4","UKRAINE DRONES","1,246","drones Russia says\ndowned; 10 civilians dead","AP/Reuters","REPORTED",ORG),
 ("5","GAZA — MSF","17 staff","killed in Gaza total\n2 watchmen funerals held","MSF","CONFIRMED",RED),
 ("6","TAIWAN VOTES","62% YES","nuclear referendum\n7.43M yes • KMT 11/22","Election auth.","CONFIRMED",BLU),
 ("7","HORMUZ TANKERS","2 tankers","exploded, hit mines\nnear Khasab port","IRGC Navy","REPORTED",ORG),
 ("8","KUWAIT STRIKE","2 killed","Italian Rheinmetall\ntechnicians, drone debris","Kuwait Def.Min.","CONFIRMED",RED),
 ("9","LOS ANGELES QUAKE","M5.0","off Manhattan Beach\nLAX tiles fell, 0 injuries","USGS","OFFICIAL",GRN),
 ("10","KAMCHATKA QUAKE","M6.7","191 km deep, Russia\n260k felt shaking","USGS","OFFICIAL",GRN),
 ("11","ISRAEL UNITY TALKS","PM first?","Netanyahu offers\nEisenkot rotation deal","BBC","REPORTED",BLU),
 ("12","USAF CLOUD HACK","Cloud One","flagship cloud breached\nMS/Amazon/Oracle data","Reuters","REPORTED",ORG),
 ("13","DAVIS CUP FINAL","ITA v ESP","today Bologna 15:00\nAlcaraz leads Spain","ATP/ITF","CONFIRMED",GRN),
]
tagcol={"OFFICIAL":GRN,"CONFIRMED":BLU,"REPORTED":ORG}
x0,y0=14,206; cw,ch,gap=324,96,7
for i,(n,title,big,body,src,tag,col) in enumerate(cards):
    cx=x0+(i%3)*(cw+gap); cy=y0+(i//3)*(ch+gap)
    d.rounded_rectangle([cx,cy,cx+cw,cy+ch],radius=9,fill=CARD,outline=LINE,width=1)
    d.ellipse([cx+8,cy+8,cx+30,cy+30],fill=col)
    d.text((cx+19,cy+19),n,font=F(12,True),fill=(10,14,24),anchor="mm")
    d.text((cx+38,cy+8),title,font=F(14,True),fill=TXT)
    tc=tagcol[tag]
    tw=d.textlength(tag,font=F(10,True))+12
    d.rounded_rectangle([cx+cw-tw-8,cy+8,cx+cw-8,cy+24],radius=6,fill=tc)
    d.text((cx+cw-tw/2-8,cy+16),tag,font=F(10,True),fill=(10,14,24),anchor="mm")
    d.text((cx+12,cy+32),big,font=F(24,True),fill=ACC)
    for j,ln in enumerate(body.split("\n")): d.text((cx+12,cy+62+j*13),ln,font=F(12),fill=MUT)
    d.text((cx+cw-10,cy+ch-14),"src: "+src,font=F(10,True),fill=BLU,anchor="ra")

# timeline strip
ty=y0+5*(ch+gap)+2
d.rounded_rectangle([14,ty,W-14,ty+52],radius=9,fill=PANEL,outline=LINE,width=1)
d.text((26,ty+6),"UTC TIMELINE — SUNDAY 29 NOVEMBER 2026",font=F(12,True),fill=MUT)
tl=[("00:00","Day opens UTC"),("01:15","M6.7 Kamchatka"),("06:03","M5.2 Maluku Sea"),("06:10","M5.5 NZ"),("08:00","Spain polls open"),("14:00","Davis Cup final"),("19:00","Spain polls close")]
for i,(t,lab) in enumerate(tl):
    x=40+i*140
    d.ellipse([x-5,ty+26,x+5,ty+36],fill=ACC)
    d.text((x,ty+20),t,font=F(11,True),fill=TXT,anchor="ma")
    d.text((x,ty+38),lab,font=F(9),fill=MUT,anchor="ma")

# day in numbers
ny=ty+60
d.rounded_rectangle([14,ny,W-14,ny+58],radius=9,fill=(24,20,10),outline=ACC,width=1)
d.text((26,ny+6),"DAY IN NUMBERS",font=F(12,True),fill=ACC)
nums=[("38.7M","Spain voters"),("1,246","drones claimed"),("10 / 110","Kunar dead/hurt"),("62%","Taiwan nuclear YES"),("M6.7 + M5.0","biggest quakes"),("17","MSF staff lost")]
for i,(v,l) in enumerate(nums):
    x=30+i*166
    d.text((x,ny+22),v,font=F(16,True),fill=TXT)
    d.text((x,ny+42),l,font=F(10),fill=MUT)

# more stories 14-32
my=ny+66
d.text((22,my),"MORE OF THE DAY — stories 14–32 (all first reported 29 Nov 2026)",font=F(13,True),fill=ACC)
more=["14 Karachi: collapsed building toll rises to 11",
"15 Ibiza: Malta tanker capsizes, 7,000t fuel, 1 crew dead (BBC)",
"16 Falklands: tribunal rejects Argentina bid 18–3",
"17 Costa Rica: UN rapporteur Albanese freed after 2 nights held",
"18 Saudi: intercepts Houthi missiles aimed at Riyadh",
"19 Gaza: Hamas says al-Hayya survived Israeli strike",
"20 New York: 100th Macy's Parade held after storm postponement",
"21 US East Coast: Thanksgiving storm cleanup, 66 mph gusts",
"22 Switzerland: referendums today — VAT, fireworks, marriage tax",
"23 India: DMK backs delimitation bill, 97 MP seats redrawn",
"24 Chess: Gukesh–Sindarov Game 4 drawn, level 2–2",
"25 New Zealand: M5.5 quake 291 km NE of Tauranga (USGS)",
"26 Indonesia: M5.2 Maluku Sea quake near Manado (USGS)",
"27 Gulf of Aden: hijacked ship crew safe, armed men leave",
"28 UK: pensions cyber-attack outage, payments continued",
"29 Ukraine: Zelensky — Benghazi strike sank Merkury, no EU notice",
"30 Games: GTA VI reported $3.79B day-one sales",
"31 Music: Duran Duran guitarist Andy Taylor dies aged 65",
"32 N. Korea: Kim urges wider tactical-nuclear missions"]
for i,s in enumerate(more):
    col=i%2; row=i//2
    d.text((22+col*500,my+18+row*13),s,font=F(10),fill=TXT)

fy=my+18+10*13+6
d.rectangle([0,fy,W,H],fill=(8,12,24))
d.rectangle([0,fy,W,fy+3],fill=ACC)
d.text((22,fy+10),"DATE CHECK ✓  Every story above happened or was first reported on Sunday 29 November 2026 (any timezone).",font=F(12,True),fill=GRN)
d.text((22,fy+28),"Stories from other days were excluded. Sources named on each card. make.fun news-image-20261129 • v1 — day still ongoing, final update later.",font=F(10),fill=MUT)

img.save("entry.png",optimize=True)
print("saved",img.size,os.path.getsize("entry.png"))
