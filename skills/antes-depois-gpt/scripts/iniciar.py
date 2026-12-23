"""Início para a aluna. O diagnóstico detalhado continua disponível em ad.py."""
from pathlib import Path
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def executar(etapa):
    return subprocess.run([sys.executable, str(BASE / "ad.py"), etapa],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"),
                          text=True, encoding="utf8", errors="replace")


def iniciar():
    preparo = executar("iniciar")
    if preparo.returncode == 0 and any(l.startswith("SIMPLES.") for l in preparo.stdout.splitlines()):
        print("Aqui consigo fazer uma comparação simples com duas fotos, sem marcações. Quer usar essa opção?")
        return 2
    if preparo.returncode == 0 and "PRONTO. Modo completo disponível." in preparo.stdout.splitlines():
        print("Já abri as ferramentas. Vou testar a criação do vídeo.", flush=True)
        teste = executar("diagnostico")
        if teste.returncode == 0 and any(l.startswith("OK. Fontes, detector facial") for l in teste.stdout.splitlines()):
            print("Tudo pronto!")
            return 0
    print("Não consegui preparar o vídeo. Confira se o ZIP foi enviado inteiro e tente novamente.")
    return 1


if __name__ == "__main__":
    sys.exit(iniciar())
