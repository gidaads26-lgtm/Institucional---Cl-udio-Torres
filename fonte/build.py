#!/usr/bin/env python3
"""Gera site/index.html a partir de template.html.

Para atualizar o site: edite os dados abaixo e rode  python3 build.py
As fotos ficam em fonte/fotos/. Os vídeos ficam em site/videos/.
"""
import base64, html, json, os, urllib.parse

# ======================= DADOS DO PROFISSIONAL =======================
NOME = "Cláudio Torres"
PRIMEIRO_NOME = "Cláudio"
PROFISSAO = "Hipnoterapeuta Clínico"
LINHA_CABECALHO = "Hipnoterapeuta Clínico"
CIDADE = "Campo Grande/MS"
CIDADE_CURTA = "Campo Grande"
UF = "MS"

# Endereço completo com CEP. Enquanto estiver vazio, o site diz que o
# endereço é enviado no agendamento e esconde o link do mapa.
RUA = "Rua da Paz, 17, Jardim dos Estados"
ENDERECO = f"{RUA}, Campo Grande/MS, 79002-190"
CEP = "79002-190"
# Horário (do perfil no Google Meu Negócio) e valor da avaliação
HORARIO = "Segunda a sexta, das 13h às 17h"
INICIOS = "com início às 13h ou às 14h30"
PRECO_AVALIACAO = "R$ 200"

WHATSAPP = "556792115204"   # só números, com DDI e DDD
TELEFONE_EXIBICAO = "+55 67 99211-5204"
INSTAGRAM = "https://www.instagram.com/claudiotorresterapeuta/"
# Link do perfil no Google Meu Negócio. Vazio = abre uma busca no Google Maps.
GOOGLE_NEGOCIO = "https://www.google.com/maps/place/Claudio+Torres+-+Terapeuta/@-20.4589606,-54.6022395,20z/data=!4m17!1m10!3m9!1s0x9486e7a7d7984b7f:0x8061a0202a027300!2sClaudio+Torres+-+Terapeuta!8m2!3d-20.4593148!4d-54.6048141!10e5!14m1!1BCgIgARICEAE!16s%2Fg%2F11zy31m0jf!3m5!1s0x9486e7a7d7984b7f:0x8061a0202a027300!8m2!3d-20.4593148!4d-54.6048141!16s%2Fg%2F11zy31m0jf?entry=ttu&g_ep=EgoyMDI2MTIwNy4wIKXMDSoASAFQAw%3D%3D"

# Endereço final do site (sem barra no fim). Troque pelo endereço da Vercel
# ou pelo domínio próprio depois do primeiro deploy.
DOMINIO = "https://institucionalclaudiotorres.vercel.app"
OG_V = "6"   # aumente a cada troca da imagem de compartilhamento

# Fotos (em fonte/fotos/)
FOTO_HERO = "hero.jpg"
FOTO_SOBRE = "sobre.jpg"
# Fotos do consultório (em fonte/fotos/): arquivo e descrição. Lista vazia = bloco com o selo.
FOTOS_CONSULTORIO = [
    ("consultorio-1.jpg", "Sala de atendimento com poltronas reclináveis de couro, mesa de madeira e duas cadeiras"),
    ("consultorio-2.jpg", "Sala de atendimento com parede cinza, mesa de madeira, cadeiras e janela com persiana"),
]

# Depoimentos em vídeo (arquivos em site/videos/, capas em fonte/fotos/).
# "nome" e "tema" são opcionais. Para tirar a seção, deixe a lista vazia.
DEPOIMENTOS = [
    {"nome": "Fabiane", "tema": "", "video": "videos/depoimento-2.mp4", "capa": "capa-fabiane.jpg", "duracao": "1 min"},
    {"nome": "Franciele", "tema": "", "video": "videos/depoimento-1.mp4", "capa": "capa-franciele.jpg", "duracao": "3 min 34 s"},
    {"nome": "Bruna", "tema": "", "video": "videos/depoimento-3.mp4", "capa": "capa-bruna.jpg", "duracao": "1 min 47 s"},
]
# =====================================================================

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, "fotos")
SAIDA = os.path.join(AQUI, "..", "site", "index.html")

TITULO_SEO = f"{NOME} | {PROFISSAO} em {CIDADE}"
DESCRICAO = (f"{PROFISSAO} em {CIDADE}, com foco em ansiedade e atendimento online para outras cidades. "
             "Hipnose clínica e liberação emocional para ansiedade, depressão e mudança comportamental.")


def data_uri(nome):
    with open(os.path.join(FOTOS, nome), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


def svg(d, fill=False, extra=""):
    if fill:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"{extra}><path d="{d}"/></svg>'
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}><path d="{d}"/></svg>')


