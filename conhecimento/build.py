"""Gera os HTML estáticos, a taxonomia e os diagramas da Central."""
import argparse
from datetime import date
from html import escape
from pathlib import Path
import json
import math
import re
import unicodedata
from urllib.parse import urlparse

from capas import covers
from diagramas import diagrams

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'conhecimento'
BASE = 'https://fppericiasjudiciais.com.br'
IMG = '/assets/images/conhecimento/'
CSS = '/assets/css/conhecimento.css'
AUTHOR = 'Fernando Alves Pires Neto'
AUTHOR_ID = BASE + '/sobre.html#fernando-alves-pires-neto'
REVIEW = '2026-11-29'
HUB = '/artigos.html'
LAB = '/artigos/laboratorio.html'
OLD = {
    'assinatura-contestada-grafotecnia': '2026-07-14',
    'assinatura-digital-eletronica': '2026-07-14',
    'assistente-tecnico-judicial': '2026-07-14',
    'cadeia-de-custodia-digital': '2026-07-14',
    'ccb-digital-contestada': '2026-10-01',
    'computacao-forense-prova-judicial': '2026-07-14',
    'falhas-software-prova-pericial': '2026-10-01',
    'metadados-documentos-digitais': '2026-07-14',
    'prints-como-prova-judicial': '2026-07-14',
}
SERVICE = {
    'metadados-documentos-digitais': ('/computacao-forense/', 'Computação Forense e Perícia Digital'),
    'assistente-tecnico-judicial': ('/assistencia-tecnica-pericial/', 'Assistência Técnica Pericial'),
    'computacao-forense-prova-judicial': ('/computacao-forense/', 'Computação Forense e Perícia Digital'),
    'logs-trilhas-auditoria': ('/pericia-em-tecnologia-da-informacao/', 'Perícia em Tecnologia da Informação'),
    'assinatura-digital-eletronica': ('/assinaturas-digitais/', 'Perícia em Assinaturas Digitais'),
    'ccb-digital-contestada': ('/contratos-bancarios-ccb/', 'Perícia em Contratos Bancários'),
    'assinatura-contestada-grafotecnia': ('/grafoscopia/', 'Grafoscopia e exame de autoria gráfica'),
    'falhas-software-prova-pericial': ('/pericia-em-software-sistemas/', 'Perícia em Software e Sistemas'),
}
FEATURED = ('biometria-facial','hash-criptografico','metadados-documentos-digitais')
FIGURES = diagrams()
COVERS = covers()


def slug(value):
    raw = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',raw).strip('-')


def path(key):
    return f'/artigos/{key}.html'


def iso_label(value):
    return date.fromisoformat(value).strftime('%d/%m/%Y')


def inline(value):
    def link(match):
        name, href = match.groups()
        if not href.startswith('/') or href.startswith('//'):
            raise ValueError(f'Link editorial interno inválido: {href}')
        return f'<a href="{escape(href)}">{escape(name)}</a>'
    chunks = re.split(r'(\[[^\]]+\]\(/[^)]+\))',value)
    return ''.join(re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,chunk) if i%2 else escape(chunk) for i,chunk in enumerate(chunks))


def picture(key, caption=None):
    img = f'<img src="{IMG}{key}.svg" width="600" height="285" alt="{escape(FIGURES[key][0])}" decoding="async" loading="lazy">'
    return f'<figure>{img}<figcaption>{escape(caption)}</figcaption></figure>' if caption else img


