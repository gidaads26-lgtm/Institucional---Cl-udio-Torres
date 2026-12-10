#!/usr/bin/env python3
"""Gera og-image.jpg (1200x630), apple-touch-icon.png (180px) e favicon-32.png em site/.

As fontes do site (Fraunces e Public Sans) não estão disponíveis offline, então
usamos Bitter e Inter, que são parecidas. Rode:  python3 gerar_imagens.py
Depois de trocar a imagem, aumente OG_V no build.py e rode o build de novo.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(AQUI, "..", "site")
FOTO = os.path.join(AQUI, "fotos", "hero.jpg")

NOME = ["Cláudio", "Torres"]
PROFISSAO = "Hipnoterapeuta Clínico"
FRASE = ["Especialista", "em ansiedade"]
CIDADE = "Campo Grande/MS e online"
SELO_TXT = "Agende pelo WhatsApp"

ALGODAO, MARINHO, COBRE, CEU, TINTA, BRANCO = "#F6F4EF", "#0D1D41", "#A4643F", "#90A8CC", "#1A2238", "#FFFFFF"
GF = "/usr/share/fonts/truetype/google-fonts/ofl/bitter/"
INTER = "/usr/share/fonts/opentype/inter/"


def fonte(caminho, tam, variacao=None):
    f = ImageFont.truetype(caminho, tam)
    if variacao:
        try:
            f.set_variation_by_name(variacao)
        except Exception:
            pass
    return f


def marca(d, cx, cy, r, cor, cor_ponto, larg, circulo=True):
    """Círculo com uma onda calma na linha do meio e um ponto no topo (mesma marca do site)."""
    import math
    if circulo:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=cor, width=larg)
    pts = []
    x0, x1 = cx - r * 0.66, cx + r * 0.66
    for k in range(121):
        t = k / 120
        x = x0 + (x1 - x0) * t
        y = cy - math.sin(t * 2.15 * math.pi) * r * 0.27
        pts.append((x, y))
    d.line(pts, fill=cor, width=int(larg * 1.25), joint="curve")
    if cor_ponto is None:
        return
    pr = max(2, r * 0.13)
    d.ellipse([cx - pr, cy - r - pr, cx + pr, cy - r + pr], fill=cor_ponto)


def texto_em_circulo(im, cx, cy, r, texto, fnt, cor):
    """Escreve o texto em volta de um círculo, letra por letra (como o selo do site)."""
    import math
    d = ImageDraw.Draw(im)
    larguras = [d.textlength(c, font=fnt) for c in texto]
    total = sum(larguras)
    esp = (2 * math.pi * r - total) / len(texto)
    ang = -math.pi / 2
    for c, w in zip(texto, larguras):
        meio = ang + (w / 2) / r
        tile = Image.new("RGBA", (int(fnt.size * 2), int(fnt.size * 2)), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((tile.width / 2, tile.height / 2), c, font=fnt, fill=cor, anchor="mm")
        tile = tile.rotate(-math.degrees(meio) - 90, resample=Image.BICUBIC)
        x = cx + r * math.cos(meio) - tile.width / 2
        y = cy + r * math.sin(meio) - tile.height / 2
        im.alpha_composite(tile, (int(x), int(y)))
        ang += (w + esp) / r


def og():
    W, H = 1200, 630
    im = Image.new("RGBA", (W, H), ALGODAO)
    d = ImageDraw.Draw(im)
    # foto com a lateral esquerda em arco, como na Hero (rosto perto do centro: a miniatura quadrada corta o meio)
    FX, FW = 500, 700
    foto = Image.open(FOTO).convert("RGB")
    esc = 0.87
    foto = foto.resize((int(foto.width * esc), int(foto.height * esc)), Image.LANCZOS)
    ox = 150
    foto = foto.crop((ox, 0, ox + FW, H))
    S = 3
    mask = Image.new("L", (FW * S, H * S), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, FW * S, H * S], fill=255)
    md.rectangle([FW * S // 2, 0, FW * S, H * S], fill=255)
    mask = mask.resize((FW, H), Image.LANCZOS)
    im.paste(foto, (FX, 0), mask)
    d.arc([FX - 16, -16, FX + FW + 16, H + 16], 90, 270, fill=COBRE, width=2)

    # selo com a marca e o texto em volta
    cx, cy, R = FX + 46, 468, 78
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=MARINHO)
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], outline="#3B4F80", width=2)
    marca(d, cx, cy + 2, 46, BRANCO, None, 3, circulo=False)
    d.ellipse([cx - 4, cy - 52 - 4, cx + 4, cy - 52 + 4], fill="#D6A07C")
    texto_em_circulo(im, cx, cy, 65, "HIPNOTERAPEUTA CLÍNICO • ANSIEDADE • ", fonte(INTER + "Inter-SemiBold.otf", 12), "#C9D6EA")

    # coluna de texto
    x = 64
    marca(d, x + 20, 86, 20, MARINHO, COBRE, 2)
    d.line([x + 56, 86, x + 104, 86], fill=COBRE, width=2)
    d.text((x, 124), "Cláudio Torres", font=fonte(GF + "Bitter[wght].ttf", 54, "Regular"), fill=MARINHO)
    d.text((x, 196), "Hipnoterapeuta Clínico", font=fonte(INTER + "Inter-Medium.otf", 22), fill=TINTA)
    d.text((x, 226), "Especialista em ansiedade", font=fonte(INTER + "Inter-Medium.otf", 22), fill="#8B5232")
    d.line([x, 284, x + 380, 284], fill="#DCD8CE", width=1)
    tit = fonte(GF + "Bitter[wght].ttf", 33, "Light")
    tit_it = fonte(GF + "Bitter-Italic[wght].ttf", 33, "Light Italic")
    d.text((x, 306), "Sua cabeça não desliga", font=tit, fill=MARINHO)
    d.text((x, 350), "nem quando o dia", font=tit, fill=MARINHO)
    w = d.textlength("nem quando o dia ", font=tit)
    d.text((x + w, 350), "acaba?", font=tit_it, fill=COBRE)
    # botão
    btn = fonte(INTER + "Inter-SemiBold.otf", 21)
    t = "Agende pelo WhatsApp"
    tw = d.textlength(t, font=btn)
    bx, by, bh = x, 448, 60
    d.rounded_rectangle([bx, by, bx + tw + 96, by + bh], radius=bh // 2, fill=MARINHO)
    icx, icy = bx + 36, by + bh // 2
    d.ellipse([icx - 11, icy - 11, icx + 11, icy + 11], outline=BRANCO, width=2)
    d.polygon([(icx - 10, icy + 6), (icx - 13, icy + 14), (icx - 4, icy + 10)], fill=BRANCO)
    d.text((bx + 60, icy), t, font=btn, fill=BRANCO, anchor="lm")
    d.text((x, 532), "Campo Grande/MS e online", font=fonte(INTER + "Inter-Regular.otf", 19), fill="#4A5266")
    im.convert("RGB").save(os.path.join(SITE, "og-image.jpg"), quality=88, optimize=True)


def icone(tam, nome):
    S = tam * 4
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if tam >= 64:
        d.rectangle([0, 0, S, S], fill=MARINHO)  # o iOS arredonda os cantos sozinho
    else:
        d.ellipse([0, 0, S - 1, S - 1], fill=MARINHO)
    if tam >= 64:
        marca(d, S / 2, S / 2 + S * 0.02, S * 0.33, BRANCO, "#D6A07C", max(3, S // 60))
    else:
        marca(d, S / 2, S / 2, S * 0.42, BRANCO, None, max(4, S // 26), circulo=False)
    im.resize((tam, tam), Image.LANCZOS).save(os.path.join(SITE, nome))


if __name__ == "__main__":
    os.makedirs(SITE, exist_ok=True)
    og()
    icone(180, "apple-touch-icon.png")
    icone(32, "favicon-32.png")
    print("Imagens geradas em", os.path.normpath(SITE))
