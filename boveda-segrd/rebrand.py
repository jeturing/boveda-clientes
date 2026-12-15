#!/usr/bin/env python3
"""Rebranding Bóveda SEGRD sobre apps/browser del fork jeturing/boveda-clientes.

Se ejecuta en el checkout canónico de Miami (/root/App/boveda-clientes).
- Iconos y logos: generados desde el lockup oficial de la casa
  (/root/App/boveda-segrd/branding), glifo de nodos recortado en su caja
  gobernada (569,75,1007,513) — el mismo criterio del cliente web propio.
- Textos: barrido de marca en locales (solo valores "message"), manifiestos,
  URLs visibles en código y copy de tienda.
- Servidor por defecto: PRODUCTION_REGIONS pasa a una sola región, la
  plataforma SEGRD (vault.segrd.com, layout Vaultwarden).
"""
import base64
import json
import pathlib
import re
import sys

from PIL import Image, ImageDraw

ROOT = pathlib.Path("/root/App/boveda-clientes")
BRANDING = pathlib.Path("/root/App/boveda-segrd/branding")
report = []


def note(msg):
    report.append(msg)
    print(msg)


# ---------------------------------------------------------------- iconos
lockup_dark = Image.open(BRANDING / "logo-segrd-dark.png")
lockup_white = Image.open(BRANDING / "logo-segrd-white.png")
glyph = lockup_dark.crop((569, 75, 1007, 513))
assert glyph.size == (438, 438)
galpha = glyph.split()[3]

BLACK = (17, 17, 17)
GRAY = (128, 134, 139)