def read_articles():
    articles = {}
    for doc in sorted((SRC/'editorial').glob('*.md')):
        for part in re.split(r'^# ',doc.read_text(encoding='utf-8'),flags=re.M)[1:]:
            header, summary, *entries = part.strip().splitlines()
            key, title, category, level, cover, keywords = header.split(' | ')
            refs, related, headings, body = [],[],[],[]
            code = None
            for row in entries:
                if row == '```':
                    if code is None:
                        code = []
                    else:
                        body.append(f'<pre tabindex="0"><code>{escape(chr(10).join(code))}</code></pre>')
                        code = None
                elif code is not None:
                    code.append(row)
                elif row.startswith(('## ','### ')):
                    hashes, value = row.split(' ',1)
                    hid = slug(value)
                    if len(hashes) == 2:
                        headings.append((hid,value))
                    body.append(f'<h{len(hashes)} id="{hid}">{escape(value)}</h{len(hashes)}>')
                elif row.startswith('@'):
                    figure, caption = row[1:].split(' | ',1)
                    body.append(picture(figure,caption))
                elif row.startswith('!'):
                    name, href = row[1:].split(' | ',1)
                    if urlparse(href).scheme != 'https':
                        raise ValueError(href)
                    refs.append((name,href))
                elif row.startswith('>'):
                    related = row[1:].split(', ')
                elif row:
                    body.append(f'<p>{inline(row)}</p>')
            if code is not None or not refs or not related or key in articles:
                raise ValueError(key)
            minutes = max(2,math.ceil(len(re.findall(r'\b[\w-]+\b',summary+' '+ ' '.join(entries)))/160))
            articles[key] = dict(key=key,title=title,category=category,level=level,cover=cover,
                                 keywords=keywords.split(', '),summary=summary,headings=headings,refs=refs,
                                 body='\n'.join(body),related=related,minutes=minutes)
    for entry in articles.values():
        for key in entry['related']:
            if key not in articles:
                raise ValueError(key)
    return articles


def frame(title, description, url, content, image='quadrantes', article=False, data=(), scripts=(), current='location', cover_png=False, preview=False):
    nav = (SRC/'cabecalho.tpl').read_text(encoding='utf-8')
    tail = (SRC/'rodape.tpl').read_text(encoding='utf-8')
    def absolutize(src):
        return re.sub(r'(href|src)="(?![a-z]+:|/|#)([^"]+)"',r'\1="/\2"',src)
    nav = absolutize(nav).replace(' @CURRENT@',f' aria-current="{current}"')
    tail = '\n'.join(line.rstrip() for line in absolutize(tail).splitlines())
    title = escape(title)
    description = escape(description)
    cover = IMG+image+'.png' if cover_png else '/assets/images/hero-artigos-web.jpg'
    tags = '\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False).replace('<','\\u003c')+'</script>' for d in data)
    scripts = '\n'.join(f'<script src="{escape(src)}" defer></script>' for src in scripts)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | FP Perícias Judiciais</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#102a43">
{'<meta name="robots" content="noindex, nofollow">' if preview else ''}
<link rel="canonical" href="{BASE}{url}">
<link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/style.css">
<link rel="stylesheet" href="{CSS}">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{BASE}{url}">
<meta property="og:image" content="{BASE}{cover}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}{cover}">
{tags}
{scripts}
</head>
<body class="kc">
<a class="kc-skip" href="#conteudo">Ir ao conteúdo</a>
{nav}
<main id="conteudo">
{content}
</main>
{tail}
</body>
</html>
'''


def bread(title, url, structured=False):
    labels = [('Home','/'),('Central de Conhecimento',HUB)]
    if url != HUB:
        labels.append((title,url))
    if structured:
        return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':i,'name':name,'item':BASE+item} for i,(name,item) in enumerate(labels,1)]}
    links = ''.join(f'<a href="{href}">{escape(name)}</a><span aria-hidden="true">/</span>' for name,href in labels[:-1])
    return f'<nav class="kc-breadcrumb" aria-label="Trilha de navegação">{links}<span aria-current="page">{escape(labels[-1][0])}</span></nav>'


def date_info(item, release):
    published = OLD.get(item['key'],release)
    if not published:
        return f'Revisão editorial em <time datetime="{REVIEW}">{iso_label(REVIEW)}</time> · Em prévia'
    return f'Publicado em <time datetime="{published}">{iso_label(published)}</time> · Revisão técnica em <time datetime="{REVIEW}">{iso_label(REVIEW)}</time>'


def article(entry, articles, release, cover_png):
    key,title,summary = (entry[k] for k in ('key','title','summary'))
    url = path(key)
    pub = OLD.get(key,release)
    image = IMG+entry['cover']+('.png' if cover_png else '.svg')
    schema = {'@context':'https://schema.org','@type':'TechArticle','headline':title,'description':summary,
              'author':{'@type':'Person','@id':AUTHOR_ID,'name':AUTHOR,'url':BASE+'/sobre.html'},
              'citation':[href for _,href in entry['refs']],
              'publisher':{'@type':'Organization','name':'FP Perícias Judiciais','logo':{'@type':'ImageObject','url':BASE+'/assets/images/logo-fp.svg'}},
              'dateModified':release or REVIEW,'mainEntityOfPage':BASE+url,'image':BASE+image,
              'inLanguage':'pt-BR','proficiencyLevel':entry['level'],'timeRequired':f'PT{entry["minutes"]}M'}
    if pub:
        schema['datePublished'] = pub
    refs = ''.join(f'<li><a href="{escape(href)}">{escape(name)}</a></li>' for name,href in entry['refs'])
    links = ''.join(f'<li><a href="{path(other)}">{escape(articles[other]["title"])}</a></li>' for other in entry['related'])
    toc = ''.join(f'<li><a href="#{hid}">{escape(value)}</a></li>' for hid,value in entry['headings']+[('referencias','Referências'),('relacionados','Artigos relacionados')])
    service = ''
    if key in SERVICE:
        href,name = SERVICE[key]
        service = f'<p class="kc-service">Conheça a atuação da FP em <a href="{href}">{escape(name)}</a>.</p>'
    lead = f'''
