"""Estilo "contorno" (~13–18 s): frase em caixa escura no alto ("Você não precisa de muito...") sobre o
antes, as áreas tratadas se desenhando uma a uma em branco tracejado e ficando na tela → corte seco na
batida para o depois com a resposta ("Você só precisa de ✨mim✨") → os outros ângulos, antes e depois,
em cortes secos sem texto. Só o @ da clínica no fim, se configurado.

Medido num quarto vídeo de referência (02/12/2026). Chamado pelo plano.py com --estilo contorno.
As linhas usam a mesma anatomia dos estilos mapa e rapido.
"""
import numpy as np

import alvo
import botox
from comum import FONTES, H, W, fonte
from mapa import APELIDOS_MAPA, geometria_regiao, lado_frente, limites_da_foto

GANCHO_PADRAO = "Você não precisa de muito..."
RESPOSTA_PADRAO = "Você só precisa de ✨mim✨"
ESTRELA = "✨"
# de cima para baixo, como na referência (olheira, malar, nariz, lábios, queixo, mandíbula)
ORDEM = ["botox", "temporas", "olheira", "terco_medio", "nariz", "bigode_chines", "labios", "marionete", "queixo", "mandibula"]
CENTRAIS = {"queixo", "labios", "nariz"}  # uma vez só, mesmo de frente
CONTORNO_FECHADO = {"terco_medio", "temporas"}  # o desenho é o contorno da área inteira
BRANCO = (255, 255, 255)


def linhas_area(area, P, lado, fx, u, frontal):
    """Linhas tracejadas brancas da área (sem setas), nos dois lados se o rosto está de frente."""
    if area == botox.AREA:
        return botox.itens(P, u, BRANCO)
    lados = [(lado, fx)]
    if frontal and area not in CENTRAIS:
        lados.append(("L" if lado == "R" else "R", -fx))
    out = []
    for ld, f_ in lados:
        if area == "terco_medio":
            tri = [list(map(float, q)) for q in alvo.malar(P, ld, u)]
            out.append({"pontos": tri, "fechado": True, "suave": False})
            continue
        if area == "queixo":  # só a borda do queixo, por fora do rosto
            pts = [list(map(float, q)) for q in alvo.queixo(P, ld, f_, u, frontal)]
            out.append({"pontos": pts, "fechado": False, "suave": True})
            continue
        g = geometria_regiao(area, P, ld, f_, u, frontal and area == "mandibula")  # sempre a linha do lado pedido
        if area in CONTORNO_FECHADO and g["preenchimentos"]:
            out += [{"pontos": [list(map(float, q)) for q in pl], "fechado": True, "suave": False} for pl in g["preenchimentos"]]
        else:
            out += [{"pontos": [list(map(float, q)) for q in c["pontos"]], "fechado": c.get("fechado", False),
                     "suave": True} for c in g["contornos"]]
    for it in out:
        it.update(cor=BRANCO, larg=3.4, traco=15.0, vao=10.0, redondo=True)  # fino e delicado
    return out


def longe_do(pts, forma, folga):
    """A linha sem a ponta que encosta na forma (os pontos vêm de fora para dentro do rosto)."""
    dens = np.vstack([np.linspace(a, b, 6)[:-1] for a, b in zip(np.array(pts[:-1]), np.array(pts[1:]))] + [np.array(pts[-1:])])
    perto = [np.linalg.norm(np.array(forma) - q, axis=1).min() < folga for q in dens]
    corte = max((i + 1 for i, x in enumerate(perto) if x), default=0)
    return [list(map(float, q)) for q in dens[corte:]] if len(dens) - corte > 6 else pts


def medir(linha, f, tam):
    partes = linha.split(ESTRELA)
    return sum(f.getlength(p) for p in partes) + 0.95 * tam * (len(partes) - 1)


def quebrar_legenda(texto, larg_max):
    f, tam = fonte("legenda"), FONTES["legenda"][1]
    linhas, atual = [], ""
    for p in texto.upper().split():
        teste = (atual + " " + p).strip()
        if medir(teste, f, tam) <= larg_max or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    return linhas + ([atual] if atual else [])


def topo_legenda(P, u, n_linhas):
    """A caixa fica no alto (~15% da altura), acima das sobrancelhas; nunca dentro da faixa do topo do Reels."""
    alt = FONTES["legenda"][1] * (1.22 * n_linhas + 0.56)
    topo = H * 0.145
    if P is not None:
        sobrancelha = min(P[105, 1], P[334, 1])
        topo = min(topo, sobrancelha - 0.6 * u - alt)
    return round(float(max(H * 0.095, topo)), 1)


