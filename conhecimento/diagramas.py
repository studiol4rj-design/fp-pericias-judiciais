"""Diagramas originais da Central, gerados sem dados de pessoas reais."""
from hashlib import sha256
from html import escape
from rostos import face_figures

W, H = 600, 285
INK, MUTED, GOLD, CYAN = '#f4f8ff', '#b7cce0', '#f4c87b', '#80e1df'


def label(x, y, value, size=19, color=INK, anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{escape(str(value))}</text>'


def line(x1, y1, x2, y2, color=GOLD, dash=''):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}" fill="none"/>'


def point(x, y, r=4, color=GOLD):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def rect(x, y, w, h, fill='#173650', stroke='#53758d', radius=9):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


FLOW_ICONS = {
    'documento': 'M7 4h10l5 5v15H7z M17 4v5h5 M10 14h8m-8 4h8',
    'exame': 'M18 18l6 6 M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0Z',
    'controle': 'M14 3l9 4v6c0 5-4 8-9 11-5-3-9-6-9-11V7z M10 13l3 3 6-6',
    'troca': 'M4 9h19l-5-5 M24 19H5l5 5',
    'assinatura': 'M5 23h20 M8 18l2-6L20 3l5 5-10 9z M17 6l5 5',
    'pessoa': 'M14 14a5 5 0 1 0 0-10 5 5 0 0 0 0 10Z M5 24v-2c0-4 4-6 9-6s9 2 9 6v2',
    'dispositivo': 'M8 3h12v22H8z M12 21h4 M11 6h6',
    'rede': 'M14 6v7M6 20v-7h16v7 M11 3h6v4h-6z M3 20h6v5H3z M19 20h6v5h-6z',
    'camera': 'M3 8h6l2-3h6l2 3h6v15H3z M18 15a4 4 0 1 1-8 0 4 4 0 0 1 8 0Z',
    'pontos': 'M5 5l17 17M5 22L22 5M3 3h4v4H3zM20 3h4v4h-4zM20 20h4v4h-4zM3 20h4v4H3z',
    'configuracao': 'M5 6h18M5 14h18M5 22h18M10 3v6m8 2v6m-6 2v6',
}
FLOW_STYLES = ('#1e5261','#1c586e','#28537c','#3f547a','#605384')
FLOW_INK = '#172e44'
FLOW_MUTED = '#38536a'


def flow_icon(kind, x, y, color):
    return f'<path transform="translate({x} {y}) scale(.76)" d="{FLOW_ICONS[kind]}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'


def flow(nodes):
    width = (552 - (len(nodes)-1)*16)/len(nodes)
    result = ''
    for i, (title, info, icon) in enumerate(nodes):
        x = 24+(width+16)*i
        center = x+width/2
        color = FLOW_STYLES[i]
        result += rect(x,87,width,116,'#fff','#cbd8e3',13)
        result += f'<circle cx="{center}" cy="113" r="17" fill="#eaf2f7"/>'
        result += flow_icon(icon,center-10.6,102.4,color)
        result += label(center,150,title,15 if len(nodes)==5 else 18,FLOW_INK)
        lines = info.split('|')
        result += ''.join(label(center,170+14*j,words,13 if len(nodes)==3 else 11.5,FLOW_MUTED) for j,words in enumerate(lines))
        if i < len(nodes)-1:
            result += f'<path d="M{x+width+3} 139h9m-4-4 4 4-4 4" fill="none" stroke="#996539" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    return result


def flow_wrap(title, description, nodes, takeaway):
    content = flow(nodes)
    content += rect(24,219,552,43,'#eaf2f7','#eaf2f7',8)
    content += label(300,245,takeaway,13,FLOW_MUTED)
    return light_wrap(title,description,content)


