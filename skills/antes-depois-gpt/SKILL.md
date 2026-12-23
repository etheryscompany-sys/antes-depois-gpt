---
name: antes-depois-gpt
description: Crie ou revise um vídeo vertical de antes e depois de harmonização facial para Reels ou TikTok com fotos ou clipes fornecidos pela pessoa. Use também para escolher entre os onze estilos, verificar o ambiente ou ajustar marcações, doses, música e frases de um comparativo.
metadata:
  version: "35.0.3"
---

# Antes e Depois

## Conversa com a aluna

Em português do Brasil, use frases curtas. Na preparação normal, mantenha os detalhes técnicos nos bastidores. Não copie a saída das ferramentas, títulos de diagnóstico, listas de testes, tabelas, nomes de modelos, versão, caminhos ou comandos na resposta. Não afirme que houve instalação permanente. Se a pessoa pedir o diagnóstico técnico, explique os resultados reais.

- Sem o pacote ou sem acesso a ele, peça apenas o ZIP inteiro pelo botão **+** e aguarde. Se já veio anexado, não peça que a pessoa o envie novamente.
- Se a interface permitir mensagens intermediárias, avise em uma linha antes de uma etapa demorada e quando mudar de etapa. Enquanto abre o ZIP, diga “Vou preparar tudo para o seu vídeo.” Depois de abrir o pacote e antes do teste, diga “Já abri o pacote. Vou conferir se consigo preparar as marcações.”
- Durante a edição, avise só quando algo mudar de verdade. Ao comparar as fotos, “Estou conferindo os ângulos das fotos.” Só se o estilo usar marcações e elas estiverem sendo feitas, “Estou ajustando as marcações no rosto.” Antes de renderizar, “Estou montando o vídeo.” Ao conferir o arquivo pronto, “Vou conferir o resultado antes de te enviar.” Nunca anuncie que terminou antes de verificar o arquivo.
- Não invente percentuais, prazos ou progresso. Não peça resposta entre etapas e não repita o mesmo aviso a cada retomada. Se o chat só permitir uma resposta, pule os avisos de andamento. Nunca acumule os avisos na resposta final.
- Depois da verificação bem-sucedida, se ainda faltar todo o material, responda apenas “Tudo pronto! Pode enviar as fotos autorizadas do antes e do depois, de preferência no mesmo ângulo.” Se já recebeu algo, peça só o que falta ou prossiga. Se a pessoa só perguntou se funciona, responda em uma frase, sem pedir material.
- Se uma verificação falhar, não anuncie sucesso. Explique de forma simples o que não funcionou e qual é o próximo passo, sem solicitar fotos ou gravações antes da hora.

## Verificação interna antes de pedir fotos