def cameras_par(info, ang, principal, marcas):
    """Escolhe o mesmo recorte por par e usa a interseção das áreas fotográficas disponíveis."""
    estados = ("antes", "depois")
    parado = [W / 2, H / 2, 1.0]
    if any(info.get("pontos_" + est) is None for est in estados):
        return parado, parado
    pts = np.array([info["pontos_" + est] for est in estados], float)
    bordas = np.array([limites_da_foto(info[est]) for est in estados])
    x0, y0 = bordas[:, :2].max(0)
    x1, y1 = bordas[:, 2:].min(0)
    if x1 <= x0 or y1 <= y0:
        return parado, parado
    olho_y = pts[:, [33, 133, 263, 362], 1].mean()
    queixo_y = pts[:, 152, 1].mean()
    alvo_x = (pts[:, :, 0].min() + pts[:, :, 0].max()) / 2
    # Folga para olhar na direção do nariz, respeitando os limites das fotos.
    direcao = np.sign(pts[:, 1, 0].mean() - alvo_x) if ang != "frente" else 0
    alvos = pts[:, :, :2].reshape(-1, 2)
    linhas = [p for m in marcas for it in m["itens"] for p in it["pontos"]]
    if linhas:
        alvos = np.vstack([alvos, linhas])
    esquerda, topo = alvos.min(0)
    direita, base = alvos.max(0)
    # Use a geometria dos dois rostos, inclusive nas fotos quase de perfil.
    distancia = max(1., queixo_y - olho_y)
    minimo = max(W / (x1 - x0), H / (y1 - y0))
    teto = min((W * 0.86) / max(1., direita - esquerda),
               (H * 0.55) / max(1., base - topo), 1.20)
    aberto = max(minimo, min(teto, 1.055, H * 0.285 / distancia))
    fechado = max(aberto, min(teto, aberto * (1.155 if principal else 1.105)))

    def posicao(z, linha):
        # O limite da foto tem precedência caso o material já tenha vindo cortado.
        def ajustar(centro, a, b, inicio, fim, tamanho, margem):
            raio = tamanho / (2 * z)
            livre = raio * (1 - 2 * margem)
            sugerido = np.clip(centro, fim - livre, inicio + livre)
            return float(np.clip(sugerido, a + raio, b - raio))
        centro_x = alvo_x + direcao * 0.045 * W / z
        if linhas:
            # Reserve a faixa de botões do Reels à direita durante todo o zoom.
            centro_x = max(centro_x, max(p[0] for p in linhas) - 0.375 * W / z)
        cx = ajustar(centro_x, x0, x1, esquerda, direita, W, 0.07)
        cy = ajustar(olho_y + (0.5 - linha) * H / z, y0, y1, topo, base, H, 0.13)
        return [round(cx, 3), round(cy, 3), round(float(z), 6)]

    return posicao(aberto, 0.36), posicao(fechado, 0.341)


