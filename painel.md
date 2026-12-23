# Veddi: mapa do painel, telas e funcionalidades

> Todas as telas do painel do Veddi e das páginas públicas do cliente, com onde encontrar cada uma, o que faz e se está disponível. Painel e apps ficam em https://app.veddi.com.br; o site institucional é https://veddi.com.br/. Valores de planos em [Preços](https://veddi.com.br/precos.html).

## Como ler a disponibilidade

- **Disponível** (`disponivel`): funciona em toda conta; algumas telas pedem configuração na filial.
- **Módulo contratado** (`addon`): funciona com o módulo pago ativo (preço na página do módulo; teste grátis de 14 dias).
- **Em liberação gradual** (`gradual`): vem desligado por padrão; só funciona depois que o Veddi habilita para a empresa (fale com o suporte). Não trate como disponível a todos.
- **Novo** marca o que entrou nas últimas versões do painel.
- Telas internas da equipe Veddi não aparecem aqui.

## Novidades por disponibilidade

- **Novas e disponíveis:** [Busca do painel (Ctrl+K)](#busca-do-painel); [Central de novidades](#central-de-novidades); [Clientes (CRM)](#clientes-crm); [Campanhas de e-mail](#campanhas-email); [Reservas e fila de espera](#reservas); [Preços por canal e Happy Hour](#precos-por-canal); [Importar cardápio com IA](#importar-cardapio); [Loja pública indexável](#loja-publica-seo); [Engenharia de cardápio](#engenharia-de-cardapio); [Assinatura](#assinatura); [Escalas e check-in da equipe](#escalas); [Página de reservas e fila](#reservas-publicas)
- **Novas, com módulo contratado:** [Pedido pelo QR Code da mesa](#qr-da-mesa); [Taxa de serviço, couvert e gorjetas](#taxa-de-servico); [Lista de compras e previsão](#estoque-lista-de-compras); [Cotações com fornecedores](#estoque-cotacoes); [Perdas e validade (FEFO)](#estoque-perdas); [Conciliação bancária](#conciliacao); [Pedido pelo QR da mesa](#pedido-na-mesa); [Cotação para o fornecedor](#cotacao-fornecedor)
- **Novas, em liberação gradual (desligadas por padrão):** [Assistente Veddi IA](#veddi-ia); [App do gestor com notificações](#app-do-gestor); [Cozinha e bar em modo TV (KDS)](#kds-modo-tv); [Despacho e entregas](#despacho); [App do entregador](#app-do-entregador); [Avaliações e NPS](#avaliacoes); [Avaliar o pedido](#avaliar-pedido)

## Regras que valem para o painel

- O Veddi não cobra comissão por pedido. Pagamentos online (PIX e cartão) têm tarifas próprias do meio de pagamento.
- Clientes do CRM são só os dos canais próprios (link, PDV e totem). Clientes de iFood, 99Food e Keeta não entram.
- E-mail de campanha só vai a quem autorizou. Não há cashback, programa de fidelidade nem campanha por WhatsApp.
- Preços por canal e Happy Hour valem só nos canais próprios; preços de marketplace não são alterados.
- A Veddi IA lê dados e responde; não altera nada e não recebe dados pessoais de consumidores.
- Pedir pelo WhatsApp conversando com o cliente ainda está em desenvolvimento; a API de pedidos para um atendimento externo é liberada por empresa.
- Módulos pagos têm teste grátis de 14 dias (uma vez por módulo e empresa). Conta nova: 7 dias grátis sem cartão.

## Início e visão geral

Onde o administrador começa o dia: o que falta configurar, os números de hoje e as novidades.

<a id="primeiros-passos"></a>
### Primeiros passos

Checklist guiado do cadastro ao primeiro pedido, que mostra o que ainda falta configurar.

- Onde: Painel › Primeiros passos
- Endereço: `https://app.veddi.com.br/admin/primeiros-passos`
- Disponibilidade: Disponível
- Passos de loja, cardápio, entrega, pagamentos e link de pedidos
- Vídeos e guias curtos em cada etapa

<a id="dashboard"></a>
### Dashboard

Pedidos do dia, faturamento e estoque em tempo real, com filtro por filial.

- Onde: Painel › Dashboard
- Endereço: `https://app.veddi.com.br/admin/dashboard`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/dashboard-relatorios.html
- Pedidos e faturamento por período
- Alertas de estoque
- Atalho para o assistente de IA, quando liberado

<a id="busca-do-painel"></a>
### Busca do painel (Ctrl+K)

Busca rápida de telas e ações, como Importar cardápio ou Preços por canal. Mostra só o que o perfil do usuário pode abrir.

- Onde: Qualquer tela do painel
- Disponibilidade: Disponível · Novo

<a id="central-de-novidades"></a>
### Central de novidades

Avisos do Veddi sobre recursos novos e mudanças, com contador de não lidas no menu.

- Onde: Painel › Novidades
- Endereço: `https://app.veddi.com.br/admin/novidades`
- Disponibilidade: Disponível · Novo
- Textos com formatação simples e links
- Marca como lida

<a id="veddi-ia"></a>
### Assistente Veddi IA

Pergunta em linguagem natural sobre as vendas, o cardápio e a operação, com resposta que cita a fonte dos dados.

- Onde: Botão no Dashboard
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Somente leitura: não altera nada no sistema
- Respeita as permissões do usuário que pergunta
- Nenhum dado pessoal de consumidor é enviado ao modelo
- Conversas ficam guardadas por 90 dias
- Cota mensal de perguntas inclusa
- Resumo diário opcional por e-mail

<a id="app-do-gestor"></a>
### App do gestor com notificações

Aplicativo instalável (PWA) para o gestor acompanhar a loja de longe e receber alertas por notificação.

- Onde: Navegador do celular
- Endereço: `https://app.veddi.com.br/gestor`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Alertas como queda de vendas e pedido parado
- Horário de silêncio configurável

## Pedidos e atendimento ao cliente

Receber, aceitar, acompanhar e entregar os pedidos de todos os canais.

<a id="pedidos"></a>
### Pedidos

Quadro de pedidos de todos os canais (link, PDV, totem, iFood, 99Food e Keeta) do aceite à entrega.

- Onde: Painel › Vendas › Pedidos
- Endereço: `https://app.veddi.com.br/admin/orders`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/aceite-de-pedidos.html
- Colunas por etapa: aguardando aceite, agendado, em preparo, pronto, em entrega
- Busca por número ou cliente
- Alarme sonoro até alguém aceitar
- Aceite pelo painel avisa o marketplace antes de mudar o status

<a id="pedido-detalhe"></a>
### Detalhe do pedido

Itens, pagamento, histórico de etapas, impressão de recibo por estação e nota fiscal do pedido.

- Onde: Pedidos › abrir um pedido
- Endereço: `https://app.veddi.com.br/admin/orders/{pedido}`
- Disponibilidade: Disponível

<a id="fila-de-impressao"></a>
### Fila de impressão

Acompanha os comprovantes e as vias de cozinha enviados às impressoras, com reenvio.

- Onde: Painel › impressão
- Endereço: `https://app.veddi.com.br/admin/print-jobs`
- Disponibilidade: Disponível
- Impressão automática por estação com QZ Tray

<a id="kds-modo-tv"></a>
### Cozinha e bar em modo TV (KDS)

Tela cheia para TV na cozinha ou no bar, com som, que se atualiza sozinha.

- Onde: Pedidos › modo TV da estação
- Endereço: `https://app.veddi.com.br/admin/orders/kds/{estacao}`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Página no site: https://veddi.com.br/modulos/filas-cozinha-bar-entrega.html
- Aceitar e preparar, iniciar preparo, marcar pronto
- Uma tela por estação

<a id="despacho"></a>
### Despacho e entregas

Monta rotas de entrega com pedidos prontos, escolhe o entregador e acompanha as paradas.

- Onde: Painel › Vendas › Entregas
- Endereço: `https://app.veddi.com.br/admin/delivery/dispatch`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Requer: Entregadores próprios: módulo de entrega ligado na filial
- Página no site: https://veddi.com.br/modulos/delivery-retirada.html
- Rota com até 4 pedidos; agrupamento por proximidade
- Código de 4 dígitos de entrega ao cliente (opcional)
- Ocorrências: devolver à fila ou marcar como tratada
- Acerto do entregador com vales e, com o módulo Financeiro, conta a pagar
- Entrega terceirizada (iFood Entregas) por botão no despacho

<a id="app-do-entregador"></a>
### App do entregador

Aplicativo instalável (PWA) com as rotas do entregador, paradas e confirmação com código.

- Onde: Navegador do celular do entregador
- Endereço: `https://app.veddi.com.br/entregador`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Acesso com usuário de papel Entrega

<a id="avaliacoes"></a>
### Avaliações e NPS

Notas e comentários dos clientes depois da entrega, com tratativa interna das reclamações.

- Onde: Painel › Vendas › Avaliações
- Endereço: `https://app.veddi.com.br/admin/reviews`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Uma avaliação por pedido entregue, sem login, por link assinado válido por 7 dias
- Nota 5 pode levar ao Google, se a filial informar o link
- Notas 1 e 2 avisam a loja e entram em Só sem tratativa
- Filtro por período e filial

<a id="clientes-crm"></a>
### Clientes (CRM)

Lista e ficha dos clientes dos canais próprios, com pedidos, total gasto, último pedido e segmentos por recência e frequência (RFM).

- Onde: Painel › Vendas › Clientes
- Endereço: `https://app.veddi.com.br/admin/crm/clientes`
- Disponibilidade: Disponível · Novo
- Só clientes do link, PDV e totem: clientes de iFood, 99Food e Keeta ficam de fora
- Consentimento de e-mail registrado na ficha
- Atribuição de pedidos vindos das campanhas

<a id="campanhas-email"></a>
### Campanhas de e-mail

Cria campanhas de e-mail para clientes dos canais próprios, escolhendo segmentos e filtros, com prévia antes do envio.

- Onde: Painel › Vendas › Clientes › Campanhas
- Endereço: `https://app.veddi.com.br/admin/crm/campanhas`
- Disponibilidade: Disponível · Novo
- Só recebem clientes que autorizaram, não saíram e não estão na lista de descadastro
- Descadastro em um clique em cada e-mail
- Remetente com o nome da loja e resposta para o e-mail da empresa
- Automações nascem pausadas
- Sem cashback, fidelidade ou campanha por WhatsApp nesta fase

<a id="reservas"></a>
### Reservas e fila de espera

Gerencia reservas de mesa e a fila de espera de cada filial, com página pública para o cliente.

- Onde: Painel › Vendas › Reservas
- Endereço: `https://app.veddi.com.br/admin/reservations`
- Disponibilidade: Disponível · Novo
- Configura reservas, fila ou ambas, máximo de pessoas, lugares por faixa de horário e tolerância de atraso
- Confirmação automática ou manual
- Chamar da fila e sentar o grupo escolhendo a mesa
- Reserva é diferente de pedido agendado

## PDV, salão e maquininha

Balcão, mesas, comandas, caixa e cobrança na maquininha.

<a id="pdv-balcao"></a>
### PDV (balcão, entrega e retirada)

Venda de balcão, retirada e entrega, com abertura e fechamento de caixa.

- Onde: Painel › PDV
- Endereço: `https://app.veddi.com.br/admin/pdv`
- Disponibilidade: Módulo contratado
- Requer: Módulo PDV
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)
- Pagamento em dinheiro, PIX e cartão
- Consumo de funcionário (desligado por padrão, não conta como venda e não emite nota)
- Impressão de recibo e fechamento

<a id="comandas-e-mesas"></a>
### Comandas e mesas

Mesas e comandas abertas, com divisão de conta, pagamento parcial e envio dos itens à produção.

- Onde: Painel › PDV › Comandas
- Endereço: `https://app.veddi.com.br/admin/pdv/comandas`
- Disponibilidade: Módulo contratado
- Requer: Módulo PDV (Garçom pede também o módulo Garçom)
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)
- Alternância entre grade e mapa do salão
- Editor do mapa do salão na tela de mesas da filial
- Fila de pedidos feitos pelo QR da mesa para aprovar ou recusar
- Garçom lança pelo celular com o módulo Garçom

<a id="qr-da-mesa"></a>
### Pedido pelo QR Code da mesa

O cliente lê o QR da mesa e pede pelo celular; o pedido cai na comanda aberta da mesa.

- Onde: Filial › Mesas
- Endereço: `https://app.veddi.com.br/admin/branches/{filial}/tables/qr`
- Disponibilidade: Módulo contratado · Novo
- Requer: Módulo PDV e opção ligada na filial
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)
- Aprovação por filial: nenhuma, só a primeira rodada ou sempre
- Preço do canal PDV
- O QR pode ser trocado na tela de mesas
- Sem Pix parcial pelo QR da mesa nesta fase

