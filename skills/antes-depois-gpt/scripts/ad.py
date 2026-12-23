"""Execução local sem downloads. Use iniciar, diagnostico, simples ou as etapas do vídeo."""
import os
import offline
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
CASA = Path.home() / ".antes-depois"
LIBS = CASA / ("libs-py%d%d" % sys.version_info[:2])
TESTE = ("import sys, types\n"
         "for n in ('matplotlib', 'matplotlib.pyplot'): sys.modules.setdefault(n, types.ModuleType(n))\n"
         "import numpy, cv2, PIL.Image, PIL.ImageFont\n"
         "from mediapipe.tasks.python import vision\n"
         "vision.FaceLandmarker\n"
         "from preparar import rosto\n"
         "rosto(numpy.zeros((320, 240, 3), numpy.uint8))\n")

ETAPAS = {
    "preparar": ("preparar.py", []), "musica": ("batidas.py", []), "plano": ("plano.py", []),
    "previa": ("render.py", ["--previa"]), "teste": ("render.py", ["--teste"]), "video": ("render.py", []),
    "configurar": ("configurar.py", []),
}


def ambiente_de(libs):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
               GLOG_minloglevel="2", TF_CPP_MIN_LOG_LEVEL="3")
    if libs:
        env["PYTHONPATH"] = os.pathsep.join([str(libs)] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else []))
    return offline.ambiente(env, libs)


def funciona(python, libs):
    try:
        r = subprocess.run([str(python), "-c", TESTE], env=ambiente_de(libs), cwd=AQUI, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=120)
        return r.returncode == 0
    except Exception:
        return False


def ffmpeg_do_sistema():
    """O FFmpeg instalado, se ele souber gravar H.264 (alguns vêm sem)."""
    exe = shutil.which("ffmpeg")
    if not exe:
        return None
    try:
        saida = subprocess.run([exe, "-hide_banner", "-encoders"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               timeout=30).stdout.decode("utf-8", "ignore")
        return exe if "libx264" in saida else None
    except Exception:
        return None


def ffmpeg_das_libs(python, libs):
    try:
        r = subprocess.run([str(python), "-c", "import imageio_ffmpeg as f; print(f.get_ffmpeg_exe())"],
                           env=ambiente_de(libs), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60)
        exe = r.stdout.decode("utf-8", "ignore").strip().splitlines()[-1]
        return exe if os.path.exists(exe) else None
    except Exception:
        return None



def principal(tmp):
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Etapas:", ", ".join(ETAPAS), "iniciar, diagnostico, simples")
        return 0
    etapa, resto = sys.argv[1], sys.argv[2:]
    if etapa not in (*ETAPAS, "iniciar", "diagnostico", "simples"):
        sys.exit("Etapa desconhecida.")
    exe = ffmpeg_do_sistema() or ffmpeg_das_libs(sys.executable, None)
    if not exe and LIBS.is_dir():
        exe = ffmpeg_das_libs(sys.executable, LIBS)
    if not exe:
        sys.exit("SEM VÍDEO. Falta FFmpeg com H.264.")
    if etapa == "simples":
        return subprocess.run([sys.executable, str(AQUI/"simples.py"), *resto],
                              env=dict(ambiente_de(None), AD_FFMPEG=exe)).returncode
    py, libs = sys.executable, None
    if not funciona(py, None):
        if LIBS.is_dir() and funciona(py, LIBS):
            libs = str(LIBS)
        elif offline.disponivel():
            try:
                local = offline.extrair(tmp)
                if funciona(py, local):
                    libs = local
                    print("Detector do pacote carregado sem internet.")
            except (OSError, ValueError) as erro:
                print(erro)
        if not libs:
            teste = subprocess.run([py, "-c", TESTE], capture_output=True, cwd=AQUI, env=ambiente_de(None))
            erro = teste.stderr.decode("utf8","replace").strip().splitlines()
            if erro:
                print("Diagnóstico do ambiente:", erro[-1])
            if subprocess.run([py, "-c", "from PIL import Image, ImageFont, ImageOps"], capture_output=True).returncode:
                sys.exit("SEM VÍDEO. Falta Pillow.")
            print("SIMPLES. Apenas comparação com duas fotos. O modo completo exige MediaPipe, OpenCV, NumPy e Pillow.")
            return 0 if etapa == "iniciar" else 2
    env = dict(ambiente_de(libs), AD_FFMPEG=exe)
    if etapa == "iniciar":
        print("PRONTO. Modo completo disponível.")
        return 0
    if etapa == "diagnostico":
        with tempfile.TemporaryDirectory() as tmp:
            prova = TESTE + """
from comum import fonte, FONTES
for papel in FONTES:
    fonte(papel)
"""
            subprocess.run([py, "-c", prova], env=env, cwd=AQUI, check=True)
            subprocess.run([exe, "-v", "error", "-f", "lavfi", "-i", "color=black:s=180x320",
                            "-frames:v", "2", "-c:v", "libx264", str(Path(tmp)/"teste.mp4")], check=True)
        print("OK. Fontes, detector facial e codificador de vídeo.")
        return 0
    script, extra = ETAPAS[etapa]
    return subprocess.run([py, str(AQUI / script), *resto, *extra], env=env).returncode


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="antes-depois-") as tmp:
        sys.exit(principal(tmp))
