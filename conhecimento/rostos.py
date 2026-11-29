"""Figuras didáticas com o avatar institucional da Gabi."""
from base64 import b64encode
from functools import cache
from html import escape
from math import dist
from pathlib import Path


PHOTO = Path(__file__).with_name('fotos')
PANEL_X, PANEL_Y, SIZE = 206, 73, 188
# Coordenadas marcadas visualmente no avatar de 640 × 640, antes do recorte.
CROP_X, CROP_Y, CROP_SIZE = 133, 24, 376
POINTS = {
    'cantos_esq': ((238,216),(293,218)),
    'cantos_dir': ((342,217),(390,213)),
    'pupilas': ((266,215),(366,214)),
    'base_nasal': ((292,276),(350,275)),
    'comissuras': ((272,306),(371,304)),
    'mento': ((321,383),),
}
DARK, MUTED, ACCENT = '#182f45','#3b536a','#936126'
CYAN, YELLOW = '#8df5ee','#ffdb89'


@cache
def photo_data(key):
    file = PHOTO / f'gabi-{key}.jpg'
    return b64encode(file.read_bytes()).decode('ascii')


def photo(key,x,y,width,height=None):
    height = height or width
    clip_id = f'clip-{key}-{x}'
    return (f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10"/></clipPath>'
            f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice" '
            f'clip-path="url(#{clip_id})" xlink:href="data:image/jpeg;base64,{photo_data(key)}"/>')


def locate(point):
    x,y = point
    factor = SIZE/CROP_SIZE
    return PANEL_X + (x-CROP_X)*factor, PANEL_Y + (y-CROP_Y)*factor


def text(x,y,value,size,color,anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>'


def trace(path,color, *, dash=''):
    return f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="{dash}"/>'


def signal(p, color=YELLOW):
    x,y = p
    return f'<circle cx="{x}" cy="{y}" r="3.3" fill="{color}" stroke="#193145" stroke-width="1.1"/>'


def anchor(p,x,y,right=False,color=YELLOW):
    px,py = p
    edge = 392 if right else 208
    return trace(f'M{px} {py}h{edge-px}', color) + trace(f'M{edge} {py}L{x} {y}', ACCENT)


def note(x,y,title,detail=''):
    result = text(x,y,title,14,DARK)
    if detail:
        result += text(x,y+17,detail,11.5,MUTED)
    return result


def staged(items):
    count = len(items)
    width = 156 if count == 3 else 168
    centers = (112,300,488) if count == 3 else (195,405)
    out = ''
    for x,(key,title,detail) in zip(centers,items):
        out += f'<rect x="{x-width/2}" y="76" width="{width}" height="150" rx="10" fill="#0d2540"/>'
        out += photo(key,x-width/2,76,width,150)
        out += text(x,246,title,15,DARK,'middle')+text(x,264,detail,11.5,MUTED,'middle')
    return out


def face_figures():
    start = photo('frontal',PANEL_X,PANEL_Y,SIZE)
    face_mid, eye_y = locate((322,215))
    left_eye,right_eye = map(locate,POINTS['pupilas'])
    q = start
    q += trace(f'M{face_mid} 83V251 M216 {eye_y}H384',CYAN,dash='5 4')
    q += ''.join(signal(p,CYAN) for p in (left_eye,right_eye))
    q += note(28,112,'Superior esquerdo')+note(426,112,'Superior direito')
    q += note(28,209,'Inferior esquerdo')+note(426,209,'Inferior direito')
    q += text(300,277,'Referência: esquerda e direita de quem observa',11,MUTED,'middle')

    l = start
    for key,(title,x,y,right) in {
        'cantos_esq':('Cantos dos olhos',28,142,False),
        'base_nasal':('Base nasal',426,184,True),
        'comissuras':('Comissuras labiais',426,215,True),
        'mento':('Mento (queixo)',28,250,False),
    }.items():
        points = tuple(map(locate,POINTS[key]))
        endpoint = points[-1] if right else points[0]
        l += anchor(endpoint,416 if right else 181,y-4,right)
        l += note(x,y,title)
    l += ''.join(signal(locate(p)) for key,points in POINTS.items() if key != 'pupilas' for p in points)

    p = start
    lengths = []
    for key,color in [('pupilas',CYAN),('comissuras',YELLOW)]:
        a,b = map(locate,POINTS[key])
        lengths.append(round(dist(a,b),1))
        p += trace(f'M{a[0]} {a[1]}L{b[0]} {b[1]}',color)
        p += signal(a,color)+signal(b,color)
    units = [f'{length:g}'.replace('.',',')+' unidades no desenho' for length in lengths]
    p += note(28,139,'A · Entre pupilas',units[0])
    p += note(426,210,'B · Largura oral',units[1])
    p += text(300,277,'Medidas da figura ilustrativa · sem escala física',11,MUTED,'middle')

    return {
        'quadrantes': ('Quadrantes faciais didáticos','Retrato da Gabi com linha pupilar e eixo mediano dividindo o rosto em quatro áreas na vista do observador.',q),
        'landmarks': ('Pontos de referência facial','No retrato da Gabi, pontos marcam os cantos dos olhos, a base nasal, as comissuras labiais e o queixo.',l),
        'proporcoes': ('Distâncias na projeção frontal','No retrato da Gabi, duas linhas mostram a distância entre pupilas e a largura entre as comissuras da boca.',p),
        'pose': ('Orientação da cabeça','Três vistas ilustrativas da Gabi mostram rotação lateral, inclinação para cima e inclinação no plano da imagem.',
            staged([('yaw','Yaw','Giro lateral'),('pitch','Pitch','Inclinação para cima'),('roll','Roll','Rotação no plano da imagem')])),
        'comparacao': ('Vista frontal e vista oblíqua','Retrato frontal da Gabi e uma variação oblíqua ilustram efeitos da pose na aparência.',
            staged([('frontal','A · Vista frontal','Ambos os olhos de frente'),('yaw','B · Vista oblíqua','Perspectiva lateral')])),
        'qualidade': ('Iluminação e enquadramento','O avatar da Gabi aparece com iluminação uniforme, sombra lateral e enquadramento incompleto.',
            staged([('frontal','Luz uniforme','Detalhes mais visíveis'),('sombra','Sombra lateral','Menor contraste local'),('recorte','Recorte parcial','Parte do rosto fora do quadro')])),
    }
