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


def og():
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), ALGODAO)
    d = ImageDraw.Draw(im)
    d.rectangle([600, 0, W, H], fill=MARINHO)
    # foto em círculo, no centro (a miniatura quadrada do WhatsApp corta o meio)
    D = 470
    foto = Image.open(FOTO).convert("RGB")
    foto = ImageOps.fit(foto, (D, D), centering=(0.52, 0.28))
    mask = Image.new("L", (D * 4, D * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, D * 4, D * 4], fill=255)
    mask = mask.resize((D, D), Image.LANCZOS)
    cx, cy = W // 2, H // 2 + 6
    d.ellipse([cx - D // 2 - 14, cy - D // 2 - 14, cx + D // 2 + 14, cy + D // 2 + 14], outline=COBRE, width=2)
    im.paste(foto, (cx - D // 2, cy - D // 2), mask)
    # coluna esquerda: nome
    serif = fonte(GF + "Bitter[wght].ttf", 36, "Regular")
    serif_it = fonte(GF + "Bitter-Italic[wght].ttf", 36, "Light Italic")
    sans = fonte(INTER + "Inter-Medium.otf", 19)
    sans_b = fonte(INTER + "Inter-SemiBold.otf", 19)
    x = 44
    marca(d, x + 18, 214, 17, MARINHO, COBRE, 2)
    d.line([x + 50, 214, x + 96, 214], fill=COBRE, width=2)
    d.text((x, 250), NOME[0], font=serif, fill=MARINHO)
    d.text((x, 298), NOME[1], font=serif_it, fill=COBRE)
    d.text((x, 368), PROFISSAO, font=sans, fill=TINTA)
    # coluna direita: frase, cidade, selo
    xr = 878
    serif_b = fonte(GF + "Bitter[wght].ttf", 36, "Regular")
    d.text((xr, 200), FRASE[0], font=serif_b, fill=BRANCO)
    d.text((xr, 244), FRASE[1], font=fonte(GF + "Bitter-Italic[wght].ttf", 36, "Light Italic"), fill=CEU)
    d.text((xr, 308), CIDADE, font=fonte(INTER + "Inter-Regular.otf", 17), fill="#C9D6EA")
    tw = d.textlength(SELO_TXT, font=sans_b)
    d.rounded_rectangle([xr, 360, xr + tw + 44, 410], radius=25, fill=ALGODAO)
    d.text((xr + 22, 374), SELO_TXT, font=sans_b, fill=MARINHO)
    im.save(os.path.join(SITE, "og-image.jpg"), quality=86, optimize=True)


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
