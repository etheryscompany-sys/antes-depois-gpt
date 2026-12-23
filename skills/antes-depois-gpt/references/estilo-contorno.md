# Estilo contorno

Uma frase em caixa no alto, as áreas desenhadas em branco tracejado e o depois em corte seco com a resposta. A duração varia com as áreas e os ângulos.

## O que precisa
- **Todas as regiões que ela fez**, sem limite e sem dose. O Botox são pontinhos brancos na testa.
- As frases já vêm prontas: "Você não precisa de muito..." e "Você só precisa de ✨mim✨".

## Plano
```
plano <caso> --estilo contorno --areas <regiões_confirmadas_separadas_por_vírgulas> --final <assinatura_ou_nenhum>
```
Opcionais: `--gancho "…"` e `--resposta "…"` (o ✨ vira uma estrelinha desenhada).

## Conferir na prévia
Confira os pares preparados contra os anexos. Não reduza três ângulos a uma frente por conveniência. Confira se todas as regiões combinadas aparecem e se nenhuma extra foi incluída. Abra a folha produzida por previa. Inspecione o rosto limpo, o meio de cada traço, o conjunto pronto e todos os cortes. Verifique as linhas no lugar certo, a caixa sem cobrir as sobrancelhas e cada cena depois do corte. As linhas vão no primeiro ângulo (¾, frente, lado).

Depois da inspeção, use video <caso> --revisado <nome_do_jpg_conferido>. Use o mesmo argumento em teste. O script verifica a correspondência da folha com os arquivos e o plano, a câmera e os tempos mínimos. A verificação automática não avalia a anatomia nem substitui a inspeção visual.

## Enquadramento e tempo

Mantenha a câmera fixa no par. Use o mesmo enquadramento no antes e no depois. Confira a caixa, os lábios, o queixo e a margem direita. O primeiro antes fica congelado mesmo quando veio de um clipe.

1. Mostre o antes por 0,8 s antes da primeira linha.
2. Desenhe uma região durante 0,8 s. Aguarde pelo menos 0,3 s antes de iniciar a próxima. Mantenha os traços anteriores visíveis.
3. Deixe o conjunto completo por pelo menos 2,5 s depois que o último traço terminar.
4. Corte para o depois no mesmo ângulo e segure por pelo menos 5 s.
5. Em cada outro ângulo, mostre o antes por 2,5 s e o depois por 3 s, sem a caixa. Se houver assinatura, ela entra nos 2 s finais.

Sem música, com quatro áreas, o último traço termina em 4,9 s e o depois entra em 7,4 s. O vídeo dura 12,4 s com um par, 17,9 s com dois e 23,4 s com três. Aumente o tempo total conforme o número de áreas, mesmo quando o processamento for feito em partes. Se a duração pedida for insuficiente, avise e ofereça reduzir o número de ângulos ou de regiões. Preserve a escolha da pessoa até ela confirmar.