<a id="taxa-de-servico"></a>
### Taxa de serviço, couvert e gorjetas

Configura taxa de serviço e couvert artístico e distribui a taxa entre a equipe.

- Onde: Painel › PDV › Taxa de serviço e gorjetas
- Endereço: `https://app.veddi.com.br/admin/pdv/service-charges`
- Disponibilidade: Módulo contratado · Novo
- Requer: Módulo PDV
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)
- Percentual ou valor fixo
- Rateio por centavos inteiros, sem perda de centavo
- O rateio usa as escalas da equipe
- Lançamento opcional no Financeiro

<a id="relatorio-pdv"></a>
### Relatório do PDV

Vendas do PDV por período, forma de pagamento e caixa.

- Onde: Painel › Relatórios › PDV
- Endereço: `https://app.veddi.com.br/admin/pdv/report`
- Disponibilidade: Módulo contratado
- Requer: Módulo PDV
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)

<a id="maquininhas"></a>
### Maquininhas integradas

Vincula a maquininha (Smart POS com o aplicativo ConnectTEF) à filial para cobrar direto do PDV ou do totem.

- Onde: Painel › Loja › Filiais › Maquininhas
- Endereço: `https://app.veddi.com.br/admin/branches/{filial}/maquininhas`
- Disponibilidade: Módulo contratado
- Requer: Módulo PDV e cobrança por maquininha (R$60/mês cada)
- Página no site: https://veddi.com.br/modulos/maquininha.html (a partir de R$60/mês por maquininha)
- Vínculo por QR, com teste de impressão
- Uma cobrança por vez; uma máquina atende totem e PDV da mesma filial
- Mover para outra filial ou liberar do totem
- Pix por aproximação (NFC) por maquininha, quando disponível