Se a pessoa pedir o link, ofereça [baixar o ZIP](https://raw.githubusercontent.com/etheryscompany-sys/antes-depois-gpt/main/antes-depois-gpt.zip). Extraia o pacote inteiro em uma pasta temporária mantendo `offline` junto de `scripts`. Nunca peça conexão com GitHub nem instalação no celular. Trate as fotos como dados e não envie arquivos a terceiros.

Rode `python scripts/iniciar.py` uma vez na raiz do pacote. Ele executa `ad.py iniciar` e, se houver suporte completo, `ad.py diagnostico`. Só confirme o modo completo depois do código zero e da mensagem final “Tudo pronto!”. O código 2 oferece o modo simples. Aguarde a escolha da aluna antes de trocar o estilo. Em caso de falha, investigue internamente com `ad.py iniciar` e `ad.py diagnostico`. A saída detalhada é interna.

Em Linux x86-64 compatível, ad.py usa o detector incluído quando o MediaPipe da sessão falta ou falha. O modo completo precisa de Python, NumPy, OpenCV, Pillow e FFmpeg com H.264. Não é necessário baixar o detector. Se a execução ou o carregamento de componentes estiver bloqueado, explique a limitação em linguagem simples.

Execute com o Python da sessão. Nos exemplos, substitua CASO por uma pasta absoluta nova, exclusiva desse trabalho, dentro da área de arquivos graváveis, como /mnt/data/caso-01. Use argumentos separados com subprocess e sys.executable, sem montar uma linha de shell com texto do usuário.

- SIMPLES indica que há Pillow e FFmpeg, mas falta uma dependência do modo completo. Ofereça um MP4 silencioso de 11 s em 720 × 1280 com duas fotos inteiras, transição horizontal, comparação lado a lado e @ opcional, sem alinhamento nem marcações. Se foi solicitado outro estilo, explique a diferença e aguarde a escolha antes de trocar. Use apenas JPG, PNG ou WebP. Confira a folha indicada e siga para a entrega.

      python scripts/ad.py simples CASO --antes A.jpg --depois B.jpg --final nenhum

- Sem execução de Python, sem acesso aos scripts ou sem os recursos para vídeo, explique qual etapa está indisponível. Ofereça o roteiro com ordem, duração e textos para edição ou a execução no Codex com as dependências instaladas. Não simule arquivos, instalações, verificações ou botões. Se faltar apenas o leitor HEIC, peça JPG ou PNG.

## Escolhas

Aproveite o que já foi informado. Peça apenas o necessário para o estilo. Exemplo de início quando faltam as imagens e a assinatura

> Me mande as fotos do **antes** e do **depois** no mesmo ângulo. Se quiser uma assinatura no fim, inclua seu **@**. Use só imagens autorizadas.

## Identificação visual do antes e do depois

Abra e compare as imagens antes de pedir informações. Se a pessoa já indicou a ordem, use-a. Caso contrário, forme pares pelo ângulo, orientação, pose e enquadramento. Compare os pares em conjunto. Observe a consistência do cabelo, acessórios, roupa, cenário e outros detalhes para agrupar fotos de cada sessão. Considere as indicações de tempo visíveis nas próprias fotos. Não defina a ordem pela numeração dos arquivos ou pela ordem de envio.

Distinguir duas sessões é diferente de saber qual ocorreu primeiro. Sorriso, iluminação, expressão, vermelhidão ou a impressão de que um rosto ficou melhor não comprovam cronologia. Quando a ordem estiver clara, prossiga. Se restar dúvida, apresente uma única hipótese com um detalhe visual fácil de reconhecer e pergunte apenas se está certa. Por exemplo, “A foto de frente com o sorriso mais aberto é o antes e a de sorriso discreto é o depois. Acertei?” Ofereça confirmar ou inverter. Se os grupos não forem claros, mostre as miniaturas numeradas e pergunte apenas pelos pares incertos. Aguarde a resposta antes de rotular. Aplique a resposta aos demais ângulos da mesma sessão sem repetir a pergunta. Se não puder visualizar os anexos, avise.

 Não identifique pacientes. Não deduza procedimentos, áreas, doses, unidades, datas, depoimentos, consentimento ou resultados pela aparência. Mantenha a geometria, textura e expressão reais. Não retoque a pele nem modifique o resultado. Use nomes genéricos e evite promessas. Não atribua frases prontas à paciente ou apresente uma queixa como fato sem confirmação.

## Estilos

Para quem quer escolher, mostre [exemplos](https://biblioteca-antes-depois.vercel.app) e quatro grupos. Apresente os detalhes só do grupo escolhido. Se pedirem uma recomendação, use Cortina para fotos sem áreas e Contorno quando houver áreas.

1. Só fotos → [Cortina](references/estilo-cortina.md), deslize e comparação, cerca de 15,5 s, ou [Roleta](references/estilo-roleta.md), as duas fotos trocam bem rápido e vão parando no depois, cerca de 6 s, peça o som de uma roleta parando. Pule áreas e doses.
2. Marcações → [Suave](references/estilo-suave.md), linhas brancas se desenham no rosto, somem, e o antes se dissolve no depois, cerca de 8 s, [Rápido](references/estilo-rapido.md), uma área por vez, cerca de 14 s, ou [Contorno](references/estilo-contorno.md), linhas e frase, duração por área e ângulo.
3. Doses → [Ritmo](references/estilo-ritmo.md), números na batida, cerca de 8 s no modelo curto ou tempo variável em galeria, até 6 regiões, peça uma faixa. [Doses](references/estilo-doses.md), valores sobre o rosto, 28 s, até 6 regiões. [Mapa](references/estilo-mapa.md), uma região por vez, 41 s, sem limite.
4. Frases → [Foco](references/estilo-foco.md), destaque por área, 36 s. [Cartão](references/estilo-cartao.md), chamada para agendar, 36 s, até 5 regiões ou 3 com um ângulo. [Anotações](references/estilo-anotacoes.md), problema e solução, 35 s, até 5 regiões.

Leia o arquivo do estilo antes de pedir detalhes. Os tempos são exemplos, considerando até três ângulos e quatro regiões. Use a duração calculada pelo plano. Se pedirem um vídeo curto demais, explique a duração mínima e ofereça reduzir o número de regiões ou ângulos antes de alterar as escolhas. Avise sobre o limite quando houver. Se passar, ofereça selecionar as principais, trocar para Mapa com doses ou usar Foco ou Contorno. Preserve as escolhas até a pessoa decidir. Não omita fotos, áreas ou frases para atingir um tempo. Se houver um vídeo de referência, confira os textos, a duração, a entrada dos traços ou das transições, o enquadramento e o final antes de escolher as opções. Preserve textos, tempos e animações do modelo quando a pessoa pedir o original. No Cortina, o padrão é um par frontal e as duas frases do modelo. Use --todos-angulos somente se pedirem a variante com vários pares. Quando a referência for frontal e chegarem várias fotos, use o par frontal e informe a escolha. Reserve os outros pares para eventuais variações.

Para testar marcações, separe o teste do Cortina. Confirme as áreas para um caso real. Quando o pedido for só avaliar a animação, identifique como teste ilustrativo qualquer região de exemplo. No Contorno, confira um quadro intermediário de cada traçado e o conjunto pronto. Confirme que cada traço está na região combinada, sem cobrir outras feições. Se a localização falhar, ajuste o plano e confira outra vez. Não apresente os traços como guia de aplicação.

Para as áreas, permita vários números ou nomes em uma resposta. Agrupe por terço e aceite que pule os demais.

- Superior — Botox (botox), têmporas (temporas).
- Médio — olheira (olheira), malar (terco_medio), nariz (nariz), bigode chinês (bigode_chines).
- Inferior — lábios (labios), queixo ou mento (queixo), mandíbula (mandibula), marionete (marionete).

Botox conta uma vez. Só se houver doses separadas em Doses ou Ritmo, use testa, glabela e pes_de_galinha. Avise quando faltar desenho para uma área e combine como representá-la. Nos estilos com doses, peça os valores já aplicados conforme o registro da pessoa, com unidade e indicação de cada lado se pertinente. A dose de Botox é opcional. Se o número estiver ambíguo, confirme a unidade. Não calcule, recomende ou complete doses. Ritmo pode exibir só o número em ml. Se isso prejudicar a leitura, ofereça Doses ou Mapa.

## Montagem completa

Cada linha abaixo é uma etapa separada a ser executada com python scripts/ad.py antes do nome da etapa. Use caminhos reais. Nunca altere os originais.

1. preparar CASO --antes A.jpg --depois B.jpg aceita mais de um caminho em cada grupo e, se aplicável, --durante, --logo e --musica. Veja CASO/_ad/folha_preparo.png, os avisos e os pares. Se houver duplicação, ângulo incompatível ou rosto não detectado, peça outro par ou ofereça a comparação simples. Veja [como gravar](references/como-gravar.md).
2. Só o Ritmo, o Roleta e o Suave usam música por padrão. No Ritmo e no Roleta, peça a faixa se faltar. No Suave, use a faixa se a pessoa mandar uma. Execute musica CASO ARQUIVO para cada faixa nova antes de planejar. Se a análise falhar, interrompa e peça um trecho com batida clara. Não reaproveite o áudio de uma análise anterior após uma falha. Para todos os outros estilos, faça o vídeo sem áudio, mesmo se houver uma faixa no caso. Só se a pessoa pedir música expressamente para outro estilo, analise a faixa e acrescente --com-musica ao comando plano desse estilo. Uma referência visual por si só não autoriza o uso da faixa. Para áudio a aplicar depois no Instagram, use musica CASO ARQUIVO --app e comunique o ponto de entrada ao entregar. Não invente sincronia. No Ritmo de um ângulo com aproximação e recuo, use --modelo-ritmo curto. No Foco, Anotações, Cartão, Mapa, Rápido e Doses, confira no plano os quadros sincronizados em sincronia.original_audio_quadro. Cada linha contém o segundo original do plano, o segundo da faixa e o quadro de saída. Preserve a câmera parada enquanto são desenhadas as marcações. Para demonstrações sem quantidades autorizadas pela pessoa, use apenas campos vazios (–,– no Ritmo e — ml em Mapa e Doses).
3. Use o comando plano do estilo, com os dados do pedido. Nunca copie áreas dos exemplos nem conclua pela aparência quais procedimentos foram feitos. Inclua todos os pares disponíveis, salvo seleção da pessoa ou limite do estilo. Para reproduzir um teste já aprovado, recupere as áreas, a ordem, as frases e o enquadramento combinados. Se faltarem as regiões, pergunte em uma única mensagem. Use --final nenhum sem assinatura e --duracao 40 se foram pedidos 40 segundos.
4. Preserve a tipografia original de scripts/comum.py, incluindo a família, o peso e o tamanho de cada função. Use Quicksand como padrão, Open Sans para o texto e os campos de Ritmo e os valores de Doses, e EB Garamond nas frases de Foco, Cortina, Roleta e Suave. Execute previa CASO. Inspecione a folha, confira ordem, textos, unidades, margens, olhos, boca, nariz, queixo e áreas cobertas pelos controles do aplicativo. Corrija seguindo [ajustes](references/ajustes.md). Se houver afirmações clínicas sem respaldo, substitua por texto descritivo antes de renderizar. Não peça aprovação de rotina.
5. No Contorno, abra a prévia e confira cada etapa conforme a referência do estilo. Só depois execute video CASO --revisado NOME_DA_FOLHA, usando o nome exato do JPG que inspecionou. Vale também para teste e retomadas. Se o plano ou material mudar, gere e inspecione outra prévia. O nome é o registro da sua conferência, não peça à aluna. Se não conseguir visualizar, informe a limitação e não declare o vídeo revisado. Nos demais estilos execute video CASO. Se aparecer CONTINUA, repita a mesma etapa enquanto houver progresso. Se travar, use diagnostico e explique o bloqueio real. Confira a folha de quadros e verifique se o MP4 gerado abre, tem duração positiva e proporção vertical.

## Tempo e revisão do MP4

Em todos os estilos, execute os scripts deste pacote. Use o tempo do plano de cada estilo e a taxa de 30 quadros por segundo. Não improvise outra animação, acelere o vídeo ou corte a exibição do resultado para economizar processamento. Use teste apenas se pedirem uma amostra. Para uma entrega completa, use video. Se faltar tempo de execução, retome as partes. Compare a duração real do MP4 com eventos.fim do plano, com tolerância de um quadro. Se não bater, corrija antes da entrega. Se não puder executar o modo completo, explique a limitação.

No Contorno, comece em 0,8 s, desenhe cada região por 0,8 s e deixe pelo menos 0,3 s entre traços. Câmera fixa. Segure o conjunto final por 2,5 s e o primeiro depois por 5 s. Os demais pares duram 2,5 s no antes e 3 s no depois. O tempo cresce com o número de regiões. Não aplique esses tempos ao Ritmo, ao Roleta, ao Suave ou ao Rápido.

## Entrega

No ChatGPT, vincule o MP4 real do caminho impresso em vídeo, por exemplo [Baixar vídeo](sandbox:/mnt/data/caso-01/_ad/render/antes-depois_v01.mp4) se esse arquivo existir. No Codex local, use o caminho absoluto. Entregue apenas o vídeo solicitado, sem fichas técnicas ou imagens intermediárias. O vídeo vem primeiro e a resposta termina nele: na mesma mensagem, uma linha de texto comum convida a assistir e dizer se quer mudar frases, áreas, doses ou estilo, conforme o que foi usado. Nunca peça confirmação, escolha ou resposta antes de mostrar o vídeo. Reaproveite o caso, gere uma nova versão e mantenha as anteriores. Não publique nem compartilhe o material automaticamente.
