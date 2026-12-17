"""Sincroniza um plano de fotos com o áudio já analisado por batidas.py."""
from bisect import bisect_left, insort
import math
import numpy as np
from comum import FPS
from duracao import remapear


def sincronizar(plano, musica):
    estilo = plano.get("estilo", "anotacoes")
    if not musica or estilo not in {"foco", "cartao", "anotacoes", "rapido", "doses", "mapa"}:
        return
    if "sincronia" in plano:
        return
    inicio = float(plano.get("musica_inicio") or 0)
    ev = plano["eventos"]
    fim = ev["fim"]
    ataques = [(t-inicio, f) for t,f in (musica.get("toques") or musica.get("ataques") or []) if f >= .52]
    batidas = [t-inicio for t in musica.get("batidas", [])]
    if not batidas or (not ataques and not musica.get("pulso")):
        return
    def impacto(t):
        candidatos = [(abs(x-t) - .02*f,x) for x,f in ataques if abs(x-t) <= .055]
        return min(candidatos)[1] if candidatos else t
    grade = [(impacto(t),0) for t in batidas]
    grade += [(x,.038) for x,f in ataques if f >= .66]
    grade += [((a+b)/2,.065) for a,b in zip(batidas,batidas[1:]) if .3 <= b-a <= .94]
    # Em músicas de aplicativo só há grade. O alinhamento depende do início usado na publicação.
    nos = [0.,fim]
    pontos = {0.:0.,fim:fim}
    alvos = {}
    def ancorar(t, prioridade):
        if isinstance(t,(float,int)) and 0 < t < fim:
            alvos[t] = min(prioridade,alvos.get(t,9))
    for key in ("corte","revelacao","primeira_fusao","primeiro_corte","doses","foco"):
        ancorar(ev.get(key),0)
    anterior = {}
    for seg in plano["segmentos"]:
        troca = any(anterior.get(k)!=seg.get(k) for k in ("estado","angulo"))
        ancorar(seg["ini"], 1 if troca or seg["tipo"] in ("fusao","dividida","cartao_div") else 3)
        anterior = seg
    for k in ("brilhos","anotacoes","marcas","rotulos","letreiros","regioes"):
        for item in plano.get(k,[]):
            ancorar(item.get("pico",item.get("chegada",item.get("ini"))),1 if k=="brilhos" else 2)
            ancorar(item.get("texto_em"),3)
            ancorar((item.get("dose") or {}).get("digitar_em"),3)
    registro = []
    for t,prioridade in sorted(alvos.items(),key=lambda it:(it[1],it[0])):
        i = bisect_left(nos,t)
        esq,dir = nos[i-1],nos[i]
        tempo = pontos[esq] + (pontos[dir]-pontos[esq])*(t-esq)/(dir-esq)
        # Preserve o intervalo de leitura, a ordem e o trecho imóvel de cada marcação.
        opcoes = [(abs(x-t)+c,x) for x,c in grade if abs(x-t) <= (.19 if prioridade<2 else .135)
                  and .73*(t-esq) <= x-pontos[esq] <= 1.27*(t-esq)
                  and .73*(dir-t) <= pontos[dir]-x <= 1.27*(dir-t)]
        if t==ev.get("corte") and plano.get("virada") is not None:
            alvo = float(plano["virada"])-inicio
            if abs(alvo-t)>.04:
                alvo=t
        elif opcoes:
            alvo=min(opcoes)[1]
        else:
            continue
        quadro = round(alvo*FPS)
        real = quadro/FPS
        if min(real-pontos[esq],pontos[dir]-real)<.025 or abs(real-tempo)>.24:
            continue
        # Uma batida próxima não deve encurtar a leitura nem sobrepor as animações.
        if real-pontos[esq] < .95*(t-esq) or pontos[dir]-real < .95*(dir-t):
            continue
        pontos[t] = math.floor(real*1000)/1000
        insort(nos,t)
        registro.append([round(t,3),round(inicio+alvo,4),quadro])
    if not registro:
        return
    novos = [pontos[x] for x in nos]
    def f(t):
        if t<=0 or t>=fim:
            return t
        return round(float(np.interp(t,nos,novos)),3)
    remapear(plano,f)
    plano["sincronia"] = {"fps":FPS,"inicio_da_faixa":inicio,"original_audio_quadro":sorted(registro)}