<a id="conciliar-maquininha"></a>
### Conciliar maquininha

Resolve cobranças pendentes da maquininha: sem retorno, valor diferente, pagamento dividido incompleto e aprovadas depois de canceladas.

- Onde: Painel › Financeiro › Conciliar maquininha
- Endereço: `https://app.veddi.com.br/admin/pdv/conciliacao-maquininha`
- Disponibilidade: Módulo contratado
- Requer: Módulo PDV e maquininha
- Página no site: https://veddi.com.br/modulos/maquininha.html (a partir de R$60/mês por maquininha)

<a id="totens"></a>
### Totens de autoatendimento

Cadastra totens por filial, define formas de pagamento, PIN e aparência e gera o código de pareamento.

- Onde: Painel › Loja › Totens
- Endereço: `https://app.veddi.com.br/admin/kiosks`
- Disponibilidade: Módulo contratado
- Requer: Módulo Totem (cartão no totem pede também o PDV)
- Página no site: https://veddi.com.br/modulos/totem.html (a partir de R$199/mês por filial)
- Pagar no caixa, Pix ou cartão na maquininha do totem
- Código de pareamento de uso único, válido por 15 minutos
- Painel de senhas para TV

## Cardápio

Produtos, categorias, preços, pausas, cupons e importação.