ICO = {
    "WA": svg("M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z", True, ' class="ico-wa"'),
    "IG": ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
           '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/>'
           '<circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>'),
    "GOOGLE": svg("M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3ZM12 22c2.7 0 5-.9 6.6-2.5l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22Zm-5.6-8.1a6 6 0 0 1 0-3.8V7.5H3.1a10 10 0 0 0 0 9ZM12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.5l3.3 2.6C7.2 7.8 9.4 6 12 6Z", True),
    "DIPLOMA": svg("M2 9l10-5 10 5-10 5L2 9Z M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5 M22 9v6"),
    "SOLTAR": svg("M3 8h11a3 3 0 1 0-3-3 M3 12h16a3 3 0 1 1-3 3 M3 16h7"),
    "REPOUSO": svg("M3 10c2.5 3 5.5 4.5 9 4.5S18.5 13 21 10 M6.5 13.5 5 16 M12 14.5V17 M17.5 13.5 19 16"),
    "PADRAO": svg("M4 12a8 8 0 0 1 13.7-5.7L20 8.5 M20 4v4.5h-4.5 M20 12a8 8 0 0 1-13.7 5.7L4 15.5 M4 20v-4.5h4.5"),
    "ONDA": svg("M2 12c2 0 2-4 4-4s2 8 4 8 2-8 4-8 2 8 4 8 2-4 4-4"),
    "RAIZ": svg("M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Z M20 20l-4-4"),
    "LUA": svg("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"),
    "CORACAO": svg("M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"),
    "PIN": svg("M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11Z M12 12.3a2.3 2.3 0 1 0 0-4.6 2.3 2.3 0 0 0 0 4.6Z"),
    "TELA": svg("M3 5h18v11H3z M8 20h8 M12 16v4"),
    "CHECK": svg("M5 12.5l4.5 4.5L19 7.5"),
    "SETA": svg("M7 17 17 7 M9 7h8v8"),
    "PLAY": svg("M8 5v14l11-7Z", True),
}


# Marca: um círculo com uma onda calma atravessando a linha do meio e um ponto cobre no topo.
ONDA = "M6.5 16C8.8 12 11.2 12 13.5 16S18.2 20 20.5 16 24.1 12.6 25.5 14.2"
LOGO = ('<svg class="logo" viewBox="0 0 32 32" aria-hidden="true">'
        '<circle cx="16" cy="16" r="14.3" fill="none" stroke="currentColor" stroke-width="1.2"/>'
        f'<path d="{ONDA}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'
        '<circle class="ponto" cx="16" cy="1.9" r="1.9"/></svg>')


def selo(id_, texto="HIPNOTERAPEUTA CLÍNICO • ANSIEDADE • ", com_ct=True):
    ct = (f'<path class="onda-marca" d="{ONDA}" transform="translate(60 60) scale(1.75) translate(-16 -16)" '
          'fill="none" stroke-width="1.1" stroke-linecap="round"/>'
          '<circle class="ponto" cx="60" cy="27" r="2.6"/>') if com_ct else ""
    return (f'<svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="{id_}" '
            'd="M60,60 m-45,0 a45,45 0 1,1 90,0 a45,45 0 1,1 -90,0"/></defs>'
            f'<g class="selo-anel"><text><textPath href="#{id_}" textLength="281" lengthAdjust="spacing">{texto}</textPath></text></g>'
            '<circle cx="60" cy="60" r="33" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-width="1"/>'
            f'{ct}</svg>')


def bloco_consultorio():
    if FOTOS_CONSULTORIO:
        fotos = "".join(f'<div class="foto-abre" data-paralaxe="{-0.05 if k % 2 == 0 else 0.05}"><img src="{data_uri(f)}" alt="{html.escape(a)}" '
                        'width="750" height="1000" loading="lazy"></div>' for k, (f, a) in enumerate(FOTOS_CONSULTORIO))
        return f'<div class="consultorio-fotos">{fotos}</div>'
    return (f'<div class="consultorio consultorio-vazio entra">{selo("s-consult")}'
            f'<p>Consultório em {CIDADE}</p></div>')