def glyph_img(size, color, pad_ratio=0.08):
    inner = int(size * (1 - 2 * pad_ratio))
    g = Image.new("RGBA", (inner, inner), color + (0,))
    g.putalpha(galpha.resize((inner, inner), Image.LANCZOS))
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.alpha_composite(g, ((size - inner) // 2, (size - inner) // 2))
    return canvas


def add_lock(img, size):
    out = img.copy()
    d = ImageDraw.Draw(out)
    bw = size * 0.52
    x0 = size - bw
    y0 = size - bw
    sw = max(1.5, size * 0.055)
    d.arc([x0 + bw * 0.28, y0 + bw * 0.02, x0 + bw * 0.72, y0 + bw * 0.55],
          start=180, end=0, fill=(32, 33, 36, 255), width=int(sw))
    d.rounded_rectangle([x0 + bw * 0.14, y0 + bw * 0.38, x0 + bw * 0.86, y0 + bw * 0.92],
                        radius=bw * 0.12, fill=(32, 33, 36, 255))
    kx, ky = x0 + bw * 0.5, y0 + bw * 0.58
    r = bw * 0.075
    d.ellipse([kx - r, ky - r, kx + r, ky + r], fill=(255, 255, 255, 255))
    d.polygon([(kx - r * 0.6, ky + r * 0.5), (kx + r * 0.6, ky + r * 0.5),
               (kx + r * 0.35, y0 + bw * 0.80), (kx - r * 0.35, y0 + bw * 0.80)],
              fill=(255, 255, 255, 255))
    return out


IMG_DIR = ROOT / "apps/browser/src/images"
icon_files = [p.name for p in IMG_DIR.iterdir()
              if re.match(r"(icon|berry)\d", p.name) and p.suffix == ".png"]
for name in sorted(icon_files):
    n = int(re.search(r"(\d+)", name).group(1))
    size = n * 2 if "@2x" in name else n
    if "gray" in name:
        img = glyph_img(size, GRAY)
    elif "locked" in name:
        img = add_lock(glyph_img(size, GRAY), size)
    else:
        img = glyph_img(size, BLACK)
    img.save(IMG_DIR / name)
note(f"iconos reemplazados: {len(icon_files)}")

# QR de descarga -> vault.segrd.com
qr_b64 = "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAIAAAAiOjnJAAAXLUlEQVR4nO2daVBUR9eAZy7DgCggiMqWMgoSEUUUhVjGJWVpNCk3NFFjtEzcQsxiFn4YUwmmeMsl0YpSGo1WosakoBJck6AIwRhRELUEISqKaBjZVJbBYZlhZt4fVn2f1ad5OXP79sww9vPz1Onb3XfO3O4+ffq02mq1qgQCpZEc3QCBayIMS8AFYVgCLgjDEnBBGJaAC8KwBFwQhiXggjAsAReEYQm4IAxLwAVhWAIuCMMScEGD1DMYDNeuXePaFFsZMWKEu7v7kxKz2XzlyhVHbasPGjTI39+fEF6/fv3Ro0ddllWr1TExMW5ubk8KTSZTUVGRkk1kJjIysmfPnihVK46CggLObbaZ6upqopH19fUObM9PP/0E31t8fDyyeH19PVG2urqaa4NlUFBQgDQY7FAoSc41aEqSpFarCaFardZqtQ5pj0qlIr43j0G2R6vVUrvjhK8dq8m1HYKnFmFYAi4IwxJwwaUMy2q1Go1GR9VOnWOZTCb7t8QZwLobqAQGBsbFxSnVlP9Bbm5uc3Nzl2parTYhIaGjo6NLzYcPH+bl5RHCkJCQ2NhYQlheXl5aWkoIo6KiwsLCCKFOpzt27BghjI6O7tevHyHMyckxGAxdNpKKt7f3iy++KK+sTVy4cKGmpkZ+eeTqsbCwEJZNSEhAFmckOjqaqFqSpJqaGtkPpHZn0aJFUDM1NRVqpqamQs25c+dCzfz8fKgZERFBqGm12oaGBkKtpqYGrsKio6Nl99omEhISYHcKCwuRxZmGQsy3QREsFouyD2xtbYVCaneoYytVqNFQPv9UTZbuKP4qOoPxx3WpOZbAeRCGJeCCMCwBF55Sw6LutFBnFR4eHshntrW1QaHZbIbClpYWQmI0Gq2udSSdyd1ApbS09MyZM7KLz5gxIzQ0VMH2NDU1/fzzz4TQYDAkJiYSQl9f32+//ZYQ5ubmIiuaMWNGcHAwIaT2Zfny5ffv339SotFoPD09kRVBdDrd8ePHZRefMGFCVFSU7OJ0kKtH6vp85syZUHPbtm0s7cnMzITPHDZsGKGGdzfcuHED1hIXFwc1f/31V2Qjt2zZgnxvLFDdDcOGDYOamZmZMl71/7Ft2zb4zJkzZ0JNO7kbqBAxUrZC9V+zQN2Qpw5wdvOeKA7jS2P8yag8pXMsAW+EYQm4IAxLwAXXNyxsjLYtcyy8D+KpRXl3gwNpa2vbsGED4TpqaGhAFh85cmRKSgohzMvLg2uuI0eOKBuQ7ubmtnbtWhaPg7PhUobV2tr65Zdfyi4+dOjQoUOHEsIdO3ZAw8rOzs7OzpZdEZU1a9a4kmG51FDI4zBFe3u7sg+kQj1M0a1xKcMSOA/CsARcEIYl4IIwrC5w4OmMbo1LrQp5MGPGjMDAQEKYlpZ28uRJh7SnuyAMqwuioqJgSMn169eFYf1vxFAoh6f2tCAeYVgCLgjDEnBBGJaAC8obFmMcJvX0geIwOhF4hFyywPjSeITOKr8qnDNnzpAhQ2QXHzVqlIKNUalUwcHB+/btI4Q6nW7q1Kmyn1lWVgaFn3766aRJkzDFly5dWlVVJbt2yJgxY7KysmQXj4yMVLAxj1HesEJDQ5U9ZsNIz549p0yZQgjz8/NPnTqlbEWjR4+GFXXWJGWr7tOnD7Jqu+H6cywr7bweD38BfnilNsnFcH3DEjgEYVgCLgjDEnCBybDsliy6W0RX2udt2O1VMHaHaVWYk5MzfPhwlicguXXrlh1qmTZt2ldffUUIDxw4AIVJSUlLliwhhNu3b4cR9/v371fWgXLz5k37vPO7d++yFGcyrObm5pKSEpYnOBV+fn4wSQTVdRIaGgo1Gxsb4dvApE61iba2tm7xzsUc6/+hZmGkeqWpQurY4WxXS9iNp7TbAt4IwxJwobsalos5rzvrTvftpg2Td6eaLtjUGDh5slqt8AlqtZo6zaJqQjXqZV1WqxU+E2p2luDKzc3Nbvm3lQVrWCNGjFB2Q54RtVodEBCA0ayoqIAZHEeNGgW7c/LkSai5ePFiqOnt7Q0r2rVr1zfffEMI33zzzcuXLxPC33777ZlnnnlSolarfX19CbW+ffveu3fPqT5a8KbPzsAalru7e//+/eW2x5GYzeba2lpCqNfrYXc8PT2hpsViQXbc19cXGoder4fP9Pf3xzxTkiR4XUp3wYlGN3tCHUl5fBuoFXXT0c0mnlLDEvBGGJaACy5lWPilInXUo671GMdHp5p62xPs5N1sNsNtL3d3d5Yo25aWFhh12atXL3iNll6vx8xLmpqaoFCSJB8fH0Lo5eXV2NhICI1GY+/evaFml/U+xmAwwMBULy8v+EzqH6CpqckOVujh4dGjRw+MJrU73t7e2NTfyHzwFy9e1AIY7ytcvnw5fGZ2djbUHDlyJNSkAjsYFhbWDsjNzYVlFy5cCDU7OjqQ3Vm0aBF8Zm5uLnymxWIhyra3t/fr1w/ZRxY+//xzZHcSEhJg8YsXLyKLY79YVtqtuIyR4yaTCT6T+mUyGo2yD2xR0/xpNBpq1VATD7U7Go0G+cz29nY7ZLbBn/SidseK/qYyzbEYg87wxRWPbsO/IDyMUzT7RPDZ7Z271ORd4DwIwxJwwZEx79RhgirsvtcnUS+Khri7uztbaiTqZBc/srOGJrNEo3t5eYWHhxNCqv9i0KBB0LYqKirsk+iBhTt37vTt27dLNZPJNHjw4EePHsmrpbW19d69e/LKqlSq+/fvQ09N79694a9jQyZ65OqRel8hI/v27UPWTgW5NxweHg7LUq/qnD9/Pkt75s+fL/tVqNXq5uZm2VXn5OQgK1q3bh0svnLlSqh5/PhxhpfB4b5CPFaGpZmL7eO6u7uzDPeMX26qz5PxDYvJu4ALwrAEXBCGJeAC1rCcbU4jSRLy+iT73LKkYruY2Wg02ucORKr7gzrZZZy3Yd0NPj4+48ePx2hWV1ez+CBKSkowNwxardaxY8di1uchISGyG9MZFRUVOp2OENbU1CCLjx49mggxcHNzO3v2LLGY12q18fHxLO2EVFRU/P3334SwV69e8MdljYpmWVJS2bt3L7LqH374ARafMGECsnhjY6PsRjK6G9577z3s+6VRWVkJnwm/WD4+PmazGdMeljyRKpVq165dNrw7HMrPsRi36JEjgiRJbW1tLBWxwJjcFrbcaDTCMClk4BQ7POY5YvIu4IIwLAEXhGEJuKC8YeFDHqibGMiZk8ViYZmCUDdTkZEIKuZ5JKxdq9W2tLQQQijpDMY5H0vcbGdgX2V9fT0yMXpDQwNyO3bw4MFQ+NJLL8Fz7hC1Wn3kyBHZvp/r169D4e3bt9PT0wnhc889FxMTQwjj4uJYtpyzsrKIIA6LxfLaa68RkTO+vr4wjLOpqenEiROEsK6uDtmef/755+rVq4Tw/PnzvXr1IoQvvPACk6cGuXosKChAPnDVqlWKr12pUBMoKM7q1asVbzn1BzMajZiyRUVFsOzEiRORVW/evBnZ8YyMDPk9xLsb8AOcfZLSWCwW/MEsFng4xOEgrtVqDQYDpiz19eLHMvwgjp8YUBGTdwEXhGEJuCAMS8AFrGE5W3S5JEn2OYjHYylOBa7LqFAdJa2trcha8FNGxg0l7AQtODj4o48+IoTl5eVHjx7FFM/Ly0OuK+fOnTtgwABCeODAgQcPHjwpsVqtcLbr4eHx9ttvE+ErjY2N33//PaZqKufPn9+6dSshnDhxYmxsrOxnQsxm86ZNmzC/pclkgj9EREQE1CwtLT158iQh/PPPP5FNSktLg46JRYsWYfPvsSwpqZvqiYmJUPOTTz5B9iczMxMWHzhwIKasn58fLMsjw+WGDRtY3hs8/YKHejaEynfffadglx+Tn5+PrJ1pjsXjC0wNl0PmtLHSEkwgl/E2YbfxEYI/gMXjfmF8MKOYvAu4IAxLwAVhWAIuMBkWfkWKP9FA9Wsg50nUVFg84jBZU/ww7Hrhp4wshzs6A+91wrobKisrYXb88vJyZPHZs2cHBQVhNCMjI6EwOTkZuhvWr19PZK9saWlZs2YN8UI1Gs2WLVuQ7UTS2Nj48ccfyy5eV1eHUfP29v7iiy8II6Zem1BWVrZ7925C6OXlhex4RkbGuXPnCOFbb70VFRVFCJ999lnMA1UqtLshPz8f+UCqu4EHgYGBmPaEhIQoXvWHH36Ifb8MBAYGItuTmZkJiy9evBhZ/P3334fFs7Ky5L4eqxXvbuDxXWXhcRpPjKYTDoVIrLR7eKhQfx38T0bNoIT3JVERk3cBF4RhCbggDEvABeVzN9gnVwI+usGprlm0CbxngTqPxG/p4C/DxoN1N4SHh6elpSE1oTA9Pf3w4cOEMDExceLEiYTwP//5D9xUh1itVni1BJWqqqoFCxYQwiFDhiQnJ2OK4/nggw/Gjh1LCJOTk6kHNwg0Gs3u3buJLVFPT0/456msrExKSiKE1LQR2dnZsONUYmJi4I/LmjaCZUmJB74LlUq1Z88eqIlMPcLImDFjWLoDA1dUKtXhw4eh5qRJkzDt0Wq17e3tmKqphykY6R65G6hQwwGo4fo2pE9lgEct1DkA3lWNPEXIY2QXuRsE3QZhWAIuCMMScMGRhkWdLjjb3hEVK203idpy5H0Tj49BszZLLjwCYtWK9+fIkSPw9MGUKVPg+igjI+Py5cuE8OrVq9CPsH//fiLs3Wq1zpkzp76+Xl4jx48fT03qB0lPT9+xYwchfPnll8eNG0cIqacPVqxYgYkIkCQpPj4ec/i4pKRk+PDhXaqpVKrp06evXbuWEP7444979uwhhOHh4TD2ZMOGDbCPNqD4OjM1NRXWkpKSAjWXLFmCbGRZWRksjoxuoDJ+/HhkdzZt2gSLb926FWrOmzcPap47d86mt9clGCffY5YtWwaLb9y4EVn80KFDLO1Ufii0Id4evXKGK3l8dAMj+DTD1I478HopqqcD3x7GOYmYvAu4IAxLwAVhWAIuKG9Y1KAD6qYBfrsDjveSJNln+sLYHcV3YPBpq6hV49vDOIXFuhuuXr2akJCA0XzllVfeffddQujv7+/v708Ia2tridMQnZGYmHjnzp0nJZIkHTx40M/P70mhXq9//vnnMa4jqrvh999/X7NmDSFMSEhYsWIFIQwICOjduzchrKmpgTdlJCUllZSUdNkePEaj8d9//8Vo+vj4wNslGhoaHj58SAjXr1//+uuvE8KgoCDkAXQqWPNva2tDXmTS3t6OzE3Qv39/ZIYJnU4Hax80aFCfPn2elBgMBpZodL1eD2sxmUzI7lDdH3V1dSwXwLCg1+v1ej1GMzAwkCWdBBXshxH/g/E4aAC//9ShkPFaZeowwdidbrGRwCNHlZi8C7ggDEvABeUNi4dDHD7TPm53drpLOxUHO3mnpkWgwiMtk1arJWrnkSpSkiTYR7VaDXNuubm5wclTR0cHdENoNBr4TJPJBA2OJcTAYrHAGackSUjfBI+oVKxhxcTE1NbWYjR5xGCcPn0a/ma+vr7K1jJr1izYx71798Kla0pKyurVqwnhqlWrDh06RAjT09Pj4uIIYWxs7O3bt5+UaLXasrIy2T3Kzc2FzqAFCxbAuAwqPA6LYw3Lzc0Nem7sho+Pjx1qgd9FlUolSRIM46Fe+NPc3Aw1vby84HujfiH8/Pxkd5Na0MPDw4E/mZi8y4E6ClPNBT/HYjnRQC3r2OmdMCwBF4RhCbjwlBoWftzBb+XaJ7dRdwE7eTeZTLIDzHmgVqsDAgIw62Q3NzeYBc/Hxwe5yKVut+n1elicMaEUxGKxPHjwgJgqaTQaYofUOcEaVlFREethfkWRJEmn02H2sAcOHHjjxg1CePbsWcx1m6pOpsDJycnr16/HaLJw//790NBQ4uMaFRVVXFysbEU8sOFOOh4HsWVj068IP2xqtZqlO4/PC8gujsdsNhMVdRdXfnedYz0lE5ru283ualgCJ0cYloALrmZYcMOYGv1nt/g76pY8coCz0rIm44MZHZvKkOlCaW9vb3i3IA9u3bpF3Z4jcHNzGzlyJPHqAwMDYdR5VVXVsGHDCGFTU1NlZSUhDAgIQB65rqysbGpqIoRlZWXwhktkNk13d/fo6GjCtvAxxA8fPkSG2wcHB8MTCXfv3oUnEsLCwrA71sgT04WFhbDs7NmzWU5h44HZCiRJqqmpwZQlTmE8ZuzYsVAzIyMDaiYlJSEbuXDhQtQbp6HVahsaGvAvhIB6cSSe1NRU+Mzp06dDzQsXLiCbxPS1tJsDwsqwxqaOHdRAJaomPh7cqdwxNkGdGLAM4irXm2MJnARhWAIuCMMScMH1DYt6HTXeB4Gf3kFPh02wxAfjr9ymQp1OMXpkmNwNVHQ63bVr12QXHzVqlOzd+46OjtOnTxOm0NDQMGXKFEIzNDT01KlThLC6uhpqenp6Qs2IiAjoZxk9ejQ8Yk8lLy+PSL5tsVj++OMP6JhAAhMj2kRxcTHsI/VSAhtArh6p7oaZM2dCze3bt7O0JzMzEz4T+pyo7gZqYE9oaCh8IPX6xXnz5kFNmPZSpVJt3LgR+d6oREREsLwiB1JYWIjsI4dzP+h0KFRYvsDUM2rUuwKowxZ+KGQ84tZ9HRN4XH+OJXAIwrAEXBCGJeCCSxmW1WqFkyfq7jX1uDZVk+qYYMyXhLyPqVujvLvBgXh4eCxfvpzIYtCjR499+/YRmk1NTUuXLiWE8Cy8SqWKiYmBmjExMVDzr7/+qqioIITTp0+HgflvvPFGXV3dkxKLxZKWlibbExYcHDx16lSMZnFxMaNvAgty9Yh3N+zcuZOlPVlZWfCZSHcDFZ1OB2uJj49HdhzPrFmzYEW5ubnI4kTaS5uYNm0aspbNmzfLrkXlWHeDs0E9lcUjcwnVr4H0njDepYMPwWDcHsDj+oYlcAjCsARcEIYl4IIwLKdAq9WyHCFU/HR/Z+Ancy7lbugu7Ny5s6Gh4UmJ2WxGGkffvn1XrlxJCKknLIqLi48fP04IOzo61q1bRwhPnDhx6dIlQvjqq6/CzfLQ0FBMI1XCsBxCSkpKdXW1vLJBQUEpKSkYzYKCgs8++4wQrlu3DhZvbm6GhrVixQoYRIRHDIUOgOUqEXxkBD4Eg7qRwDi8CsMScEEYloALwrAEXFDesBh3/nlcGARx7N1JBoNBdll8RgbqFhN1L4vHnQ/KrwonT57Msg8N95t5cOPGjXfeeYcQxsbGLlu2jBDm5OTAo/dz586dPHmy7Nq//vprmOUBotfr165dS+wh6nQ62HIqMI+hSqU6duwYPCUBr25UAORmNT66gQcs0Q03b95EvopZs2bB4hs3boSa1MMU8+fPh5pnzpyR3evm5mYHZow5evSo7JZbn4boBjzUsYM6TPAYOyAsI6bDEYYl4IIwLAEXhGEJuMBkWIxnU/GwzGG9vLyQmtTuUNfnVCG1OI8b2+wDdcaJR23FRcRevHhxzJgxhDAwMJB6AEFxcnNzibSFkiRVVVUR5xQMBsOSJUuIwxQGgyEnJwdTS0hISGxsLCEsLy8vLS0lhFFRUWFhYYTw0qVL9+7dI4Tjxo2DqSh27doVFBTUZXtqa2uDg4OJzcEBAwawJDH45ZdfDh48iNGMi4uDOTK3bNmCzVWJXD1S3Q0OBJ+7wQkpKyvDvPOamhr4qY6OjrZp2U+wadMmlpYXFBQgK3KpORb+fmHHwhLTx5j3gXFfBD8ncSnDEjgPwrAEXBCGJeAC1rCcLaWTxWKxgvWslZa7wQmBLe9MDb525OUDnUEsmW0FbwZYd4PBYGBJAMmDESNGEHt2ZrP5ypUryB45kOHDh2OyhppMpqKiIkLYo0ePqKgo2VVXV1dDnwieyMhIZFw11rAEApsQcywBF4RhCbggDEvABWFYAi4IwxJwQRiWgAvCsARcEIYl4IIwLAEXhGEJuCAMS8AFYVgCLvwXLbglh3JJ/p0AAAAASUVORK5CYII="
(IMG_DIR / "download-qr.png").write_bytes(base64.b64decode(qr_b64))
note("download-qr.png -> https://vault.segrd.com")

# Logos del popup (568x86, lockup centrado a altura completa)
POPUP_IMG = ROOT / "apps/browser/src/popup/images"
for lk, out in [(lockup_dark, "logo-dark@2x.png"), (lockup_white, "logo-white@2x.png")]:
    scale = 86 / lk.height
    w = int(lk.width * scale)
    lk2 = lk.resize((w, 86), Image.LANCZOS)
    canvas = Image.new("RGBA", (568, 86), (0, 0, 0, 0))
    canvas.alpha_composite(lk2, ((568 - w) // 2, 0))
    canvas.save(POPUP_IMG / out)
note("logos popup reemplazados (568x86)")

# ---------------------------------------------------------------- textos
CHAIN = [
    ("vault.bitwarden.com", "vault.segrd.com"),
    ("bitwarden.com", "segrd.com"),
    ("bitwarden.eu", "segrd.com"),
    ("bitwarden.net", "segrd.com"),
    ("Bitwarden Inc.", "Jeturing Inc."),
    ("Bitwarden Password Manager", "Bóveda SEGRD"),
    ("Bitwarden", "SEGRD"),
]


def apply_chain(text):
    for a, b in CHAIN:
        text = text.replace(a, b)
    return text


def replace_in_file(path, pairs, label):
    text = path.read_text(encoding="utf-8")
    orig = text
    counts = {}
    for a, b in pairs:
        c = text.count(a)
        if c:
            counts[a] = c
            text = text.replace(a, b)
    if text != orig:
        path.write_text(text, encoding="utf-8")
    note(f"{label}: {counts}")
    return counts


# Manifiestos
for mf in ["apps/browser/src/manifest.json", "apps/browser/src/manifest.v3.json"]:
    replace_in_file(ROOT / mf, [
        ('"short_name": "Bitwarden"', '"short_name": "Bóveda SEGRD"'),
        ('"author": "Bitwarden Inc."', '"author": "Jeturing Inc."'),
        ('"homepage_url": "https://bitwarden.com"', '"homepage_url": "https://segrd.com"'),
        ('"default_title": "Bitwarden"', '"default_title": "Bóveda SEGRD"'),
    ], mf)

# Entorno por defecto: una sola región, la plataforma SEGRD
env_path = ROOT / "libs/common/src/platform/services/default-environment.service.ts"
text = env_path.read_text(encoding="utf-8")
new_regions = """export const PRODUCTION_REGIONS: RegionConfig[] = [
  {
    // Bóveda SEGRD (fork jeturing/boveda-clientes): la única región de
    // producción es la plataforma de la casa. La clave se mantiene en
    // Region.US para no alterar la maquinaria de región por defecto;
    // todas las URL apuntan a vault.segrd.com con el layout de un
    // servidor autoalojado (/api, /identity, /icons, /notifications).
    key: Region.US,
    domain: "segrd.com",
    urls: {
      base: "https://vault.segrd.com",
      api: "https://vault.segrd.com/api",
      identity: "https://vault.segrd.com/identity",
      icons: "https://vault.segrd.com/icons",
      webVault: "https://vault.segrd.com",
      notifications: "https://vault.segrd.com/notifications",
      events: "https://vault.segrd.com/events",
      scim: "https://vault.segrd.com/scim",
      send: "https://vault.segrd.com",
    },
  },
];"""
text2, n = re.subn(r"export const PRODUCTION_REGIONS: RegionConfig\[\] = \[.*?\n\];",
                   new_regions, text, count=1, flags=re.S)
assert n == 1, "PRODUCTION_REGIONS no localizado"
env_path.write_text(text2, encoding="utf-8")
note("default-environment.service.ts: PRODUCTION_REGIONS -> SEGRD")

# SVG de marca en libs/assets (logo del login del popup e icono)
LOCKUP_D = "M360.0,508.5L222.0,508.5L159.0,502.5L133.0,496.5L104.0,484.5L91.0,475.5L79.5,464.0L72.5,454.0L67.5,444.0L61.5,422.0L60.0,390.5L113.0,390.5L114.5,392.0L115.5,414.0L121.5,431.0L133.0,444.5L147.0,452.5L176.0,459.5L233.0,462.5L368.0,461.5L403.0,458.5L433.0,452.5L456.0,443.5L474.5,429.0L483.5,414.0L488.5,393.0L487.5,356.0L484.5,343.0L479.5,333.0L470.0,322.5L446.0,310.5L422.0,305.5L390.0,302.5L232.0,301.5L181.0,297.5L145.0,291.5L120.0,284.5L102.0,276.5L90.0,268.5L75.5,254.0L64.5,232.0L59.5,202.0L59.5,167.0L64.5,138.0L70.5,124.0L78.5,112.0L91.0,99.5L102.0,91.5L121.0,81.5L148.0,72.5L206.0,62.5L258.0,59.5L379.0,59.5L437.0,64.5L479.0,74.5L506.0,87.5L515.0,94.5L528.5,110.0L536.5,126.0L540.5,140.0L543.5,165.0L543.0,176.5L490.0,176.5L488.5,175.0L488.5,161.0L484.5,143.0L477.5,130.0L470.0,122.5L447.0,111.5L417.0,106.5L281.0,104.5L201.0,108.5L176.0,112.5L155.0,118.5L135.0,129.5L124.5,140.0L119.5,149.0L115.5,161.0L113.5,178.0L116.5,213.0L121.5,224.0L131.0,234.5L149.0,244.5L177.0,251.5L220.0,255.5L379.0,256.5L440.0,261.5L475.0,269.5L501.0,280.5L516.0,291.5L528.5,306.0L536.5,322.0L540.5,336.0L543.5,365.0L543.5,391.0L541.5,410.0L536.5,430.0L528.5,447.0L519.5,459.0L498.0,477.5L463.0,493.5L419.0,503.5L360.0,508.5ZM1345.0,475.5L1201.0,475.5L1171.0,474.5L1134.0,470.5L1108.0,464.5L1080.0,452.5L1067.0,443.5L1050.5,425.0L1037.5,396.0L1030.5,355.0L1029.5,207.0L1032.5,174.0L1040.5,142.0L1052.5,119.0L1072.0,99.5L1105.0,83.5L1134.0,76.5L1156.0,73.5L1195.0,71.5L1374.0,72.5L1415.0,77.5L1449.0,86.5L1474.0,99.5L1491.5,116.0L1503.5,137.0L1509.5,157.0L1512.5,179.0L1512.0,201.5L1464.0,201.5L1461.5,167.0L1457.5,153.0L1449.5,139.0L1441.0,130.5L1428.0,122.5L1400.0,115.5L1343.0,112.5L1218.0,112.5L1143.0,115.5L1123.0,119.5L1107.0,126.5L1097.5,134.0L1086.5,152.0L1081.5,171.0L1078.5,200.0L1078.5,342.0L1080.5,367.0L1084.5,388.0L1093.5,408.0L1109.0,421.5L1124.0,427.5L1143.0,431.5L1166.0,433.5L1355.0,434.5L1397.0,431.5L1425.0,425.5L1444.0,414.5L1456.5,397.0L1461.5,380.0L1463.5,362.0L1463.0,314.5L1271.0,314.5L1270.5,274.0L1512.5,274.0L1512.5,361.0L1510.5,380.0L1501.5,412.0L1488.5,433.0L1470.0,449.5L1437.0,464.5L1395.0,472.5L1345.0,475.5ZM634.0,527.5L613.0,526.5L592.0,516.5L577.5,500.0L571.5,483.0L570.5,462.0L574.5,446.0L583.5,431.0L609.5,408.0L615.5,385.0L611.5,368.0L597.0,350.5L581.5,338.0L572.5,318.0L572.5,293.0L576.5,280.0L586.0,266.5L609.5,247.0L615.5,224.0L611.5,207.0L597.0,189.5L581.5,177.0L568.5,150.0L568.5,122.0L573.5,107.0L579.5,97.0L588.0,88.5L608.0,77.5L623.0,74.5L649.0,77.5L672.5,93.0L692.0,127.5L707.0,131.5L720.0,130.5L731.0,126.5L740.5,118.0L756.0,98.5L778.0,87.5L802.0,87.5L817.0,93.5L824.5,99.0L849.0,125.5L862.0,130.5L882.0,130.5L894.0,125.5L903.5,117.0L919.0,96.5L937.0,88.5L963.0,87.5L970.0,89.5L984.0,97.5L996.5,111.0L1006.5,132.0L1006.5,158.0L995.5,180.0L985.0,190.5L968.0,198.5L941.0,199.5L929.0,196.5L913.0,187.5L895.0,163.5L883.0,158.5L863.0,157.5L844.0,166.5L822.0,190.5L801.0,199.5L779.0,199.5L767.0,196.5L757.0,191.5L745.5,181.0L738.5,168.0L732.0,162.5L717.0,157.5L704.0,157.5L685.0,164.5L676.5,173.0L668.5,185.0L649.5,200.0L644.5,209.0L642.5,219.0L643.5,238.0L649.5,249.0L677.5,277.0L683.5,295.0L683.5,317.0L680.5,328.0L671.5,342.0L649.5,361.0L642.5,377.0L642.5,396.0L647.5,408.0L670.0,428.5L682.5,443.0L687.5,458.0L688.5,478.0L684.5,492.0L671.0,512.5L649.0,525.5L634.0,527.5ZM866.0,436.5L842.0,432.5L832.0,427.5L815.0,413.5L806.5,401.0L801.0,396.5L792.0,393.5L698.0,393.5L693.0,391.5L690.5,388.0L689.5,376.0L697.0,367.5L801.0,366.5L811.0,360.5L834.0,335.5L858.0,325.5L881.0,326.5L900.0,337.5L912.5,352.0L919.5,370.0L919.5,393.0L912.5,411.0L904.0,421.5L885.0,432.5L866.0,436.5ZM1110.0,625.5L1096.5,625.0L1095.5,592.0L1092.0,586.5L1082.0,583.5L1001.0,583.5L1000.5,625.0L986.0,625.5L985.5,517.0L1075.0,516.5L1092.0,518.5L1104.0,522.5L1109.5,528.0L1112.5,535.0L1112.5,560.0L1108.5,570.0L1103.0,575.5L1095.5,578.0L1105.0,582.5L1109.5,590.0L1110.0,625.5ZM1233.0,625.5L1134.5,625.0L1135.0,516.5L1225.0,516.5L1247.0,520.5L1258.5,528.0L1264.5,540.0L1266.5,559.0L1266.5,583.0L1263.5,606.0L1260.5,612.0L1251.0,620.5L1233.0,625.5ZM923.0,627.5L906.0,627.5L889.0,621.5L878.5,612.0L866.0,595.5L853.0,591.5L840.0,591.5L828.0,596.5L806.0,620.5L789.0,627.5L772.0,627.5L759.0,623.5L746.0,616.5L737.5,609.0L727.5,590.0L727.5,564.0L729.5,558.0L734.5,548.0L746.0,536.5L769.0,526.5L792.0,528.5L805.0,534.5L814.5,544.0L821.5,558.0L828.0,564.5L838.0,569.5L856.0,569.5L864.0,566.5L870.0,562.5L889.0,541.5L905.0,534.5L925.0,534.5L931.0,536.5L945.0,545.5L955.5,558.0L960.5,574.0L960.5,590.0L951.5,611.0L941.0,620.5L923.0,627.5ZM1484.0,627.5L1467.0,627.5L1449.0,620.5L1441.5,614.0L1427.0,595.5L1414.0,591.5L1401.0,591.5L1389.0,596.5L1367.0,620.5L1350.0,627.5L1334.0,627.5L1320.0,623.5L1310.0,618.5L1299.5,610.0L1289.5,591.0L1289.5,561.0L1294.5,550.0L1306.0,537.5L1330.0,526.5L1343.0,526.5L1363.0,532.5L1373.5,541.0L1384.5,560.0L1392.0,566.5L1400.0,569.5L1417.0,569.5L1425.0,566.5L1430.0,563.5L1449.0,542.5L1466.0,534.5L1490.0,535.5L1504.0,543.5L1517.5,559.0L1521.5,571.0L1521.5,592.0L1515.5,607.0L1504.0,619.5L1484.0,627.5ZM1084.5,570.0L1094.0,567.5L1098.5,560.0L1098.5,539.0L1094.0,531.5L1075.0,528.5L1000.5,529.0L1001.0,570.5L1084.5,570.0ZM1233.5,613.0L1245.0,609.5L1250.5,601.0L1251.5,595.0L1251.5,547.0L1248.5,537.0L1244.0,532.5L1236.0,529.5L1224.0,528.5L1148.5,529.0L1149.0,613.5L1233.5,613.0Z"
GLYPH_D = "M122.0,457.5L39.0,457.5L28.5,445.0L23.5,433.0L21.5,407.0L25.5,391.0L34.5,376.0L60.5,353.0L66.5,330.0L62.5,313.0L51.5,299.0L32.5,283.0L23.5,263.0L23.5,238.0L27.5,225.0L37.0,211.5L60.5,192.0L66.5,169.0L62.5,152.0L50.5,137.0L32.5,122.0L19.5,95.0L19.5,67.0L24.5,52.0L30.5,42.0L39.0,33.5L59.0,22.5L74.0,19.5L100.0,22.5L123.5,38.0L143.0,72.5L158.0,76.5L171.0,75.5L182.0,71.5L191.5,63.0L207.0,43.5L229.0,32.5L253.0,32.5L268.0,38.5L275.0,43.5L300.0,70.5L313.0,75.5L333.0,75.5L345.0,70.5L354.5,62.0L370.0,41.5L388.0,33.5L414.0,32.5L421.0,34.5L435.0,42.5L447.5,56.0L457.5,77.0L457.5,103.0L446.5,125.0L436.0,135.5L419.0,143.5L392.0,144.5L380.0,141.5L364.0,132.5L346.0,108.5L334.0,103.5L314.0,102.5L295.0,111.5L273.0,135.5L252.0,144.5L230.0,144.5L218.0,141.5L208.0,136.5L196.5,126.0L189.5,113.0L183.0,107.5L168.0,102.5L155.0,102.5L136.0,109.5L127.5,118.0L119.5,130.0L100.5,145.0L95.5,154.0L93.5,164.0L93.5,179.0L95.5,186.0L100.5,194.0L128.5,222.0L134.5,240.0L134.5,262.0L131.5,273.0L122.5,287.0L100.5,306.0L93.5,322.0L93.5,341.0L96.5,350.0L130.5,383.0L138.5,403.0L139.5,423.0L136.5,434.0L122.0,457.5ZM317.0,381.5L293.0,377.5L283.0,372.5L266.0,358.5L257.5,346.0L252.0,341.5L243.0,338.5L149.0,338.5L144.0,336.5L141.5,333.0L140.5,321.0L148.0,312.5L252.0,311.5L262.0,305.5L281.5,283.0L287.0,279.5L309.0,270.5L332.0,271.5L351.0,282.5L363.5,297.0L370.5,315.0L370.5,338.0L363.5,356.0L355.0,366.5L336.0,377.5L317.0,381.5Z"


def replace_svg_body(path, markup):
    text = path.read_text(encoding="utf-8")
    i = text.index("svg`") + len("svg`")
    j = text.rindex("`;")
    path.write_text(text[:i] + markup + text[j:], encoding="utf-8")
    note(f"{path.name}: svg sustituido")


logo_markup = (
    '\n  <svg viewBox="0 0 1581 687" xmlns="http://www.w3.org/2000/svg">\n'
    "    <title>Bóveda SEGRD</title>\n"
    f'    <path class="tw-fill-marketing-logo" fill-rule="evenodd" clip-rule="evenodd" d="{LOCKUP_D}" />\n'
    "  </svg>\n"
)
replace_svg_body(ROOT / "libs/assets/src/svg/svgs/bitwarden-logo.icon.ts", logo_markup)
replace_svg_body(ROOT / "libs/assets/src/svg/svgs/bitwarden-logo-beta.icon.ts", logo_markup)

icon_markup = (
    '\n<svg viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">\n'
    '  <path d="M17.3333 0H2.66667C1.19391 0 0 1.19391 0 2.66667V17.3333C0 18.8061 1.19391 20 2.66667 20H17.3333C18.8061 20 20 18.8061 20 17.3333V2.66667C20 1.19391 18.8061 0 17.3333 0Z" fill="#013599" />\n'
    '  <g transform="translate(3.5,3.5) scale(0.0272)" fill="#ffffff">\n'
    f'    <path fill-rule="evenodd" clip-rule="evenodd" d="{GLYPH_D}" />\n'
    "  </g>\n"
    "</svg>\n"
)
replace_svg_body(ROOT / "libs/assets/src/svg/svgs/bitwarden-icon.ts", icon_markup)

# Locales: primero claves curadas en en/es, luego cadena genérica en TODOS
CURATED = {
    "en": {
        "appName": "Bóveda SEGRD",
        "extName": "Bóveda SEGRD",
        "extNameBeta": "Bóveda SEGRD Beta",
        "extDesc": "At home, at work, or on the go, SEGRD easily secures all your passwords, passkeys, and sensitive information",
    },
    "es": {
        "appName": "Bóveda SEGRD",
        "extName": "Bóveda SEGRD",
        "extNameBeta": "Bóveda SEGRD Beta",
        "extDesc": "En casa, en el trabajo o donde estés, SEGRD protege tus contraseñas, passkeys e información confidencial",
    },
}
assert len(CURATED["en"]["extDesc"]) <= 112 and len(CURATED["es"]["extDesc"]) <= 112

LOCALES = ROOT / "apps/browser/src/_locales"
total_msgs = 0
for loc_dir in sorted(LOCALES.iterdir()):
    mf = loc_dir / "messages.json"
    if not mf.exists():
        continue
    raw = mf.read_text(encoding="utf-8")
    loc = loc_dir.name
    if loc in CURATED:
        for key, val in CURATED[loc].items():
            pat = re.compile(r'("' + key + r'"\s*:\s*\{\s*"message"\s*:\s*")(?:[^"\\]|\\.)*(")')
            raw, c = pat.subn(lambda m: m.group(1) + val.replace("\\", "\\\\").replace('"', '\\"') + m.group(2), raw, count=1)
            assert c == 1, f"{loc}:{key} no localizado"
    def sweep_msg(m):
        global total_msgs
        total_msgs += 1
        return m.group(1) + apply_chain(m.group(2)) + m.group(3)
    raw2 = re.sub(r'("message"\s*:\s*")((?:[^"\\]|\\.)*)(")', sweep_msg, raw)
    if raw2 != raw:
        mf.write_text(raw2, encoding="utf-8")
note(f"locales: barrido aplicado (mensajes procesados: {total_msgs})")

# Copy de tienda (store/locales/*.resx): barrido dentro de <value>
STORE = ROOT / "apps/browser/store/locales"
resx_count = 0
for resx in STORE.rglob("copy.resx"):
    raw = resx.read_text(encoding="utf-8")
    raw2 = re.sub(r"(<value>)(.*?)(</value>)",
                  lambda m: m.group(1) + apply_chain(m.group(2)) + m.group(3),
                  raw, flags=re.S)
    if raw2 != raw:
        resx.write_text(raw2, encoding="utf-8")
        resx_count += 1
note(f"store copy.resx barridos: {resx_count}")

# URLs visibles en código (apps/browser/src + libs/auth/src), sin specs/stories
welcome = ROOT / "apps/browser/src/platform/services/browser-initial-install.service.ts"
replace_in_file(welcome, [
    ('const WELCOME_PAGE_URL = "https://bitwarden.com/browser-start/";',
     'const WELCOME_PAGE_URL = "https://vault.segrd.com";'),
], "welcome page")

url_files = 0
for base in [ROOT / "apps/browser/src", ROOT / "libs/auth/src"]:
    for p in base.rglob("*"):
        if p.suffix not in (".ts", ".html"):
            continue
        if ".spec." in p.name or ".stories." in p.name:
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        t2 = t.replace("https://www.bitwarden.com", "https://segrd.com") \
              .replace("https://bitwarden.com", "https://segrd.com")
        if t2 != t:
            p.write_text(t2, encoding="utf-8")
            url_files += 1
note(f"URLs bitwarden.com -> segrd.com en código: {url_files} ficheros")

# Verificación de restos en valores visibles en/es
for loc in ["en", "es"]:
    data = json.loads((LOCALES / loc / "messages.json").read_text(encoding="utf-8"))
    leftovers = {k: v.get("message", "") for k, v in data.items()
                 if "bitwarden" in v.get("message", "").lower()}
    note(f"restos 'bitwarden' en messages {loc}: {len(leftovers)} {list(leftovers)[:10]}")

print("REBRAND-OK")