<a id="categorias"></a>
### Categorias

Organiza o cardápio em categorias.

- Onde: Painel › Cardápio › Categorias
- Endereço: `https://app.veddi.com.br/admin/categories`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/cardapio-digital.html

<a id="produtos"></a>
### Produtos

Cadastro de produtos com fotos, opções e adicionais, canais de venda e dados fiscais.

- Onde: Painel › Cardápio › Produtos
- Endereço: `https://app.veddi.com.br/admin/products`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/cardapio-digital.html
- Em cada produto, marque onde ele é vendido: link, PDV, totem e marketplaces
- Disponível no totem vem desligado
- Sugestão de tributação por produto, quando liberada

<a id="edicao-em-lote"></a>
### Edição em lote

Altera vários produtos de uma vez, com conferência da seleção antes de aplicar.

- Onde: Produtos › Editar em lote
- Endereço: `https://app.veddi.com.br/admin/products/bulk-edit`
- Disponibilidade: Disponível

<a id="pausas"></a>
### Pausar produtos

Pausa e retoma produtos em um toque, sem apagar do cardápio.

- Onde: Painel › Cardápio › Pausas
- Endereço: `https://app.veddi.com.br/admin/products/pauses`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/agendamento-pausas.html

<a id="cupons"></a>
### Cupons

Cupons de desconto para os canais próprios.

- Onde: Painel › Cardápio › Cupons
- Endereço: `https://app.veddi.com.br/admin/coupons`
- Disponibilidade: Disponível

<a id="precos-por-canal"></a>
### Preços por canal e Happy Hour

Define acréscimo por canal e promoções por horário.

- Onde: Produtos › Preços por canal
- Endereço: `https://app.veddi.com.br/admin/products/channel-prices`
- Disponibilidade: Disponível · Novo
- Página no site: https://veddi.com.br/modulos/cardapio-digital.html
- Vale só nos canais próprios (link, PDV, totem e API): preço de marketplace nunca é recalculado
- Happy hour só entra quando baixa o preço
- Preço calculado no servidor

<a id="importar-cardapio"></a>
### Importar cardápio com IA

Cria produtos a partir de um link, foto, PDF ou arquivo de texto de um cardápio existente.

- Onde: Produtos › Importar (ou Ctrl+K)
- Endereço: `https://app.veddi.com.br/admin/products/import`
- Disponibilidade: Disponível · Novo
- Requer: Permissão para criar produtos
- Página no site: https://veddi.com.br/modulos/cardapio-digital.html
- Mostra uma prévia para você revisar e escolher o que importar; nada é salvo sem revisão
- Limite diário de importações
- PDF com texto selecionável dá melhor resultado que foto

<a id="ficha-tecnica"></a>
### Ficha técnica do produto

Liga cada produto aos insumos e quantidades, base do custo real e da baixa de estoque.

