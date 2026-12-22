"""Estilo "suave" (~8 s): as linhas brancas se desenham no antes, uma a cada batida, de baixo para cima, somem juntas, e
o antes se dissolve no depois na entrada da música, com o rosto no mesmo lugar. Uma frase curta embaixo do queixo começa
no antes e termina no depois.

Medido quadro a quadro num vídeo de referência (22/12/2026, 8,2 s, duas fotos de frente). Quase tudo é peça que já
existia: as linhas são as do estilo contorno, o rosto no mesmo lugar é do roleta, a entrada da música é do ritmo.
Chamado pelo plano.py com --estilo suave.
"""
import math

import numpy as np

import alvo
import botox
from comum import FONTES, FPS, H, W
from contorno import ORDEM, linhas_area, longe_do
from mapa import APELIDOS_MAPA, lado_frente, na_tela
from ritmo import Musica, deslocar, hora_do_depois, no_quadro
from roleta import cameras

FRASE = ["Linda ela já era.", "Só queria se ver…"]
RESPOSTA = ["Ainda mais bonita,", "sem deixar de ser ela!"]
FRASE_MEIO, FRASE_FIM = 0.777, 0.818  # entre o queixo e a legenda do Reels (fração da altura)
ROSTO, OLHOS = 0.42, 0.385  # o tamanho do rosto e a altura dos olhos na tela: cabe o cabelo, e a frase cai no peito
PULSO = 0.56          # a batida, sem música
PRIMEIRA = 0.45       # antes disso só o rosto e a frase
DESENHA, DESENHA_MANDIBULA = 0.65, 1.1  # quanto cada linha leva para se desenhar
OLHAR = 0.8           # todas as linhas na tela
SOME = 0.28           # as linhas somem juntas
LIMPO = 0.6           # do rosto limpo até o depois
FUSAO = (0.30, 0.20)  # a dissolução: começa antes da entrada da música e termina logo depois
RESULTADO, RESULTADO_MIN = 3.6, 2.2
ZOOM, ZOOM_MAX = 0.028, 1.10  # o resultado aproxima devagar, sem parar (o da referência)
TRACO = {"larg": 3.4, "traco": 3.4, "vao": 5.8, "redondo": True}  # risquinhos curtos e finos, medidos na referência


def entrada(m, natural, virada, n, passo):
    """(início da música, instante do depois): o momento alto marcado na faixa ou, sem ele, a batida em que a música
    volta com mais força perto do tempo natural."""
    if virada or m.get("pontos_altos"):
        return hora_do_depois(m, natural, virada)
    mus, en = Musica(m), m.get("energia") or []
    media = lambda a, b: float(np.mean(en[max(int(a * 10), 0):max(int(b * 10), 1)] or [0.0]))
    minimo = PRIMEIRA + passo * (n - 1) + DESENHA + SOME + LIMPO
    todas = sorted(set(mus.batidas) | set(mus.compassos))
    c = [t for t in todas if natural - 0.7 <= t <= natural + 1.3 and mus.dur - t >= RESULTADO_MIN] or \
        [t for t in todas if minimo <= t and mus.dur - t >= RESULTADO_MIN]
    if not c:
        raise SystemExit(f"a faixa tem só {m['duracao']:.0f} s: peça um trecho de {natural + RESULTADO:.0f} s ou mais "
                         "(ela nunca é cortada nem repetida).")
    return 0.0, max(c, key=lambda t: media(t, t + 0.5) - media(t - 1.0, t) + 0.5 * mus.forca(t) - 0.3 * abs(t - natural))


