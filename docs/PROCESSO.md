# Site da Quote: decisões e regras

Segue o processo de sites do grupo Elevate. Site estático, sem etapa de build.

## Regras
- Celular primeiro, conferido em 360, 390, 768 e 1440 px
- Títulos sem ponto final, com uma palavra em itálico. Sem travessão
- Todo bloco tem algum elemento em amarelo
- Nunca prometer publicação: quem decide é a redação
- Não citar no texto os nomes de quem aparece nas entrevistas nem a empresa
- Assinatura do rodapé: "quote | Uma empresa do grupo Elevate", com tudo na mesma linha de base. Conferir a cada versão
- Nada vai ao ar sem aprovação

## Versões
- v1: home inteira, com o nome da pessoa entrando na matéria
- v2: prints da GloboNews, do Valor e da CNN trocados por um carrossel de fotos
- v3: botões ao longo da página, formulário pelo WhatsApp, privacidade, 404, ícones, card de compartilhamento e rodapé alinhado
- v4: revisão bloco a bloco, rodapé completo, animações na rolagem, fontes e imagens mais leves, contato confirmado
- v5: bloco de matérias com link para o veículo, título sempre igual ao publicado
- v6: matérias escolhidas pelo Vinícius, da mais recente para a mais antiga
- v7: as matérias viraram um carrossel sem fim, que anda sozinho e para com o mouse em cima. Para incluir uma matéria, colar um <li> novo na lista .clip, na posição do veículo
- v8: play do carrossel anda na hora, e o carrossel não trava mais depois de um clique num cartão
- v9: sai o botão de pausa, ficam só as duas setas
- v10: pente fino com olhar de quem chega pela primeira vez (contato mais claro, aviso do que o formulário faz, textos sem quebra solta)
- v11: matérias em ordem de peso do veículo (Brazil Journal, InfoMoney, UOL, NeoFeed, CartaCapital, Capital Aberto, Suno Notícias, Hora Campinas), e Preparar vem antes de Conectar nas etapas
- v12: as quatro matérias do InfoMoney espalhadas entre os outros veículos
- v13: nova abertura, que fala da mudança para o cliente: "Você constrói o mercado financeiro, falta ele citar você"
- v14: um botão por bloco, cada um com a sua frase, todos levando ao contato
- v15: O que fazemos passa de quatro frentes para oito serviços, a pedido do CMO
- v16: endereços sem #, um caminho para cada bloco (/especialidade, /o-que-fazemos, /na-imprensa, /o-time, /perguntas, /contato), e o menu troca "A língua do mercado" por "Especialidade"

## Movimento
- Cada bloco se monta uma vez, ao entrar na tela: o jornal se imprime, o painel amarelo abre, as velas crescem, os ícones se desenham, as etapas sobem, as fotos se revelam
- Só transform, opacity e recorte, com uma conta por quadro e sem biblioteca
- Desligado para quem pede menos movimento no aparelho. Se o script falhar, o conteúdo aparece mesmo assim

## Performance
- Fontes só com o alfabeto e os pesos usados
- Fotos em dois tamanhos, uma para celular e outra para computador, carregadas conforme a rolagem
- Conferir com o Lighthouse a cada versão

## Arquivos
- public/index.html: a home inteira
- public/contato.js: contatos e destino do formulário
- scripts/lancar.py: liga o domínio oficial e libera o Google (até lá, o site pede para não ser indexado)