- Onde: Produtos › Ficha
- Endereço: `https://app.veddi.com.br/admin/products/{produto}/recipe`
- Disponibilidade: Módulo contratado
- Requer: Módulo Estoque Geral
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="loja-publica-seo"></a>
### Loja pública indexável

Página pública opcional da loja para buscadores, com dados estruturados e sitemap das lojas.

- Onde: Configurações › Empresa
- Endereço: `https://app.veddi.com.br/loja/{loja}`
- Disponibilidade: Disponível · Novo
- Página no site: https://veddi.com.br/modulos/link-de-pedidos.html
- O pedido continua no link próprio da loja
- Liga e desliga em Configurações › Empresa

## Relatórios

Vendas, itens, funil do chat e rentabilidade do cardápio.

<a id="relatorio-pedidos"></a>
### Relatório de pedidos

Pedidos e faturamento por período, filial e canal, com fechamento do dia em PDF.

- Onde: Painel › Relatórios › Pedidos
- Endereço: `https://app.veddi.com.br/admin/orders/report`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/dashboard-relatorios.html

<a id="itens-vendidos"></a>
### Itens vendidos

O que mais vende, com comparação entre períodos e sugestões para vender mais.

- Onde: Painel › Relatórios › Itens vendidos
- Endereço: `https://app.veddi.com.br/admin/reports/sold-items`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/itens-vendidos.html

<a id="funil-do-chat"></a>
### Funil do chat

Onde os clientes avançam ou desistem no pedido pelo link.

- Onde: Painel › Relatórios › Funil do chat
- Endereço: `https://app.veddi.com.br/admin/reports/chat-funnel`
- Disponibilidade: Disponível

<a id="engenharia-de-cardapio"></a>
### Engenharia de cardápio

Classifica os produtos por popularidade e margem para decidir o que destacar, reajustar ou tirar.

- Onde: Painel › Relatórios › Engenharia de cardápio
- Endereço: `https://app.veddi.com.br/admin/reports/menu-engineering`
- Disponibilidade: Disponível · Novo

## Estoque Geral

Insumos, compras, custo real e CMV. Add-on; grátis na filial com PDV e Fiscal.

<a id="estoque-visao-geral"></a>
### Visão geral do estoque

Panorama dos itens, alertas e pendências do estoque da filial.

- Onde: Painel › Estoque
- Endereço: `https://app.veddi.com.br/admin/stock`
- Disponibilidade: Módulo contratado
- Requer: Módulo Estoque Geral
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-cadastros"></a>
### Cadastros: itens, revenda e fornecedores

Itens de insumo e de revenda, leitor de código de barras, e fornecedores.

- Onde: Estoque › Cadastros
- Endereço: `https://app.veddi.com.br/admin/stock/products`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)
- Consulta de GTIN para preencher o cadastro

<a id="estoque-entradas"></a>
### Entradas

Registra compras manualmente ou por XML de NF-e.

- Onde: Estoque › Compras › Entradas
- Endereço: `https://app.veddi.com.br/admin/stock/entries`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-lista-de-compras"></a>
### Lista de compras e previsão

Sugere o que comprar e pode projetar o consumo das próximas 8 semanas.

- Onde: Estoque › Compras › Lista de compras
- Endereço: `https://app.veddi.com.br/admin/stock/comprar`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)
- Envio por WhatsApp
- Previsão de consumo opcional

<a id="estoque-cotacoes"></a>
### Cotações com fornecedores

Envia a lista de compras a vários fornecedores por link público e converte a melhor cotação em entrada.

- Onde: Estoque › Compras › Cotações
- Endereço: `https://app.veddi.com.br/admin/stock/cotacoes`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)
- Link público /cotacao/{token} para o fornecedor responder sem login

<a id="estoque-contagem"></a>
### Contagem

Conta o estoque físico e ajusta as diferenças.

- Onde: Estoque › Controle › Contagem
- Endereço: `https://app.veddi.com.br/admin/stock/counts`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-perdas"></a>
### Perdas e validade (FEFO)

Registra perdas e acompanha lotes e validades dos insumos.

- Onde: Estoque › Controle › Perdas
- Endereço: `https://app.veddi.com.br/admin/stock/losses`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)
- Consumo pelo lote que vence primeiro (FEFO) nos itens com controle de validade
- Aviso de lote perto de vencer

<a id="estoque-extrato"></a>
### Extrato de movimentações

Histórico de entradas, saídas e ajustes de cada item.

- Onde: Estoque › Controle › Extrato
- Endereço: `https://app.veddi.com.br/admin/stock/movements`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-cobertura"></a>
### Fichas pendentes e cobertura

Mostra produtos vendidos sem ficha técnica e itens avulsos de marketplace, para completar o custo real.

