"""Capas editoriais do catálogo. Os diagramas técnicos têm arquivos próprios."""
from rostos import photo_data


def stroke(d, color='#a3ebe9', width=2, opacity=1):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round"/>'


def disc(x, y, r, fill='#97ece9', opacity=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" opacity="{opacity}"/>'


def panel(x,y,w,h, fill='#1b425b', border='#6294ab', radius=13):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{border}" stroke-opacity=".75" stroke-width="1.4"/>'


def type_label(x,y,text,size=24,color='#e3f5ff'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="ui-monospace, monospace" font-size="{size}">{text}</text>'


def file_icon(x,y):
    return f'<g transform="translate({x} {y})">{panel(0,0,100,127)}{stroke("M22 19h37l17 16v69H22z M59 19v16h17 M33 61h31m-31 13h28m-28 13h22",width=2.5)}</g>'


def render(content, start, end, accent):
    rings = ''.join(f'<circle cx="446" cy="126" r="{r}" fill="none" stroke="{accent}"/>' for r in (92,130,168,206))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 285" width="600" height="285">
<defs>
  <linearGradient id="background" x2="1" y2="1"><stop stop-color="{start}"/><stop offset="1" stop-color="{end}"/></linearGradient>
  <radialGradient id="glow"><stop stop-color="{accent}" stop-opacity=".25"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{accent}" stroke-opacity=".13"/></pattern>
</defs>
<rect width="600" height="285" fill="url(#background)"/>
<rect width="600" height="285" fill="url(#grid)"/>
<ellipse cx="364" cy="138" rx="315" ry="180" fill="url(#glow)"/>
<g opacity=".14">{rings}</g>
{content}
</svg>
'''


def covers():
    teal = '#9aebdf'
    gold = '#f0c275'
    ice = '#b4dcff'

    gabi = f'''<defs>
  <clipPath id="portrait"><rect x="205" y="15" width="264" height="255" rx="28"/></clipPath>
  <linearGradient id="edge"><stop stop-color="#112740" stop-opacity=".91"/><stop offset="1" stop-color="#112740" stop-opacity="0"/></linearGradient>
</defs>
<image x="205" y="15" width="264" height="255" preserveAspectRatio="xMidYMid slice" clip-path="url(#portrait)" xlink:href="data:image/jpeg;base64,{photo_data('frontal')}"/>
<rect x="205" y="15" width="264" height="255" rx="28" fill="none" stroke="#68c7c6" stroke-opacity=".52"/>
<rect x="205" y="15" width="208" height="255" fill="url(#edge)" clip-path="url(#portrait)" opacity=".32"/>
{stroke('M239 96V62h40 M395 62h40v34 M435 191v34h-40 M279 225h-40v-34',teal,3)}
{stroke('M120 132h105 M471 132h40l16-16h24',teal,2,.75)}
{disc(120,132,4,gold)}{disc(552,116,4,gold)}
{stroke('M78 202h66m-33-13h42m-24 25h40',ice,1.6,.54)}'''

    digest = panel(163,68,274,148,'#102e43','#77c4c9',20)
    digest += ''.join(stroke(f'M183 {y}h{w}',teal,3,.37) for y,w in [(88,77),(99,47),(186,156),(198,115)])
    digest += type_label(186,155,'SHA-256',50)
    digest += stroke('M114 106h30l19 18 M91 163h52l20-17 M437 145h47l22-22h41',teal,2.5,.83)
    digest += ''.join(disc(x,y,r,gold) for x,y,r in [(114,106,4),(91,163,4),(547,123,4)])

    layers = ''
    for top, fill in [(152,'#26456d'),(120,'#2b6082'),(86,'#2f8991')]:
        layers += f'<path d="M154 {top+38}l143-54 150 56-143 56Z" fill="{fill}" stroke="#98e3f1" stroke-width="1.9"/>'
    layers += stroke('M229 113l71-27 72 27-71 28Z M256 122l45 16 48-18',teal,2.4,.77)
    layers += stroke('M108 196h57m262-75h57m-36 95h65',ice,2,.54)
    layers += disc(108,196,4,gold)+disc(484,121,4,gold)+disc(513,216,4)

    signed = file_icon(171,77)+panel(306,102,126,92,'#235157','#92ded2',15)
    signed += stroke('M330 153l17-17 14 15 35-32',teal,5)+stroke('M271 141h35',gold,2)
    signed += stroke('M456 112h35m-31 72h51',ice,2,.47)

    audit = stroke('M91 193h418 M149 70v137m104-115v115m106-126v126m97-141v141',ice,1.5,.48)
    audit += stroke('M91 166h58l104-40 106 16 97-48h53',teal,3)
    audit += ''.join(disc(x,y,8,gold if i==2 else teal)+disc(x,y,15,teal,.15) for i,(x,y) in enumerate([(149,166),(253,126),(359,142),(456,94)]))
    audit += ''.join(panel(x,209,38,9,'#446b80','#446b80',4) for x in [130,234,340,437])

    lens = file_icon(146,72)
    lens += f'<circle cx="354" cy="127" r="63" fill="#22546e" fill-opacity=".72" stroke="{teal}" stroke-width="4"/>'
    lens += stroke('M401 174l59 55 M310 127h88m-44-44v88',ice,3.3,.85)
    lens += disc(354,127,14,gold,.75)+stroke('M284 127h-38',teal,1.5,.55)

    custody = ''.join(panel(x,99,96,87,fill,'#86d1d4') for x,fill in [(110,'#28536a'),(252,'#245963'),(394,'#28536a')])
    custody += stroke('M206 142h46m96 0h46 M223 137l8 5-8 5 M365 137l8 5-8 5',gold,2.3)
    custody += stroke('M137 128h42v28h-42z M279 140h42v22h-42z M286 140v-8a14 14 0 0 1 28 0v8 M421 126h42v32h-42z M430 141l9 8 14-16',teal,2.7)

    contract = panel(143,68,89,149,'#2c3559','#9fa2da',17)+file_icon(268,78)
    contract += stroke('M165 103h45m-44 14h38m-38 14h30m21 60h-45',ice,2.2)
    contract += stroke('M367 142h54l21-20 M430 111h23v23m-14 26 11 11 19-23',teal,2.8)
    contract += disc(454,129,46,gold,.13)

    writing = panel(113,68,374,149,'#33374c','#929dc6',18)
    writing += stroke('M142 180h315',ice,1.5,.52)
    writing += stroke('M141 165c41-23 47-66 67-56s-21 61-2 57 29-45 47-39-8 51 15 36 33-40 47-30-8 32 13 27 47-38 66-26-8 17 15 17l44-21',gold,4.3)
    writing += ''.join(disc(x,y,5,teal) for x,y in [(141,165),(207,109),(269,163),(395,134),(453,130)])

    support = file_icon(248,68)
    support += stroke('M248 132h-42l-23-23h-42m207 24h44l23 32h43',teal,2.6)
    support += ''.join(disc(x,y,28,'#30afad',.22)+disc(x,y,7,gold) for x,y in [(141,109),(458,165)])
    support += stroke('M177 185h40m168-94h41',ice,1.4,.48)

    screenshot = panel(133,66,334,153,'#233852','#7facce',14)+stroke('M133 90h334',ice,1.6,.7)
    screenshot += ''.join(disc(x,79,3,gold if x==178 else teal) for x in [154,166,178])
    screenshot += panel(211,108,178,85,'#2c596f','#6695b0',9)+stroke('M228 185v-18m0-50v18 M371 117v18m0 50v-18 M228 117h21m101 0h21m0 68h-21m-122 0h21',teal,2.5)
    screenshot += stroke('M255 147h94m-94 13h77',ice,2,.58)

    software = panel(137,66,326,153,'#17393e','#6fbfb3',18)+stroke('M137 90h326',teal,1.8,.6)
    software += stroke('M250 123l-37 20 37 20 m101-40 37 20-37 20 m-36-50-26 61',teal,4.5)+disc(160,78,3,gold)+disc(173,78,3)+disc(186,78,3)
    software += stroke('M105 181h32m326-71h32',gold,2,.78)

    illustrations = {
        'quadrantes': (gabi,'#0d1b36','#153d55','#43a9a6'),
        'hash': (digest,'#082337','#123c50','#5fd3bd'),
        'arquivo': (layers,'#102440','#183d60','#63b4dc'),
        'assinatura': (signed,'#10253c','#234950','#72cfb3'),
        'logs': (audit,'#122740','#174e58','#75d6c2'),
        'forense': (lens,'#10203a','#224568','#67b9ef'),
        'custodia': (custody,'#112b3e','#174d55','#66d5c3'),
        'contrato': (contract,'#1b233f','#383d61','#b2b1e8'),
        'escrita': (writing,'#292a42','#493c50','#d8b16d'),
        'assistencia': (support,'#11273e','#244b58','#86cbbc'),
        'captura': (screenshot,'#12223c','#27435c','#76c5de'),
        'software': (software,'#102d37','#1a4744','#82ccb6'),
    }
    return {name:render(*art) for name,art in illustrations.items()}