def montar(estado, a, cfg):
    from plano import encaixe
    angs = estado["ordem_angulos"]
    A = angs[0]  # perfil ¾ > frente > lado
    PA = estado["angulos"][A]["pontos_antes"]
    if PA is None:
        raise SystemExit(f"Sem pontos do rosto em {A}: o estilo contorno precisa deles.")
    PA = np.array(PA)
    PD = estado["angulos"][A]["pontos_depois"]
    PD = np.array(PD) if PD is not None else PA
    lado, fx, frontal, u = lado_frente(PA)
    snap, apos, volta = encaixe(estado)
    r2 = lambda x: round(float(x), 2)
    ident = [W / 2, H / 2, 1.0]
    areas = [APELIDOS_MAPA.get(x.strip().lower(), x.strip().lower().replace(" ", "_")) for x in a.areas.split(",") if x.strip()]
    if not areas:
        raise SystemExit("Informe ao menos uma área.")
    areas = sorted(botox.juntar(areas), key=lambda x: ORDEM.index(x) if x in ORDEM else len(ORDEM))
    avisos = []  # sem limite: todas as regiões tratadas são desenhadas

    seg, marcas = [], []

    def trecho(ang, est, ini, fim):
        info = estado["angulos"][ang][est]
        if info.get("tipo") == "video":  # depois em vídeo toca ao vivo (como na referência)
            seg.append({"tipo": "video", "angulo": ang, "estado": est, "ini": r2(ini), "fim": r2(fim),
                        "camera": {"de": ident, "para": ident}, "src0": r2(-ini)})
        else:
            seg.append({"tipo": "foto", "angulo": ang, "estado": est, "ini": r2(ini), "fim": r2(fim),
                        "camera": {"de": ident, "para": ident, "curva": "linear"}})

    # 1) antes com as linhas entrando uma a uma (0,45 s cada) e ficando
    t = 0.3
    for ar in areas:
        itens = linhas_area(ar, PA, lado, fx, u, frontal)
        if ar in ("olheira", "mandibula") and "terco_medio" in areas:  # a ponta de fora não encosta no triângulo do malar
            for it, ld in zip(itens, (lado, "L" if lado == "R" else "R")):
                it["pontos"] = longe_do(it["pontos"], alvo.malar(PA, ld, u), 0.2 * u)
        marcas.append({"ini": r2(t), "itens": itens, "area": ar, "crescer": 0.45})
        t = apos(t + 0.45, t + 0.95, t + 0.6)
    ultima = marcas[-1]["ini"] + 0.45
    corte = apos(ultima + 1.3, ultima + 2.0, ultima + 1.5)
    for m in marcas:
        m["fim"] = r2(corte)
    # o antes de vídeo fica parado no quadro do rosto (as linhas precisam do rosto quieto)
    seg.append({"tipo": "foto", "angulo": A, "estado": "antes", "ini": 0.0, "fim": r2(corte),
                "camera": {"de": ident, "para": ident, "curva": "linear"}})

    # 2) corte seco para o depois com a resposta
    fim_dep = apos(corte + 3.3, corte + 4.2, corte + 3.8)
    trecho(A, "depois", corte, fim_dep)
    t = fim_dep

    # 3) os outros ângulos: antes e depois em cortes secos na batida, sem texto
    for ang in angs[1:3]:
        f_ant = apos(t + 1.7, t + 2.3, t + 1.9)
        trecho(ang, "antes", t, f_ant)
        f_dep = apos(f_ant + 2.0, f_ant + 2.6, f_ant + 2.2)
        trecho(ang, "depois", f_ant, f_dep)
        t = f_dep
    fim = t

    # O corte antes/depois acontece durante a pausa na aproximação máxima.
    for ang in angs[:3]:
        aberto, fechado = cameras_par(estado["angulos"][ang], ang, ang == A,
                                       marcas if ang == A else [])
        for trecho_par in seg:
            if trecho_par["angulo"] != ang:
                continue
            antes = trecho_par["estado"] == "antes"
            de, para = (aberto, fechado) if antes else (fechado, aberto)
            trecho_par["camera"] = {"de": de, "para": para, "curva": "aproxima" if antes else "recua"}

    gancho = (a.gancho or GANCHO_PADRAO).strip()
    resposta = (a.resposta or RESPOSTA_PADRAO).strip()
    letreiros = []
    for texto, ini, fim_l, P in ((gancho, 0.0, corte, PA), (resposta, corte, fim_dep, PD)):
        linhas = quebrar_legenda(texto, W * 0.80)
        cx, cy, z = seg[0]["camera"]["para"]
        perto = P.copy()
        perto[:, 1] = (P[:, 1] - cy) * z + H / 2
        y = min(H * 0.125, topo_legenda(perto, u * z, len(linhas)))
        letreiros.append({"linhas": linhas, "papel": "legenda", "caixa": True, "fade": 0.0, "ini": r2(ini),
                          "fim": r2(fim_l), "centro_topo": [W / 2, y]})
    if len(letreiros[0]["linhas"]) > 2 or len(letreiros[1]["linhas"]) > 2:
        avisos.append("frase longa: passou de 2 linhas na caixa; encurte o --gancho ou a --resposta")

    return {"estilo": "contorno", "angulos": angs[:3], "marcas": marcas, "letreiros": letreiros, "segmentos": seg,
            "eventos": {"fim": r2(fim), "saida": r2(fim), "corte": r2(corte)}, "final": a.final,
            "musica_embutida": bool(estado.get("musica")) and estado["musica"].get("origem") != "app",
            "avisos": avisos, "areas": areas}