- Onde: Estoque › Controle › Fichas pendentes
- Endereço: `https://app.veddi.com.br/admin/stock/coverage`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-custos"></a>
### Relatórios de custo

Custo real, CMV e variações por período.

- Onde: Estoque › Custos
- Endereço: `https://app.veddi.com.br/admin/stock/relatorios`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="estoque-ajustes"></a>
### Ajustes do estoque

Configurações do módulo de estoque.

- Onde: Estoque › Ajustes
- Endereço: `https://app.veddi.com.br/admin/stock/settings`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

## Financeiro, carteira e assinatura

Contas, conciliação, resultados e a assinatura do próprio Veddi.

<a id="financeiro-painel"></a>
### Painel financeiro

Pendências e resumo do dinheiro da filial.

- Onde: Painel › Financeiro › Visão geral
- Endereço: `https://app.veddi.com.br/admin/finance`
- Disponibilidade: Módulo contratado
- Requer: Módulo Financeiro
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="financeiro-contas"></a>
### Contas bancárias

Cadastra as contas que movimentam o dinheiro da loja.

- Onde: Financeiro › Bancos › Contas
- Endereço: `https://app.veddi.com.br/admin/finance/accounts`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="contas-a-pagar"></a>
### Contas a pagar

Despesas com vencimento e baixa.

- Onde: Financeiro › Dia a dia
- Endereço: `https://app.veddi.com.br/admin/finance/payables`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="contas-a-receber"></a>
### Contas a receber

Valores devidos à loja, com vencimento e baixa.

- Onde: Financeiro › Dia a dia
- Endereço: `https://app.veddi.com.br/admin/finance/receivables`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="recebiveis"></a>
### Recebíveis das vendas

Repasses de cada venda, com taxas e valor líquido. Com o módulo ativo, substitui a Carteira.

- Onde: Financeiro › Dia a dia › Recebíveis
- Endereço: `https://app.veddi.com.br/admin/finance/receivables-sales`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="conciliacao"></a>
### Conciliação bancária

Compara o extrato com os lançamentos e confirma os vínculos.

- Onde: Financeiro › Bancos › Conciliação
- Endereço: `https://app.veddi.com.br/admin/finance/reconciliation`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)
- Importa extrato OFX ou CSV
- Extrato automático por Open Finance, quando disponível
- Aba de repasses de marketplaces

<a id="repasses-marketplaces"></a>
### Repasses dos marketplaces

Acompanha o que iFood, 99Food e Keeta repassaram.

- Onde: Financeiro › Bancos
- Endereço: `https://app.veddi.com.br/admin/finance/marketplace-settlements`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="fluxo-de-caixa"></a>
### Fluxo de caixa

Entradas e saídas previstas e realizadas.

- Onde: Financeiro › Resultados
- Endereço: `https://app.veddi.com.br/admin/finance/cash-flow`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="resultado-por-canal"></a>
### Resultado por canal

Compara as origens das vendas.

- Onde: Financeiro › Resultados › Por canal
- Endereço: `https://app.veddi.com.br/admin/finance/channel-results`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="dre"></a>
### DRE

Demonstração do resultado por período, em regime de caixa ou de competência.

- Onde: Financeiro › Resultados › DRE
- Endereço: `https://app.veddi.com.br/admin/finance/dre`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="impostos-e-contador"></a>
### Impostos e contador

Estimativas de impostos para planejamento e pacote mensal para o escritório de contabilidade.

- Onde: Financeiro › Impostos e contador
- Endereço: `https://app.veddi.com.br/admin/finance/taxes`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)
- As estimativas não geram guias de pagamento
- Convite de acesso para o contador
- Histórico de fechamentos e reaberturas

<a id="financeiro-configuracao"></a>
### Configuração do financeiro

Taxas e repasses, categorias e regras do módulo.

- Onde: Financeiro › Configuração
- Endereço: `https://app.veddi.com.br/admin/finance/settings`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/financeiro.html (a partir de R$49/mês por filial)

<a id="carteira"></a>
### Carteira financeira

Extrato de cada venda online, com taxas e valor líquido em tempo real.

- Onde: Painel › Financeiro › Carteira
- Endereço: `https://app.veddi.com.br/admin/wallet`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/carteira.html

<a id="assinatura"></a>
### Assinatura

Plano, filiais, módulos, cartão e faturas do Veddi, com prévia do valor antes de confirmar.

- Onde: Painel › Financeiro › Assinatura
- Endereço: `https://app.veddi.com.br/admin/billing`
- Disponibilidade: Disponível · Novo
- Contratar e cancelar módulos
- Teste grátis de 14 dias por módulo elegível, uma vez por empresa e módulo, que expira sem cobrança
- Aviso 3 dias antes do fim do teste

## Nota fiscal

