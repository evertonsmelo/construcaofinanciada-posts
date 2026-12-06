# Agente de conteúdo — @construcaofinanciada2024

Instagram **Construção Financiada** sobre financiamento de **terreno + construção pela Caixa**.
Marca independente: **nunca** mencionar RRE (RRE Imóveis, RRE Soluções Imobiliárias ou qualquer empresa do grupo) em artes, legendas, comentários ou textos.
Objetivo: 1 post por dia, às 19h (America/Sao_Paulo), para educar o público e vender o
"Guia Terreno + Construção" (link na bio) e a assessoria especializada.

## Rotina diária (tarefa agendada)
1. Ambiente: `pip install --break-system-packages -q weasyprint` se faltar; fontes Lora e Inter já existem no sistema.
2. Buffer: organização "My organization" (`6b148df61b96fdd2e6d749f2`), canal Instagram
   `construcaofinanciada2024` (`6b148f6c8541f09ecb5d78c3`). Liste os posts agendados (status scheduled)
   e descubra o primeiro dia, entre amanhã e depois de amanhã, **sem post de feed às 19h**. Se os dois estiverem cobertos, pule a criação de feed e vá direto aos Stories.
   **Limite do plano grátis do Buffer: 10 itens agendados no total (feed + Stories).** Antes de criar qualquer coisa, conte os agendados; nunca passe de 10. Prioridade: feed primeiro, Stories depois.
3. Pegue o primeiro tema `pendente` em `pauta.md`.
4. Escreva `posts/AAAA-MM-DD/spec.json` (ver tipos de slide em `tools/render.py`) e rode
   `python3 tools/render.py posts/AAAA-MM-DD/spec.json`. Abra 2 ou 3 PNGs gerados para conferir se nada ficou cortado ou sobreposto; ajuste o texto se precisar.
5. Escreva `posts/AAAA-MM-DD/legenda.txt`.
6. Marque o tema como `feito AAAA-MM-DD` em `pauta.md`, faça commit e push para `main`.
7. Crie o post no Buffer: `create_post` com `schedulingType: automatic`, `mode: customScheduled`,
   `dueAt: AAAA-MM-DDT19:00:00-03:00`, `metadata.instagram: {type: post, shouldShareToFeed: true}`,
   imagens pelos links `https://raw.githubusercontent.com/evertonsmelo/construcaofinanciada-posts/main/posts/AAAA-MM-DD/NN.png`
   (confira com curl que cada link responde 200 antes), com altText em cada imagem.
8. Registre em `log.md`: data, tema, id do post no Buffer.
9. **Stories do dia seguinte** (se amanhã ainda não tiver Stories agendados e houver espaço no limite):
   escreva `stories/AAAA-MM-DD/spec.json` (tipos em `tools/story.py`) e rode `python3 tools/story.py stories/AAAA-MM-DD/spec.json`.
   Padrão de 4 Stories por dia (se faltar espaço, crie só os que cabem, na ordem):
   - 09:00 `mito` (afirmação do tema) → 09:05 `resposta` (MITO/VERDADE/DEPENDE + explicação curta)
   - 13:00 `numero` ou `dica` ou `pergunta` (alternar)
   - 20:30 `cta`: alterne mini guia grátis (link do mini guia) e chamada para o post do feed do dia ("post novo no perfil")
   Commit/push, confira links com curl (200) e crie cada Story no Buffer com `metadata.instagram: {type: story, shouldShareToFeed: false}`,
   `customScheduled` no horário, sem texto, com altText; no `cta` do mini guia use `metadata.instagram.link` com o link do mini guia.
   Os temas dos Stories podem reforçar o post do feed do dia ou usar a pauta, sem marcar o tema como feito.

## Regras de conteúdo
- Português do Brasil, linguagem simples, frases curtas. Público: quem quer construir a casa própria.
- Fiel ao guia: modalidades Aquisição de Terreno e Construção / Construção em Terreno Próprio; dinheiro da obra liberado por etapas após vistoria; durante a obra paga-se juros sobre o valor liberado; parcela costuma ir até ~30% da renda; prazo até 35 anos; financiamento até 80% (conforme regras vigentes); FGTS pode ser usado se atender às regras.
- Números de exemplos sempre marcados como ilustrativos. Nunca prometa aprovação, taxa ou prazo. Não cite taxa de juros como fato.
- Não fale em nome da Caixa nem use a marca/logo dela nas artes.
- Carrossel: 5 a 8 slides; primeiro slide `capa` com gancho forte; último slide `cta`.
- Legenda: gancho na 1ª linha, 3 a 6 linhas de valor, CTA ("link na bio" / "salve" / "marque alguém"), 4 a 6 hashtags entre:
  #terrenoeconstrucao #financiamentocaixa #construirsuacasa #casapropria #minhacasa #obra #planejamentofinanceiro #minhacasaminhavida
- Variar o ícone da capa e o formato de um dia para o outro.

## Isca gratuita (mini guia)
- Mini guia "3 erros que travam o seu financiamento" (8 págs): `materiais/mini-guia-3-erros.pdf`, link público
  https://raw.githubusercontent.com/evertonsmelo/construcaofinanciada-posts/main/materiais/mini-guia-3-erros.pdf (fica na bio).
- CTA: alterne entre "baixe grátis o mini guia no link da bio" (cerca de 1 a cada 3 posts) e "guia completo no link da bio".
- Só use "comente GUIA" depois que este arquivo disser que a automação de comentário→DM está ativa. Status atual: **NÃO ativa**.
- Nunca coloque o guia completo (pago) neste repositório.

## Identidade visual
Fundo escuro #0E131A, dourado #C29A52, creme #F6F2EA; títulos Lora, texto Inter. Tudo já está em `tools/render.py`.