def bloco_endereco():
    if ENDERECO:
        mapa = GOOGLE_NEGOCIO or ("https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(ENDERECO))
        end = html.escape(ENDERECO)
        if CEP:
            end = end.replace(CEP, f'<span style="white-space:nowrap">{CEP}</span>')
        return (f'<p>{end}</p><p class="horario"><strong>Horário:</strong> {HORARIO}, {INICIOS}.</p>'
                f'<a class="link-mapa" href="{html.escape(mapa)}" target="_blank" rel="noopener">Ver no mapa{ICO["SETA"]}</a>')
    texto = f'<p>Em {CIDADE}. O endereço completo é enviado quando você agenda a sua consulta.</p>'
    if GOOGLE_NEGOCIO:
        texto += (f'<a class="link-mapa" href="{html.escape(GOOGLE_NEGOCIO)}" target="_blank" rel="noopener">'
                  f'Ver no mapa{ICO["SETA"]}</a>')
    return texto


def bloco_depoimentos():
    if not DEPOIMENTOS:
        return ""
    qtd = len(DEPOIMENTOS)
    itens = []
    for i, d in enumerate(DEPOIMENTOS, 1):
        nome, tema = d.get("nome"), d.get("tema")
        rotulo = "Depoimento de" if nome else "Depoimento em vídeo"
        titulo = html.escape(nome) if nome else "Assista ao relato"
        legenda = html.escape(f'Vídeo de {d["duracao"]}')
        baixo = f'<figcaption>{html.escape(tema)}</figcaption>' if tema else ""
        itens.append(
            f'<figure class="dep-item entra" style="--i:{i}">'
            f'<button class="dep" type="button" data-video="{d["video"]}" aria-label="Assistir ao depoimento{' de ' + titulo if nome else ' ' + str(i)}, vídeo de {html.escape(d['duracao'])}">'
            f'<span class="dep-thumb"><span class="dep-foto"><img src="{data_uri(d["capa"])}" alt="" width="600" height="800" loading="lazy"></span>'
            f'<span class="dep-play">{ICO["PLAY"]}</span></span>'
            f'<span class="dep-texto"><small class="dep-rot">{rotulo}</small><strong>{titulo}</strong><i class="dep-barra"></i></span>'
            '<span class="dep-vertical" aria-hidden="true">Hipnose Clínica</span></button>'
            f'{baixo}</figure>')
    return (f'<section class="secao depoimentos" aria-labelledby="t-dep"><div class="caixa" data-revela>'
            '<div class="cabeca"><p class="rotulo"><span>Depoimentos</span><i class="fio" aria-hidden="true"></i></p>'
            '<h2 id="t-dep">Relatos de quem já <em>passou por aqui</em></h2></div>'
            f'<div class="grade-dep" style="--qtd:{qtd}">{"".join(itens)}</div></div></section>'
            '<dialog class="janela-video" aria-label="Depoimento em vídeo"><div class="janela-caixa">'
            '<video controls playsinline preload="none"></video>'
            '<button class="janela-fechar" type="button" aria-label="Fechar vídeo"><i></i><i></i></button></div></dialog>')


def jsonld():
    endereco = {"@type": "PostalAddress", "addressLocality": CIDADE_CURTA, "addressRegion": UF, "addressCountry": "BR"}
    if ENDERECO:
        endereco["streetAddress"] = RUA
    if CEP:
        endereco["postalCode"] = CEP
    dados = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": f"{NOME} | {PROFISSAO}", "description": DESCRICAO,
        "url": DOMINIO + "/", "image": f"{DOMINIO}/og-image.jpg?v={OG_V}",
        "telephone": TELEFONE_EXIBICAO, "address": endereco,
        "areaServed": [CIDADE, "Online"], "sameAs": [INSTAGRAM],
        "founder": {"@type": "Person", "name": NOME, "jobTitle": PROFISSAO,
                    "knowsAbout": ["Hipnose clínica", "Hipnoterapia", "Programação neurolinguística", "Coaching", "Constelações sistêmicas"]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                       "opens": "13:00", "closes": "17:00"}],
        "priceRange": PRECO_AVALIACAO,
    }
    return json.dumps(dados, ensure_ascii=False)


def main():
    google = GOOGLE_NEGOCIO or ("https://www.google.com/maps/search/?api=1&query="
                                + urllib.parse.quote(f"{NOME} {PROFISSAO} {ENDERECO or CIDADE}"))
    rodape = html.escape(ENDERECO) if ENDERECO else CIDADE + "."
    trocas = {
        "TITULO_SEO": html.escape(TITULO_SEO), "DESCRICAO": html.escape(DESCRICAO),
        "NOME": NOME, "PRIMEIRO_NOME": PRIMEIRO_NOME, "PROFISSAO": PROFISSAO,
        "LINHA_CABECALHO": LINHA_CABECALHO, "CIDADE": CIDADE, "CIDADE_CURTA": CIDADE_CURTA,
        "DOMINIO": DOMINIO, "OG_V": OG_V, "WHATSAPP": WHATSAPP, "INSTAGRAM": INSTAGRAM,
        "GOOGLE_NEGOCIO": html.escape(google), "ENDERECO_RODAPE": rodape,
        "HORARIO": HORARIO, "INICIOS": INICIOS, "PRECO": PRECO_AVALIACAO,
        "GOOGLE_LABEL": "Perfil no Google" if GOOGLE_NEGOCIO else "Encontrar no Google Maps",
        "FOTO_HERO": data_uri(FOTO_HERO), "FOTO_SOBRE": data_uri(FOTO_SOBRE),
        "BLOCO_CONSULTORIO": bloco_consultorio(), "BLOCO_ENDERECO": bloco_endereco(),
        "BLOCO_DEPOIMENTOS": bloco_depoimentos(), "JSONLD": jsonld(),
        "SELO_FUNDO": selo("s-fundo", com_ct=False), "LOGO": LOGO,
    }
    for k, v in ICO.items():
        trocas["ICO_" + k] = v
    with open(os.path.join(AQUI, "template.html"), encoding="utf-8") as f:
        s = f.read()
    n = 0
    while "{{SELO}}" in s:
        n += 1
        s = s.replace("{{SELO}}", selo(f"s-{n}"), 1)
    for k, v in trocas.items():
        s = s.replace("{{" + k + "}}", v)
    if "{{" in s:
        i = s.index("{{")
        raise SystemExit("Marcador sem valor: " + s[i:i + 40])
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(s)
    print("Gerado:", os.path.normpath(SAIDA), f"({len(s) // 1024} KB)")


if __name__ == "__main__":
    main()