NFC-e automática a cada pagamento confirmado. Add-on.

<a id="fiscal-controle"></a>
### Controle fiscal

Situação das notas, pendências e rejeições.

- Onde: Painel › Fiscal › Controle
- Endereço: `https://app.veddi.com.br/admin/fiscal/controle`
- Disponibilidade: Módulo contratado
- Requer: Módulo Fiscal
- Página no site: https://veddi.com.br/modulos/nota-fiscal.html (a partir de R$149/mês por filial)

<a id="fiscal-notas"></a>
### Notas emitidas

Lista, consulta, reimpressão e exportação em lote das notas.

- Onde: Painel › Fiscal › Notas
- Endereço: `https://app.veddi.com.br/admin/fiscal/notas`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/nota-fiscal.html (a partir de R$149/mês por filial)

<a id="fiscal-tributacao"></a>
### Tributação

Modelos de tributação dos produtos.

- Onde: Painel › Fiscal › Tributação
- Endereço: `https://app.veddi.com.br/admin/fiscal/tributacao`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/nota-fiscal.html (a partir de R$149/mês por filial)
- Sugestão de tributação em lote de 20 produtos, só como prévia: nada grava sem confirmar (em liberação gradual)

<a id="fiscal-configuracao"></a>
### Configuração fiscal

Certificado, regime e dados da emissão por filial.

- Onde: Painel › Fiscal › Configuração
- Endereço: `https://app.veddi.com.br/admin/fiscal/configuracoes`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/nota-fiscal.html (a partir de R$149/mês por filial)

## Loja, filiais e integrações

Cada filial com o próprio horário, entrega, pagamentos, impressora e canais.

<a id="filiais"></a>
### Filiais

Lista e cadastro de filiais, cada uma com a própria configuração.

- Onde: Painel › Loja › Filiais
- Endereço: `https://app.veddi.com.br/admin/branches`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/delivery-retirada.html
- Horário de funcionamento, pausas e feriados (inclui fechar a loja no iFood, 99Food ou Keeta)
- Área de entrega e frete
- Formas de pagamento por modalidade
- Impressora por estação
- Mesas (de 1 a 200) e QR
- Taxa de serviço

<a id="configuracoes-da-empresa"></a>
### Configurações da empresa

Dados da empresa, aparência, cancelamento automático de pedidos não aceitos e a loja pública indexável.

- Onde: Painel › Loja › Configurações
- Endereço: `https://app.veddi.com.br/admin/settings`
- Disponibilidade: Disponível

<a id="integracoes"></a>
### Integrações

Liga a filial ao iFood, 99Food e Keeta e mostra o estado de cada integração.

- Onde: Painel › Loja › Integrações
- Endereço: `https://app.veddi.com.br/admin/integrations`
- Disponibilidade: Disponível
- Requer: Plano pago ou empresa com algum módulo ativo
- Página no site: https://veddi.com.br/modulos/marketplaces.html
- Estados: Conectado, Não conectado ou Precisa de atenção
- iFood: loja, pausas, horários, cardápio e diagnóstico
- 99Food e Keeta em liberação gradual
- Só o administrador da empresa conecta

<a id="api-de-pedidos"></a>
### API de pedidos (WhatsApp)

Chave de API para um atendimento externo consultar o cardápio, cotar entrega, validar cupons e criar e acompanhar pedidos.

- Onde: Loja › Integrações
- Endereço: `https://app.veddi.com.br/admin/settings/api`
- Disponibilidade: Em liberação gradual
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Página no site: https://veddi.com.br/modulos/whatsapp.html
- Referência da API em /docs/api
- Cartão online não está disponível nesse canal

<a id="whatsapp"></a>
### WhatsApp

Conexão e mensagens do WhatsApp da loja. O pedido conversando no WhatsApp ainda está em desenvolvimento.

- Onde: Painel › Loja › WhatsApp
- Endereço: `https://app.veddi.com.br/admin/settings/whatsapp`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/whatsapp.html

## Equipe e conta

Quem acessa o quê, escalas e segurança da conta.

<a id="usuarios"></a>
### Usuários

Cadastro de usuários por função (caixa, cozinha, bar, entregador, garçom, gerente).

- Onde: Painel › Equipe › Usuários
- Endereço: `https://app.veddi.com.br/admin/users`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/equipe-permissoes.html

<a id="papeis-e-permissoes"></a>
### Papéis e permissões

Papéis personalizados e permissão por pessoa.

- Onde: Painel › Equipe › Papéis
- Endereço: `https://app.veddi.com.br/admin/roles`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/equipe-permissoes.html

<a id="escalas"></a>
### Escalas e check-in da equipe

Turnos da semana, check-in e demanda média de pedidos por hora das últimas 8 semanas para planejar os horários de pico.