<section class="kc-article-top">
<div class="container">{bread(title,url)}
<a class="kc-kicker" href="{HUB}?tema={slug(entry['category'])}">{escape(entry['category'])}</a>
<h1>{escape(title)}</h1><p>{escape(summary)}</p>
<div class="kc-byline"><a href="/sobre.html">{AUTHOR}</a><span>{entry['level']} · {entry['minutes']} min</span><span>{date_info(entry,release)}</span></div>
</div></section>'''
    content = f'''{lead}
<div class="container kc-reading">
<aside class="kc-toc"><nav aria-label="Neste artigo"><strong>Neste artigo</strong><ol>{toc}</ol></nav></aside>
<article class="kc-prose">
{entry['body']}
<h2 id="referencias">Referências bibliográficas e normativas</h2><ul>{refs}</ul>
<h2 id="relacionados">Artigos relacionados</h2><ul>{links}</ul>{service}
</article></div>'''
    return frame(title,summary,url,content,entry['cover'],article=True,data=(schema,bread(title,url,True)),cover_png=cover_png,preview=release is None)


def card(entry, release, featured=False):
    e = entry
    keywords = ' '.join(' '.join(e['keywords']+[re.sub('<[^>]+>',' ',e['body'])]).split())
    search = '' if featured else f' data-topic="{slug(e["category"])}" data-keywords="{escape(keywords)}"'
    loading = '' if featured else ' loading="lazy"'
    return f'''<article class="kc-card"{search}>
<div class="kc-cover"><img src="{IMG}capa-{e['cover']}.svg" width="600" height="285" alt="" decoding="async"{loading}></div>
<div class="kc-card-copy"><p class="kc-kicker">{escape(e['category'])}</p>
<h3><a href="{path(e['key'])}">{escape(e['title'])}</a></h3><p>{escape(e['summary'])}</p>
<div class="kc-card-meta"><strong>{e['level']} · {e['minutes']} min</strong><small>{date_info(e,release)}</small></div></div></article>'''


def hub(articles, release, cover_png):
    categories = dict.fromkeys(e['category'] for e in articles.values())
    filters = ''.join(f'<button type="button" data-filter="{slug(c)}" aria-pressed="false">{escape(c)}</button>' for c in categories)
    highlights = ''.join(card(articles[key],release,True) for key in FEATURED)
    cards = ''.join(card(item,release) for item in articles.values())
    content = f'''
