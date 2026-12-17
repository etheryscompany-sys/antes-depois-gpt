# Estilo contorno

Uma frase em caixa no alto, as áreas desenhadas em branco tracejado e o depois em corte seco com a resposta. Cerca de 15 s.

## O que precisa
- **Todas as regiões que ela fez**, sem limite e sem dose. O Botox são pontinhos brancos na testa.
- As frases já vêm prontas: "Você não precisa de muito..." e "Você só precisa de ✨mim✨".

## Plano
```
plano <caso> --estilo contorno --areas olheira,terco_medio,mandibula --final "@perfil"
```
Opcionais: `--gancho "…"` e `--resposta "…"` (o ✨ vira uma estrelinha desenhada).

## Conferir na prévia
As linhas no lugar certo, a caixa sem cobrir as sobrancelhas e cada cena depois do corte. As linhas vão no primeiro ângulo (¾, frente, lado).

## Enquadramento e movimento

No Contorno, o antes se aproxima com suavidade e o depois recua. A câmera é calculada por par com a mesma escala no instante do corte. A aproximação é de até 15,5% no primeiro ângulo e até 10,5% nos seguintes, conforme as margens disponíveis. As linhas acompanham o movimento da foto e os textos ficam fixos. O movimento usa uma foto ou o quadro congelado do antes. Em clipes, confira também o movimento original do depois.

Confira os extremos de cada tomada na prévia. Veja os contornos durante a aproximação, especialmente os lábios, a ponta do queixo e a mandíbula perto dos controles da direita. Se precisar ajustar a câmera em _ad/plano.json, use os mesmos valores no fim do antes e no início do depois. Os pontos das marcações permanecem nas coordenadas do quadro preparado. O renderizador aplica a transformação uma única vez.

## Como é montado
1. **Antes:** a frase na caixa, no alto. As áreas se desenham uma a uma na batida, de cima para baixo, e ficam.
2. **Corte seco**, ~1,5 s depois da última linha: o depois no mesmo ângulo, com a resposta na caixa, por ~3,8 s. Se for vídeo, toca ao vivo.
3. **Outros ângulos:** antes (~1,9 s) e depois (~2,2 s) em cortes secos, sem texto. O @ entra nos 2 s finais.
