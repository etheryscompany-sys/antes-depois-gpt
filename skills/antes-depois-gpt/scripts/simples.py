"""Comparação sem detector facial. Duas fotos inteiras, sem alterar proporções."""
import argparse
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageOps
from comum import ffmpeg, fonte, pasta_trabalho, proxima_versao, utf8

W, H, FPS = 720, 1280, 24
FUNDO = "#151617"


def foto(path):
    with Image.open(path) as im:
        return ImageOps.exif_transpose(im).convert("RGB")


def texto(im, x, y, valor, largura, escala):
    if not valor:
        return
    draw = ImageDraw.Draw(im)
    f = fonte("final", escala)
    if f.getlength(valor) > largura:
        f = fonte("final", escala * largura / f.getlength(valor))
    draw.text((x, y), valor, font=f, fill="white", anchor="mm")


def cena(imagens, perfil=""):
    tela = Image.new("RGB", (W, H), FUNDO)
    largura = W // len(imagens)
    for i, (im, nome) in enumerate(imagens):
        x = i * largura + largura // 2
        ajustada = ImageOps.contain(im, (largura - 4, 830), Image.Resampling.LANCZOS)
        tela.paste(ajustada, (x - ajustada.width // 2, 585 - ajustada.height // 2))
        texto(tela, x, 136, nome, largura - 32, .63)
    texto(tela, W // 2, 1032, perfil, W - 164, .68)
    return tela


def escrever(pipe, cenas):
    for i, (img, segundos) in enumerate(zip(cenas, (3, 3, 4))):
        if i:
            faixa = Image.new("RGB", (2 * W, H))
            faixa.paste(cenas[i-1])
            faixa.paste(img, (W, 0))
            for j in range(1, 13):
                u = j / 13
                x = round(W * u * u * (3 - 2 * u))
                pipe.write(faixa.crop((x, 0, x + W, H)).tobytes())
        dados = img.tobytes()
        for _ in range(segundos * FPS):
            pipe.write(dados)


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("caso", type=Path)
    ap.add_argument("--antes", required=True, type=Path)
    ap.add_argument("--depois", required=True, type=Path)
    ap.add_argument("--final", default="nenhum")
    a = ap.parse_args()
    if a.antes.samefile(a.depois):
        ap.error("Escolha um arquivo diferente para cada etapa.")
    perfil = "" if a.final.lower() in ("nenhum", "nao", "não") else a.final
    par = [(foto(a.antes), "ANTES"), (foto(a.depois), "DEPOIS")]
    cenas = [cena([item]) for item in par] + [cena(par, perfil)]
    pasta = pasta_trabalho(a.caso.resolve())
    dest = proxima_versao(pasta, "comparacao", ".mp4")
    folha = dest.with_suffix(".jpg")
    resumo = Image.new("RGB", (3 * W // 2, H // 2))
    for i, img in enumerate(cenas):
        resumo.paste(img.resize((W // 2, H // 2)), (i * W // 2, 0))
    resumo.save(folha, quality=92)
    cmd = [ffmpeg(), "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
           "-threads", "2", "-preset", "veryfast", "-crf", "17", "-pix_fmt",
           "yuv420p", "-movflags", "+faststart", str(dest)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        with proc.stdin:
            escrever(proc.stdin, cenas)
        if proc.wait():
            raise SystemExit("Falha ao gravar o MP4.")
    print("vídeo:", dest)
    print("folha:", folha)


if __name__ == "__main__":
    main()