def montar(estado, a, cfg):
    angs = estado["ordem_angulos"]
    A = "frente" if "frente" in angs else angs[0]  # a referência é de frente
    ang = estado["angulos"][A]
    if ang["pontos_antes"] is None:
        raise SystemExit(f"Sem pontos do rosto em {A}: o estilo suave precisa deles.")
    avisos = []
    if A != "frente":
        avisos.append("sem foto de frente: funciona, mas este estilo rende mais com o rosto de frente")
    areas = [APELIDOS_MAPA.get(x.strip().lower(), x.strip().lower().replace(" ", "_")) for x in a.areas.split(",") if x.strip()]
    areas = sorted(botox.juntar(areas), key=lambda x: -ORDEM.index(x) if x in ORDEM else 1)  # de baixo para cima
    n = len(areas)

    # ---------- tempos ----------
    m = estado.get("musica")
    tem = bool(m and m.get("batidas"))
    pulso = float((m or {}).get("pulso") or PULSO) if tem else PULSO
    while pulso < 0.42:
        pulso *= 2
    while pulso > 0.85:
        pulso /= 2
    natural = max(3.6, PRIMEIRA + 0.17 + pulso * (n - 1) + DESENHA + OLHAR + SOME + LIMPO)
    pedido = None
    if getattr(a, "duracao", None):
        from duracao import segundos
        pedido = segundos(a.duracao)
        natural *= float(np.clip(pedido / (natural + RESULTADO), 0.85, 1.5))
    inicio, dela = 0.0, m
    if tem:
        inicio, corte = entrada(m, natural, getattr(a, "virada", None), n, pulso / 2)
        dela = deslocar(m, inicio) if inicio else m
        if m.get("origem") != "app" and dela["duracao"] - corte < RESULTADO_MIN:  # acaba logo: a faixa inteira
            inicio, dela = 0.0, m
            corte = entrada(dict(m, pontos_altos=[]), natural, None, n, pulso / 2)[1]
    else:
        corte = round(natural / pulso) * pulso
        grade = [round(x * pulso, 3) for x in range(200)]
        dela = {"batidas": grade, "toques": [[t, 1.0] for t in grade], "pulso": pulso, "duracao": 1e9}
        avisos.append("sem música: o ritmo é fixo. Este estilo rende mais com uma faixa que volta forte depois de uma pausa")
    mus = Musica(dela)
    dur = 1e9 if (m or {}).get("origem") == "app" else mus.dur
    fase = mus.grade(corte, corte + 2.0)[1] if tem else 0.0
    batida = lambda x: mus.fino(corte + fase - x * pulso, 0.05)  # x batidas antes do depois
    # as linhas somem uma batida antes do depois; elas entram desde a primeira batida, uma em cada
    somem = min(batida(1), corte - 0.45)
    cabem = int((corte - PRIMEIRA) / pulso + 0.02)
    entram = [batida(cabem - j) for j in range(n)]
    ultimo = somem - SOME - 0.35 - DESENHA
    if entram[-1] > ultimo:
        avisos.append("áreas demais para o tempo da música: as linhas entram mais depressa que a batida")
        entram = [entram[0] + (max(ultimo, entram[0]) - entram[0]) * j / max(n - 1, 1) for j in range(n)]
    if pedido:
        fim = min(max(pedido, corte + RESULTADO_MIN), dur)
    elif dur <= corte + RESULTADO + 1.6:  # a faixa acaba perto: ela toca inteira, até o fim
        fim = dur
    else:
        fim = mus.perto(corte + RESULTADO) + 0.2
    fim = math.floor(fim * FPS) / FPS
    funde, fundiu = no_quadro(corte - FUSAO[0]), no_quadro(corte + FUSAO[1])

    # ---------- as fotos: o antes parado, o depois aproximando devagar, os olhos no mesmo lugar ----------
    antes, depois = cameras(ang, ROSTO, OLHOS)
    vezes = min(1 + ZOOM * (fim - funde), ZOOM_MAX)
    perto = lambda t: [depois[0], depois[1], round(depois[2] * vezes ** ((t - funde) / (fim - funde)), 5)]
    seg = [{"tipo": "foto", "angulo": A, "estado": "antes", "ini": 0.0, "fim": funde,
            "camera": {"de": antes, "para": antes, "curva": "linear"}},
           {"tipo": "mistura", "angulo": A, "estado": "fusao", "ini": funde, "fim": fundiu,
            "de": {"angulo": A, "estado": "antes", "camera": antes}, "para": {"angulo": A, "estado": "depois"},
            "camera": {"de": perto(funde), "para": perto(fundiu), "curva": "linear"}},
           {"tipo": "foto", "angulo": A, "estado": "depois", "ini": fundiu, "fim": round(fim, 3),
            "camera": {"de": perto(fundiu), "para": perto(fim), "curva": "linear"}}]

    # ---------- as linhas, já no lugar da tela ----------
    P = np.array(ang["pontos_antes"], float)
    P[:, :2] = [na_tela(q, antes) for q in P[:, :2]]
    P[:, 2:3] *= antes[2]
    lado, fx, frontal, u = lado_frente(P)
    marcas = []
    for ar, t in zip(areas, entram):
        itens = linhas_area(ar, P, lado, fx, u, frontal)
        if ar in ("olheira", "mandibula") and "terco_medio" in areas:
            for it, ld in zip(itens, (lado, "L" if lado == "R" else "R")):
                it["pontos"] = longe_do(it["pontos"], alvo.malar(P, ld, u), 0.2 * u)
        for it in itens:
            if not it.get("bolinhas"):
                it.update(TRACO)
        marcas.append({"ini": no_quadro(t), "fim": no_quadro(somem), "sai": SOME, "itens": itens, "area": ar,
                       "crescer": DESENHA_MANDIBULA if ar == "mandibula" else DESENHA})

    # ---------- as duas frases ----------
    from render import largura_estreita, quebrar
    P2 = np.array(ang["pontos_depois"] if ang["pontos_depois"] is not None else ang["pontos_antes"], float)
    queixo = max(float(P[152, 1]), na_tela(P2[152, :2], perto(fim))[1])
    letreiros = []
    for texto, padrao, papel, ini, ate in ((a.gancho, FRASE, "frase_suave", 0.0, funde),
                                           (a.resposta, RESPOSTA, "resposta_suave", funde, round(fim, 3) + 1)):
        linhas = [x.strip() for x in (texto or "").split("|") if x.strip()] or list(padrao)
        if len(linhas) == 1:
            linhas = quebrar(linhas[0], papel, W * 0.72)
        alt = FONTES[papel][1] * 0.92 * len(linhas)
        topo = min(max(H * FRASE_MEIO - alt / 2, queixo + 0.012 * H), H * FRASE_FIM - alt)
        if len(linhas) > 2 or max(largura_estreita(x, papel) for x in linhas) > W * 0.80:
            avisos.append(f"frase longa ({' '.join(linhas)}): use duas linhas curtas (| quebra a linha)")
        if topo < queixo:
            avisos.append("a frase encosta no queixo: encurte")
        letreiros.append({"linhas": linhas, "papel": papel, "estreito": True, "ini": ini, "fim": ate, "fade": 0,
                          "centro_topo": [W / 2, round(topo, 1)]})

    plano = {"estilo": "suave", "angulos": [A], "segmentos": seg, "marcas": marcas, "letreiros": letreiros, "anotacoes": [],
             "eventos": {"fim": round(fim, 3), "saida": round(fim, 3), "corte": round(corte, 3), "funde": funde,
                         "somem": no_quadro(somem)},
             "final": a.final, "final_topo": round(H * 0.105, 1), "musica_inicio": round(inicio, 3),
             "musica_embutida": bool(m) and m.get("origem") != "app", "avisos": avisos, "areas": areas}
    plano["musica_saida"] = 0.08 if fim >= dur - 0.1 else 0.5  # a faixa inteira acaba sozinha
    if m:
        plano["virada"] = round(inicio + corte, 3)
    return plano