def light_wrap(title, description, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">{escape(title)}</title><desc id="d">{escape(description)}</desc>
  <rect width="{W}" height="{H}" fill="#f2f6fa"/>
  <path d="M24 20h36" stroke="#936126" stroke-width="3" stroke-linecap="round"/>
  <path d="M24 64h552" stroke="#d0dce7"/>
  <g font-family="system-ui, sans-serif">
    {label(24,49,title,22,FLOW_INK,'start')}{content}
  </g>
</svg>
'''



def wrap(title, description, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">{escape(title)}</title><desc id="d">{escape(description)}</desc>
  <defs><linearGradient id="bg"><stop stop-color="#102b43"/><stop offset="1" stop-color="#0a2237"/></linearGradient></defs>
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g font-family="system-ui, sans-serif">
    {label(24,34,title,19,INK,'start')}{line(24,48,576,48,'#42617b')}{content}
  </g>
</svg>
'''


def diagrams():
    entries = {}
    def add(key, title, description, content):
        entries[key] = (description, wrap(title, description, content))

    content = ''
    for i, (title, subtitle) in enumerate([('Conteúdo visível','Páginas e imagens renderizadas'),('Estrutura interna','Objetos, XMP e propriedades'),('Sistema de arquivos','Atributos externos ao conteúdo')]):
        y = 66+i*65
        content += rect(46+i*18,y,508-i*36,52)+label(74+i*18,y+32,title,18,CYAN,'start')+label(534-i*18,y+31,subtitle,14,MUTED,'end')
    add('arquivo','Camadas de um arquivo digital','Três camadas separam conteúdo renderizado, estrutura interna e atributos do sistema de arquivos.',content)

    a, b = (sha256(s).hexdigest() for s in (b'abc', b'abd'))
    difference = (int(a,16)^int(b,16)).bit_count()
    content = ''
    for row, (entry, digest) in enumerate([('abc',a),('abd',b)]):
        y = 70+row*79
        content += rect(28,y,91,64)+label(73,y+39,entry,24,CYAN)
        content += line(120,y+32,144,y+32)+rect(145,y,428,64)
        for i in range(2):
            content += f'<g font-family="monospace">{label(359,y+25+i*22,digest[i*32:i*32+32],18,INK)}</g>'
    content += label(300,250,f'SHA-256 • UTF-8 • {difference} de 256 bits diferentes',17,GOLD)
    add('hash','Um caractere muda o resumo','Os resumos reais SHA-256 de abc e abd divergem em '+str(difference)+' bits.',content)

    for key,(title,description,content) in face_figures().items():
        entries[key] = (description,light_wrap(title, description, content))

    def add_flow(key,title,nodes,takeaway):
        description = ' · '.join(value+': '+info.replace('|',' ') for value,info,_ in nodes)+'. '+takeaway
        entries[key] = (description,flow_wrap(title,description,nodes,takeaway))

    add_flow('biometria','Fluxo de comparação facial',[
        ('Captura','Imagem|de entrada','camera'),('Qualidade','Validação e|alinhamento','exame'),
        ('Vetor','Representação|matemática','pontos'),('Comparação','Score em|uma escala','configuracao'),
        ('Decisão','Regra e|limiar','controle')],
        'A política pode considerar qualidade da imagem e resultado de PAD.')
    add_flow('selfie','Captura, comparação e PAD',[
        ('Captura','Registra uma imagem','camera'),('Comparação','Gera um score','pontos'),
        ('PAD','Avalia a apresentação','controle')],
        'São controles distintos. O fluxo pode combiná-los de maneiras diferentes.')
    content = line(65,155,535,155,CYAN)+line(394,109,394,190,GOLD,'4 4')+point(412.8,155,8)+label(394,218,'Limiar 70',17,GOLD)+label(415,98,'Score 74',17,CYAN)+label(65,183,'0',16,MUTED)+label(535,183,'100',16,MUTED)+label(300,258,'Escala fictícia crescente · decisão: score ≥ limiar',15,MUTED)
    add('limiar','Score e limiar de decisão','Em escala fictícia de 0 a 100, o score 74 aparece acima do limiar 70.',content)

    for key, title, nodes, takeaway in [
        ('assinatura','Assinatura e verificação', [
            ('Documento','Bytes cobertos','documento'),('Assinatura','Chave privada','assinatura'),
            ('Verificação','Chave pública','exame'),('Confiança','Cadeia e tempo','controle')],
            'Cada etapa responde a uma pergunta diferente sobre o documento.'),
        ('logs','Rastro de uma requisição', [
            ('Dispositivo','Inicia a requisição','dispositivo'),('Gateway','Registra IP e porta','rede'),
            ('Aplicação','Sessão e transação','documento')],
            'Para correlacionar, alinhe horários e confirme os identificadores.'),
        ('forense','Ciclo do exame forense', [
            ('Identificar','Fonte e|escopo','exame'),('Adquirir','Cópia e|método','troca'),('Preservar','Integridade','controle'),
            ('Examinar','Cópia de|trabalho','configuracao'),('Relatar','Achados e|limites','documento')],
            'Documente o procedimento e os vínculos com a fonte em cada etapa.'),
        ('custodia','Histórico da evidência', [
            ('Receber','ID e responsável','documento'),('Preservar','Hash e acesso','controle'),
            ('Transferir','Origem e destino','troca'),('Guardar','Estado e local','configuracao')],
            'Cada movimentação liga o artefato a uma pessoa, ação e instante.'),
        ('contrato','Exemplo de contratação eletrônica', [
            ('Cadastro','Identificação','pessoa'),('Autenticar','Verificação|do fator','controle'),('Proposta','Versão|exibida','documento'),
            ('Aceite','Evento|registrado','assinatura'),('Emissão','Documento|final','troca')],
            'Vincule o aceite à sessão e à versão da proposta apresentada.'),
        ('assistencia','Atuação do assistente técnico', [
            ('Quesitos','Formula perguntas|que podem ser verificadas','documento'),
            ('Diligências','Acompanha os exames|quando cabível','exame'),
            ('Laudo','Confronta método,|evidências e respostas','controle')],
            'A assistência técnica pode contribuir em diferentes fases do processo.'),
        ('captura','Contexto de uma captura de tela', [
            ('Fonte','Aplicativo ou serviço','dispositivo'),('Captura','Pixels visíveis','camera'),
            ('Autos','Cópia recebida','documento')],
            'Cada camada preserva informações diferentes sobre o evento.'),
        ('software','Reprodução controlada', [
            ('Entrada','Dados utilizados','documento'),('Ambiente','Versão e estado','configuracao'),
            ('Observação','Comportamento','exame'),('Controle','Registros do teste','controle')],
            'Registre as condições que podem interferir na reprodução.'),
    ]:
        add_flow(key,title,nodes,takeaway)

    content = line(64,193,535,193,'#6888a4','6 5')
    content += '<path d="M85 190c44-36 65-103 83-73s-46 72-18 75c20 3 51-64 72-40 12 12-5 31 11 37 18 7 41-49 62-41 17 6-5 44 17 41 42-7 86-35 154-57" fill="none" stroke="#80e1df" stroke-width="5" stroke-linecap="round"/>'
    for x,y,tx,ty,name in [(86,190,91,231,'Ataque'),(229,185,250,235,'Ligação'),(463,134,484,100,'Remate')]:
        content += point(x,y)+line(x,y,tx,ty+5)+label(tx,ty,name,16,GOLD)
    content += label(474,220,'Linha de base',15,MUTED)
    add('escrita','Características de um grafismo fictício','Traçado criado para fins educacionais mostra ataque, ligação, linha de base e remate.',content)
    return entries