<section class="page-hero page-hero-artigos kc-hub-hero" aria-labelledby="kc-title">
<div class="container page-hero-inner">
<span class="eyebrow">Ciência, Tecnologia e Perícia Judicial</span>
<h1 id="kc-title">Central de Conhecimento</h1>
<p>Guias e experimentos para entender como evidências digitais e documentais são examinadas em perícias judiciais.</p>
<div class="kc-actions">
<a class="btn btn-primary" href="#acervo">Explorar artigos</a>
<a class="btn btn-secondary" href="{LAB}">Laboratório de Conhecimento</a>
</div>
</div></section>
<section class="container kc-section" id="destaques"><div class="kc-section-title"><h2>Em destaque</h2></div><div class="kc-grid">{highlights}</div></section>
<section class="kc-collection" id="acervo"><div class="container kc-section"><div class="kc-section-title"><h2>Explore o acervo</h2>
<p>Pesquise no conteúdo ou selecione uma categoria.</p></div>
<div class="kc-controls" hidden><label for="kc-search">Pesquisar no acervo</label>
<input type="search" id="kc-search" placeholder="Ex.: SHA-256, selfie, carimbo do tempo" autocomplete="off">
<div class="kc-filters" aria-label="Categorias"><button type="button" data-filter="" aria-pressed="true">Todas</button>{filters}</div>
<p id="kc-count" role="status"></p></div>
<div class="kc-grid" id="kc-results">{cards}</div></div></section>
<section class="container kc-section"><div class="kc-lab-callout"><div><h2>Laboratório de Conhecimento</h2>
<p>Compare hashes, explore landmarks e acompanhe trilhas de auditoria em exemplos didáticos.</p></div>
<a class="kc-button" href="{LAB}">Acessar o laboratório</a></div></section>'''
    return frame('Central de Conhecimento','Artigos e laboratórios sobre Perícia Digital, Computação Forense, Biometria Facial, Metadados, Assinaturas Digitais e Documentoscopia.',HUB,content,
                 data=(bread('Central de Conhecimento',HUB,True),),scripts=('/assets/js/conhecimento.js',),current='page',cover_png=cover_png,preview=release is None)


def sitemap(articles, release):
    file = ROOT/'sitemap.xml'
    current = file.read_text(encoding='utf-8')
    if release is None:
        return
    for url in [HUB,LAB,*(path(key) for key in articles)]:
        pattern = rf'(<url><loc>{re.escape(BASE+url)}</loc><lastmod>)[^<]+'
        if re.search(pattern,current):
            current = re.sub(pattern,lambda match: match[1]+release,current)
        else:
            current = current.replace('</urlset>',f'  <url><loc>{BASE}{url}</loc><lastmod>{release}</lastmod></url>\n</urlset>')
    file.write_text(current,encoding='utf-8',newline='\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publication-date',type=date.fromisoformat,help='Data efetiva da publicação ou atualização')
    args = parser.parse_args()
    release = args.publication_date.isoformat() if args.publication_date else None
    if release and release < REVIEW:
        parser.error('A data de publicação deve ser igual ou posterior à data editorial.')
    articles = read_articles()
    dest = ROOT/IMG.strip('/')
    dest.mkdir(parents=True,exist_ok=True)
    for key,(_,image) in FIGURES.items():
        (dest/f'{key}.svg').write_text(image,encoding='utf-8',newline='\n')
    for key in {entry['cover'] for entry in articles.values()}:
        (dest/f'capa-{key}.svg').write_text(COVERS[key],encoding='utf-8',newline='\n')
    cover_png = all((dest/f'{entry["cover"]}.png').is_file() for entry in articles.values())
    for entry in articles.values():
        (ROOT/path(entry['key']).strip('/')).write_text(article(entry,articles,release,cover_png),encoding='utf-8',newline='\n')
    (ROOT/'artigos.html').write_text(hub(articles,release,cover_png),encoding='utf-8',newline='\n')
    lab = (SRC/'laboratorio.tpl').read_text(encoding='utf-8')
    lab = lab.replace('@BREAD@',bread('Laboratório de Conhecimento',LAB))
    (ROOT/LAB.strip('/')).write_text(frame('Laboratório de Conhecimento',
        'Experimentos educativos sobre hash, metadados, biometria, logs, assinatura digital e custódia.',
        LAB,lab,image='hash',data=(bread('Laboratório de Conhecimento',LAB,True),),
        scripts=('/assets/js/laboratorio.js',),cover_png=cover_png,preview=release is None),encoding='utf-8',newline='\n')
    index = [{'title':e['title'],'url':path(e['key']),'keywords':e['keywords']} for e in articles.values()]
    (ROOT/'gabi/artigos.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    sitemap(articles,release)

if __name__ == '__main__':
    main()
