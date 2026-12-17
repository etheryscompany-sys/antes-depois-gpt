# Ritmo

O antes fica parado com a frase no alto. Cada campo entra de uma vez, sem fade, na região escolhida. Todos somem juntos e a troca para o depois acontece na virada da música. Use uma faixa enviada pela pessoa ou o áudio do vídeo de referência dela. Não use imagens da referência no vídeo final. Sem áudio, peça a faixa antes de gerar. Se a pessoa pedir uma simulação sem som, explique que a cadência será simulada. Reanalise toda música nova. Se o pulso for incerto, peça um trecho mais claro ou o instante da virada. Nunca prometa precisão para qualquer gravação. Mantenha Open Sans 600 para a frase e os campos, como em scripts/comum.py.

## Escolha da montagem

- Com uma música nova, o modo automático mantém o modelo curto de um ângulo ainda que a faixa seja longa. Nesse caso, procura uma virada e seleciona um trecho em torno dela. Se a duração de vídeo solicitada for superior a 10 s, o modo automático usa a galeria. Para reproduzir a referência de um único ângulo, escolha `--modelo-ritmo curto` mesmo com uma faixa longa. Use `--modelo-ritmo galeria` quando a pessoa quiser o depois em vários ângulos.
- No modelo curto, prefira o par em três quartos e conserve a ordem das regiões informada. O resultado permanece imóvel após o corte, aproxima até 8,5%, recua e estabiliza. A referência de 8,1 s mostra seis entradas, uma pausa sem campos e uma única troca de foto. O programa ajusta as entradas, o corte e as mudanças de zoom ao áudio de cada caso. Não transfira os segundos de uma música para outra.
- Na galeria, o depois de cada ângulo aproxima lentamente. A música corre sem emendas. Se uma foto ficar de fora por falta de tempo, avise e ofereça usar uma faixa mais longa.
- Para fixar o início do refrão em segundos da música original, use `--virada 14.4`, por exemplo. Para ajustar a duração, use `--duracao 9`. Se o trecho for curto demais para ler os campos, escolha menos regiões com a pessoa ou peça mais música.

## Execução

Rode `musica CASO ARQUIVO` antes de planejar. Use `--app` se a música será adicionada ao publicar. O caso guarda o início da faixa. Confirme esse ponto na entrega se a música for externa.

Exemplo para um teste visual sem quantidades, apenas quando solicitado

    plano CASO --estilo ritmo --modelo-ritmo curto --areas nariz,labios,mandibula,queixo,linha_mandibular,terco_medio --doses "nariz=–,–;labios=–,–;mandibula=–,–;queixo=–,–;linha_mandibular=–,–;terco_medio=–,–" --final nenhum

Use até seis regiões. Em um caso real, só indique as regiões e quantidades confirmadas. O campo de ml mostra apenas o número. Use `--gancho "Primeira linha|segunda linha"` para trocar a frase. Em `linha_mandibular`, a âncora fica no trecho entre o ângulo e o queixo. A área `mandibula` indica o ângulo.

## Revisão

Veja o quadro com todos os campos, o último antes e o primeiro depois. Confira se a frase está acima das sobrancelhas, se as regiões estão corretas e se nenhum texto se sobrepõe. Compare o instante da troca visual, somado ao início da faixa, com o ataque da virada. Para o corte seco, procure uma diferença de até um quadro. Escute a sequência completa quando houver reprodução disponível. Se a batida escolhida soar errada, use a virada em segundos e gere outra prévia.

Na versão curta, use os ataques e as subdivisões da faixa. Reserve cerca de meio segundo ou mais com todos os campos e pelo menos 3,1 s para observar o depois. Na galeria, mantenha mais tempo em cada ângulo. Avise se algum ângulo não couber. Se a leitura ficar comprometida, peça um trecho mais longo. Não acelere a música.
