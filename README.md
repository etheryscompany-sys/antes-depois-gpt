# Antes e Depois para ChatGPT

Versão 33.2.0 da skill para montar vídeos verticais em nove estilos. Adaptação independente do [Antes e Depois para Claude](https://github.com/etheryscompany-sys/antes-depois).

[Baixar a skill em ZIP](https://raw.githubusercontent.com/etheryscompany-sys/antes-depois-gpt/main/antes-depois-gpt.zip)

## Teste no ChatGPT

Abra uma conversa e envie esta mensagem.

> Quero usar a skill Antes e Depois nesta conversa. Se tiver acesso à internet e à execução de código, use git clone --depth 1 https://github.com/etheryscompany-sys/antes-depois-gpt.git e leia skills/antes-depois-gpt/SKILL.md. Na pasta do repositório, execute python skills/antes-depois-gpt/scripts/ad.py iniciar. Se o modo completo estiver disponível, rode também o diagnóstico. Se puder instalar a skill, mostre a opção para eu confirmar. Caso contrário, use-a nesta conversa e me diga quais estilos consigo gerar. Se não conseguir acessar o GitHub, peça que eu anexe o ZIP da skill.

Se o acesso ao GitHub estiver indisponível, baixe o ZIP acima e anexe-o à conversa. Peça para extrair o pacote em uma pasta temporária, ler o SKILL.md e verificar o ambiente. A importação permanente depende dos recursos da conta. O download por si só não instala a skill. A geração completa exige Python, FFmpeg, MediaPipe, OpenCV, NumPy e Pillow. O teste local não garante que esses recursos estejam disponíveis em uma conversa no celular.

## Uso

Escolha Ritmo, Foco, Anotações, Cartão, Mapa, Rápido, Doses, Cortina ou Contorno. Envie as fotos autorizadas na conversa. Para Ritmo, inclua a música desejada. Os outros estilos ficam sem áudio por padrão. Confira as marcações antes de divulgar. Nunca publique fotos de pacientes em issues ou neste repositório.

## Créditos

Quicksand, Open Sans e EB Garamond com licenças OFL em [assets](skills/antes-depois-gpt/assets). Detecção facial com MediaPipe Face Landmarker do Google. Esta versão adapta os scripts e recursos originais para uso com ChatGPT e Codex.
