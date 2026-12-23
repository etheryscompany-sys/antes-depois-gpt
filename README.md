# Antes e Depois para ChatGPT

Versão 35.0.2 da skill para montar vídeos verticais em onze estilos. Adaptação independente do [Antes e Depois para Claude](https://github.com/etheryscompany-sys/antes-depois).

[Baixar a skill em ZIP](https://raw.githubusercontent.com/etheryscompany-sys/antes-depois-gpt/main/antes-depois-gpt.zip)

## Uso pelo celular

1. Baixe o ZIP acima e mantenha o arquivo fechado.
2. Em uma conversa do ChatGPT com execução de Python, toque em **+** e anexe o ZIP da pasta Downloads. No iPhone, use o app Arquivos.
3. Envie a mensagem abaixo. Aguarde o diagnóstico antes de enviar fotos.

> Quero usar a skill Antes e Depois nesta conversa. Se o ZIP ainda não estiver anexado, peça que eu toque em +, escolha Arquivos e anexe antes-depois-gpt.zip da pasta Downloads. Aguarde o arquivo. Com o ZIP anexado, extraia em uma pasta temporária, leia antes-depois-gpt/SKILL.md e, dentro da pasta antes-depois-gpt, execute python scripts/ad.py iniciar. Se aparecer PRONTO, execute python scripts/ad.py diagnostico. Use o detector incluído quando necessário. Não tente baixar nada nem conectar ao GitHub. Antes de pedir as fotos, informe a versão e o modo realmente disponível.

A [análise de dados do ChatGPT](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt) não faz requisições externas pelo ambiente Python. Por isso, o arquivo chega como anexo. O uso pode valer só nesta conversa.

A partir da versão 35.0.1, o ZIP inclui o detector MediaPipe para Linux x86-64 compatível com glibc 2.28 ou superior e execução nativa. Consulte [os componentes e as licenças](skills/antes-depois-gpt/offline/LEIA-ME.md). O modo completo ainda precisa de NumPy, OpenCV, Pillow e FFmpeg com H.264 no ambiente de execução. Se o detector não abrir, o script verifica o modo simples e informa o que ficou disponível. Nenhum programa precisa ser instalado no celular.

## Tempo de leitura na versão 35

O vídeo reserva tempo para observar a última marcação e o resultado. A duração varia conforme as regiões, os ângulos e a música. A câmera fica parada durante os traçados. Se o tempo solicitado for insuficiente, o plano preserva a leitura e avisa quando for preciso reduzir o número de regiões ou ângulos.

| Estilo | Tempo para observar |
| --- | --- |
| Contorno | 2,5 s com o conjunto e 5 s para o depois principal |
| Cortina | 4,2 s para o depois e 4,5 s para a comparação frontal |
| Foco | 2,9 s de câmera parada por área |
| Anotações | 3,5 s com todos os textos e 4,5 s por resultado no modo completo |
| Rápido | 1 s por região e 3,8 s na tela dividida |
| Cartão | 1,35 s entre entradas e 4 s de comparação |
| Mapa | Pelo menos 3,7 s por região e 4 s no quadro final |
| Doses | 0,9 s entre grupos e 3,8 s desde a última entrada até o corte |
| Ritmo | Cadência baseada na música, com pausa para ver o conjunto e o resultado |
| Roleta | Trocas no som da roleta, parando no depois. Com uma faixa mais longa, o depois fica até 2,4 s |
| Suave | 0,8 s com todas as linhas e cerca de 3,6 s para o depois |

## Uso

Escolha Suave, Roleta, Ritmo, Foco, Anotações, Cartão, Mapa, Rápido, Doses, Cortina ou Contorno. Envie as fotos autorizadas na conversa. Para Ritmo e Roleta, inclua a música desejada. No Suave ela é opcional. Os outros estilos ficam sem áudio por padrão. Confira as marcações antes de divulgar. Nunca publique fotos de pacientes em issues ou neste repositório.

## Créditos

Quicksand, Open Sans e EB Garamond com licenças OFL em [assets](skills/antes-depois-gpt/assets). Detecção facial com MediaPipe Face Landmarker do Google. Esta versão adapta os scripts e recursos originais para uso com ChatGPT e Codex.

## Revisão do Contorno

A prévia mostra o rosto antes das linhas, cada traço em andamento, o conjunto completo e os pares de imagens. O ChatGPT deve conferir visualmente as regiões combinadas e indicar a prévia atual ao exportar. O programa verifica se ela corresponde ao plano e aos arquivos, além dos tempos mínimos e da câmera fixa. Essas verificações não certificam a localização anatômica. Confira o resultado antes de publicar.