- Onde: Painel › Equipe › Escalas
- Endereço: `https://app.veddi.com.br/admin/team/schedules`
- Disponibilidade: Disponível · Novo
- Alimenta o rateio da taxa de serviço

<a id="perfil-e-seguranca"></a>
### Perfil, senha, aparência e verificação em duas etapas

Dados do próprio usuário e segurança da conta.

- Onde: Menu do usuário
- Endereço: `https://app.veddi.com.br/settings/profile`
- Disponibilidade: Disponível
- Verificação em duas etapas por aplicativo autenticador

## Telas públicas do cliente e apps

O que o cliente final, o fornecedor e a equipe usam fora do painel. Os endereços ficam no domínio app.veddi.com.br.

<a id="pedido-pelo-link"></a>
### Pedido pelo link da loja

Cardápio e pedido pelo navegador, sem baixar aplicativo.

- Onde: Link da loja: /{loja}
- Endereço: `https://app.veddi.com.br/{loja}`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/link-de-pedidos.html
- Entrega, retirada ou salão
- PIX confirmado automaticamente e cartão
- Sugestão de acompanhamento no carrinho
- Preços por canal e horário

<a id="acompanhar-pedido"></a>
### Acompanhar pedido

O cliente acompanha o pedido em tempo real, com o código de entrega quando houver.

- Onde: /{loja}/acompanhar
- Endereço: `https://app.veddi.com.br/{loja}/acompanhar`
- Disponibilidade: Disponível
- Página no site: https://veddi.com.br/modulos/link-de-pedidos.html

<a id="reservas-publicas"></a>
### Página de reservas e fila

O cliente reserva mesa ou entra na fila de espera.

- Onde: /{loja}/reservas
- Endereço: `https://app.veddi.com.br/{loja}/reservas`
- Disponibilidade: Disponível · Novo
- Mostra disponibilidade e pede os dados mínimos

<a id="pedido-na-mesa"></a>
### Pedido pelo QR da mesa

Cardápio aberto pelo QR da mesa.

- Onde: /m/{token}
- Endereço: `https://app.veddi.com.br/m/{token}`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/pdv.html (a partir de R$99/mês por filial)

<a id="avaliar-pedido"></a>
### Avaliar o pedido

Página de avaliação aberta por link assinado depois da entrega.

- Onde: /avaliar/{token}
- Endereço: `https://app.veddi.com.br/avaliar/{token}`
- Disponibilidade: Em liberação gradual · Novo
- Observação: desligado por padrão; o Veddi habilita por empresa.

<a id="cotacao-fornecedor"></a>
### Cotação para o fornecedor

O fornecedor responde a cotação de compra por link público, sem login.

- Onde: /cotacao/{token}
- Endereço: `https://app.veddi.com.br/cotacao/{token}`
- Disponibilidade: Módulo contratado · Novo
- Página no site: https://veddi.com.br/modulos/estoque-geral.html (a partir de R$49/mês por filial)

<a id="totem-app"></a>
### App do totem e painel de senhas

Aplicativo instalável (PWA) do autoatendimento e painel de senhas para TV.

- Onde: /totem/app e /painel-senhas/{token}
- Endereço: `https://app.veddi.com.br/totem/app`
- Disponibilidade: Módulo contratado
- Página no site: https://veddi.com.br/modulos/totem.html (a partir de R$199/mês por filial)
- Painel de senhas instalável separado do totem

<a id="cadastro"></a>
### Cadastro

Cria a conta com teste grátis de 7 dias, sem cartão de crédito.

- Onde: /cadastro
- Endereço: `https://app.veddi.com.br/cadastro`
- Disponibilidade: Disponível

<a id="login"></a>
### Entrar no painel

Acesso de quem já é cliente.

- Onde: /admin/login
- Endereço: `https://app.veddi.com.br/admin/login`
- Disponibilidade: Disponível

<a id="central-de-ajuda"></a>
### Central de documentação

Guias práticos para configurar a loja, atender, organizar a equipe e acompanhar vendas, estoque e finanças.

- Onde: /docs
- Endereço: `https://app.veddi.com.br/docs`
- Disponibilidade: Disponível

<a id="referencia-da-api"></a>
### Referência da API de pedidos

Documentação da API de pedidos para integradores.

- Onde: /docs/api
- Endereço: `https://app.veddi.com.br/docs/api`
- Disponibilidade: Em liberação gradual
- Observação: desligado por padrão; o Veddi habilita por empresa.
- Página no site: https://veddi.com.br/modulos/whatsapp.html

---

Fonte: https://veddi.com.br/painel.md · VEDDI TECH LTDA, CNPJ 66.539.173/0001-90. Teste grátis: https://app.veddi.com.br/cadastro
