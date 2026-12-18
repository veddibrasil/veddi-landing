# -*- coding: utf-8 -*-
"""Conteúdo dos módulos do Veddi.

Fonte única para:
  - cards compactos na landing (index.html, entre os marcadores MODULES:START/END)
  - hub /modulos/
  - uma página por módulo em /modulos/<slug>.html

Todo texto aqui deriva do que já está publicado no site (funcionalidades, FAQ, termos,
privacidade, cancelamento e entrega), do documento interno "Módulos do Veddi" e do que
aparece nas telas do sistema. Não inventar recursos novos.

As imagens (assets/images/modulos/*.webp) são telas reais do sistema com dados fictícios
de uma loja de exemplo ("Sabor da Casa").
"""

WHATSAPP = "https://wa.me/5544991886565"
SIGNUP = "https://app.veddi.com.br/cadastro"

# Dados cadastrais (Receita Federal) usados no rodapé, em Quem somos, Contato e no JSON-LD.
COMPANY = {
    "legal_name": "VEDDI TECH LTDA",
    "cnpj": "66.539.173/0001-90",
    "city": "Maringá",
    "region": "PR",
    "email": "contato@veddi.com.br",
    "phone": "+55-44-99188-6565",
    "phone_display": "(44) 99188-6565",
    "phone_href": "tel:+5544991886565",
}

# Grupos exibidos na landing e no hub. `cols` = colunas no desktop.
GROUPS = [
    {
        "id": "vendas",
        "title": "Vendas online",
        "lead": "Do cardápio ao pagamento: tudo que o cliente usa para pedir.",
        "cols": 3,
        "slugs": [
            "cardapio-digital", "link-de-pedidos", "delivery-retirada",
            "pagamentos", "agendamento-pausas", "aceite-de-pedidos",
        ],
    },
    {
        "id": "operacao",
        "title": "Operação e atendimento",
        "lead": "Salão, cozinha, bar, entrega, equipe e marketplaces no mesmo sistema.",
        "cols": 4,
        "slugs": [
            "pdv", "garcom", "maquininha", "totem",
            "filas-cozinha-bar-entrega", "equipe-permissoes", "marketplaces", "whatsapp",
        ],
    },
    {
        "id": "gestao",
        "title": "Gestão e financeiro",
        "lead": "Números, estoque de insumos, dinheiro e nota fiscal sob controle.",
        "cols": 3,
        "slugs": ["dashboard-relatorios", "financeiro", "estoque-geral", "itens-vendidos", "carteira", "nota-fiscal"],
    },
]

# Cada módulo:
#   short      título curto (card)
#   title      título completo (h1 da página)
#   blurb      frase curta do card (landing/hub)
#   lead       parágrafo de abertura da página
#   tag        (opcional) selo: {"text":..., "kind": "addon" | "soon" | "included" | "partial"}
#   shots      [{file, title, text, alt, kind: "wide"|"phone"|"compact"}]  -> "Veja na prática"
#   steps      [(título, texto)]  -> "Como funciona"
#   features   [str]              -> "O que você pode fazer"
#   note       (opcional) {"title":..., "text":...}
#   extra      (opcional) seção adicional {"id","label","title","lead","bullets":[], "note": str}
#   related    [slug]
#   cta        (opcional) {"text","href","external"} sobrescreve o CTA primário
MODULES = {

    "cardapio-digital": {
        "short": "Cardápio digital",
        "title": "Cardápio digital por categorias e produtos",
        "blurb": "Categorias, fotos e preços, com disponibilidade controlada pelo painel.",
        "lead": "Monte seu menu online com categorias, fotos, descrições e preços, e controle o que está disponível a cada momento, sem precisar de aplicativo.",
        "shots": [
            {"file": "cardapio-produtos", "kind": "wide",
             "title": "Seus produtos organizados por categoria",
             "text": "A lista mostra foto, categoria, preço e status de cada produto. Daqui você edita um produto e reordena o cardápio.",
             "alt": "Tela de produtos do painel Veddi, com lista de hambúrgueres, pizzas e porções com foto, preço e status Ativo."},
            {"file": "cardapio-chat", "kind": "phone",
             "title": "Como o cliente vê no celular",
             "text": "O cliente navega por categorias, busca um produto e toca em Adicionar. Nos itens com complementos aparecem as opções, como ponto da carne e adicionais.",
             "alt": "Cardápio no celular do cliente, com categorias no topo, fotos dos hambúrgueres, preços e botão Adicionar."},
        ],
        "steps": [
            ("Crie categorias e produtos", "Organize o menu em categorias e cadastre cada produto com foto, descrição e preço. Complementos (tamanho, ponto da carne, extras) entram como grupos de adicionais."),
            ("Controle o que está à venda", "Ligue e desligue um produto sem apagar. Você também escolhe em quais filiais ele aparece e pode copiar o cardápio inteiro de uma filial para outra."),
            ("O cliente pede pelo celular", "O cardápio aparece no seu link exclusivo e o cliente monta o pedido sem baixar nada."),
        ],
        "features": [
            "Categorias e produtos com fotos, descrições e preços",
            "Grupos de adicionais: tamanho, ponto da carne, extras e mais",
            "Disponibilidade de cada item controlada pelo painel, sem apagar o produto",
            "Escolha de quais filiais mostram cada produto",
            "Cópia do cardápio inteiro de uma filial para outra",
            "Pausa de um produto na hora, quando ele acaba",
            "Sem aplicativo: o cliente pede direto pelo navegador",
        ],
        "related": ["link-de-pedidos", "agendamento-pausas", "delivery-retirada"],
    },

    "link-de-pedidos": {
        "short": "Pedidos pelo seu link",
        "title": "Pedidos pelo seu link exclusivo",
        "blurb": "Um link próprio para o cliente pedir e pagar, sem baixar aplicativo.",
        "lead": "Cada empresa recebe um link próprio. Seus clientes montam o pedido, escolhem a modalidade e pagam, tudo sem baixar nenhum aplicativo.",
        "shots": [
            {"file": "link-chat", "kind": "wide",
             "title": "A página do seu link",
             "text": "Sua marca, slogan e destaques ficam à esquerda. À direita, o chat de pedido já começa pedindo a escolha da filial, como numa conversa.",
             "alt": "Página do chat de pedidos da loja de exemplo, com nome, slogan e destaques à esquerda e a escolha de filial à direita."},
            {"file": "link-card", "kind": "wide",
             "title": "Seu link, sempre à mão",
             "text": "No painel você vê o endereço do chat de pedidos e o abre com um clique, pronto para divulgar para seus clientes.",
             "alt": "Card do painel com o link do chat de pedidos e o botão Abrir chat de pedidos."},
            {"file": "cupons", "kind": "wide",
             "title": "Cupons para atrair e fidelizar",
             "text": "Cada cupom tem código, tipo de desconto, usos, validade e um liga/desliga. Dá para criar desconto em porcentagem, em reais, frete grátis ou produto de brinde.",
             "alt": "Lista de cupons com código, desconto, usos, validade e status."},
        ],
        "steps": [
            ("Pegue seu link", "Ao criar a conta, sua empresa já tem um link exclusivo de pedidos. Em Configurações você ajusta nome, logo, cores e os destaques da tela inicial."),
            ("Compartilhe com seus clientes", "Envie o link e divulgue onde seus clientes estão. O pedido é feito como numa conversa, sem baixar app nem criar conta: basta o telefone."),
            ("O cliente monta o pedido", "Ele escolhe a unidade, monta o pedido com adicionais, usa cupom, escolhe entrega ou retirada, pode agendar e paga."),
            ("Receba no painel", "O pedido chega ao painel, toca o alarme e segue o fluxo de aceite, preparo e entrega. O cliente acompanha cada etapa em tempo real."),
        ],
        "features": [
            "Link exclusivo por empresa, com a sua marca, cores e logo",
            "Cliente escolhe a modalidade e paga no próprio link",
            "Cupons de desconto por percentual, valor fixo, frete grátis ou produto de brinde, com validade, limite de usos e valor mínimo",
            "Meta Pixel, Google Analytics e Google Ads instaláveis na sua página de pedidos",
            "Você escolhe quem paga a taxa do PIX e do cartão: a loja ou o cliente",
            "Os dados dos seus clientes são seus",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Meta Pixel, Google Analytics e Google Ads são de responsabilidade da empresa, que deve informar seus clientes e tratar os dados conforme a LGPD.",
        },
        "related": ["cardapio-digital", "pagamentos", "aceite-de-pedidos"],
        "segments": ["comida-caseira", "pizzaria", "hamburgueria"],
    },

    "delivery-retirada": {
        "short": "Delivery, retirada e salão",
        "title": "Delivery, retirada ou consumo no local",
        "blurb": "Escolha as modalidades; o frete é calculado automaticamente.",
        "lead": "Configure as modalidades que seu negócio oferece. No delivery, o frete é calculado automaticamente por bairro ou distância no momento do pedido.",
        "shots": [
            {"file": "entrega-bairros", "kind": "wide",
             "title": "Frete configurado por filial",
             "text": "Escolha como o frete é calculado (por bairro, valor fixo, distância ou área no mapa), defina o pedido mínimo e o frete grátis acima de um valor, e cadastre a taxa de cada bairro atendido.",
             "alt": "Tela de configuração de entrega da filial, com tipo de cálculo por bairro, pedido mínimo, frete grátis e lista de bairros com taxa."},
        ],
        "steps": [
            ("Escolha as modalidades", "Por filial, defina se você oferece delivery, retirada no local, consumo no estabelecimento ou todas."),
            ("Defina a área e o frete", "O frete pode ser fixo, por bairro, por distância (km) ou por uma área desenhada no mapa, com pedido mínimo e frete grátis acima de um valor."),
            ("O cliente escolhe ao pedir", "Ele seleciona a modalidade no pedido e o frete já é calculado automaticamente."),
        ],
        "features": [
            "Delivery com frete automático por bairro ou distância",
            "Frete fixo ou por área desenhada no mapa",
            "Pedido mínimo e frete grátis acima de um valor",
            "Retirada no local",
            "Consumo no estabelecimento",
            "Modalidades configuráveis por filial e alteráveis a qualquer momento",
        ],
        "note": {
            "title": "Bom saber",
            "text": "A entrega física dos pedidos é responsabilidade do estabelecimento. O Veddi fornece a tecnologia para gerenciar pedidos e pagamentos.",
        },
        "related": ["link-de-pedidos", "filas-cozinha-bar-entrega", "pagamentos"],
        "segments": ["pizzaria", "comida-caseira"],
    },

    "pagamentos": {
        "short": "Pagamentos PIX e cartão",
        "title": "Pagamentos PIX e cartão com confirmação automática",
        "blurb": "O pedido é confirmado sozinho. Ou receba na entrega, se preferir.",
        "lead": "O cliente paga via PIX ou cartão de crédito e o pedido é confirmado automaticamente, sem você conferir comprovante.",
        "shots": [
            {"file": "pagamentos-formas", "kind": "wide",
             "title": "Formas de pagamento por modalidade",
             "text": "Em cada filial, marque o que aceita na entrega e na retirada: dinheiro, cartão na maquininha ou PIX direto para a loja ao receber, e PIX ou cartão online pelo chat. O PDV tem as suas próprias formas.",
             "alt": "Tela de pagamentos da filial, com caixas de seleção para dinheiro, cartão, PIX ao receber, PIX online e cartão online, em entrega e retirada."},
            {"file": "pagamentos-status", "kind": "compact",
             "title": "Pedido pago, sem conferir comprovante",
             "text": "No pedido, o status passa para Pago quando o parceiro confirma. O painel mostra método, data e valor e permite iniciar um reembolso quando necessário.",
             "alt": "Detalhe de um pedido com os botões de status e o quadro de pagamento: método PIX, status Pago, data e valor."},
        ],
        "steps": [
            ("O cliente escolhe como pagar", "Pagamento online (PIX ou cartão) ou, se a loja permitir, ao receber na entrega ou na retirada."),
            ("O parceiro confirma o pagamento", "Assim que o cliente paga, o parceiro de pagamento avisa o Veddi automaticamente."),
            ("O pedido aparece como pago", "Em segundos o pedido fica como “pago” no painel. O código PIX expira em 30 minutos."),
            ("As taxas já vêm descontadas", "As taxas são calculadas e descontadas sozinhas, e o valor líquido da venda é lançado na carteira."),
        ],
        "features": [
            "PIX e cartão de crédito com confirmação automática",
            "Pagar ao receber: dinheiro, maquininha ou PIX, escolhido por filial",
            "Formas de pagamento diferentes para o chat e para o PDV",
            "Valor líquido de cada venda lançado na carteira, já com as taxas",
            "Estorno solicitado automaticamente quando um pedido pago é cancelado",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Pagamentos feitos direto à loja (dinheiro, maquininha, PIX ao receber) não passam pela carteira do Veddi. Os pagamentos online são processados por parceiros financeiros autorizados: o Veddi é uma plataforma de tecnologia, não um intermediador de pagamento regulado pelo Banco Central.",
        },
        "related": ["carteira", "aceite-de-pedidos", "link-de-pedidos"],
    },

    "agendamento-pausas": {
        "short": "Agendamento e pausas",
        "title": "Agendamento, pausas e feriados",
        "blurb": "Pedidos agendados, feriados e pausa de produto em um toque.",
        "lead": "Aceite pedidos agendados, mesmo com a loja fechada. Cadastre pausas e feriados por filial e pause um produto na hora, quando ele acabar.",
        "shots": [
            {"file": "pausas-feriados", "kind": "wide",
             "title": "Feriados e pausas da filial",
             "text": "Cadastre o período, com data e horário opcionais, e o motivo. Marque “repetir todo ano” para feriados como Natal e Ano Novo. As pausas cadastradas aparecem logo abaixo.",
             "alt": "Tela de pausas e feriados da filial, com formulário de nova pausa e lista de pausas cadastradas como Natal e Ano Novo."},
            {"file": "pausar-produtos", "kind": "wide",
             "title": "Pausar um produto com um clique",
             "text": "Cozinha, bar e caixa pausam um item quando ele acaba e voltam a vendê-lo depois. A pausa tira o produto de venda na filial, no chat e no PDV ao mesmo tempo.",
             "alt": "Lista de produtos da filial com o status À venda e o botão vermelho Pausar ao lado de cada item."},
        ],
        "steps": [
            ("Cadastre pausas e feriados", "Registre, por filial, os períodos em que a loja não funciona normalmente. Feriados podem se repetir todo ano."),
            ("O cliente agenda o pedido", "Mesmo com a loja fechada, o cliente pode deixar o pedido agendado para um horário disponível."),
            ("Pause um produto na hora", "Quando algo acaba, o caixa, a cozinha ou o bar pausam o produto direto do painel. Quando voltar, é só reativar."),
        ],
        "features": [
            "Pedidos agendados com a loja fechada",
            "Horários de funcionamento, pausas e feriados por filial",
            "Pausas que se repetem todo ano, como Natal e Ano Novo",
            "Pausa de produto feita pela cozinha, pelo bar ou pelo caixa",
            "A pausa vale no chat de pedidos e no PDV",
        ],
        "related": ["cardapio-digital", "delivery-retirada", "filas-cozinha-bar-entrega"],
    },

    "aceite-de-pedidos": {
        "short": "Aceite com alarme",
        "title": "Aceite de pedidos com alarme",
        "blurb": "Alarme até aceitar, com prazo e estorno automático se passar do tempo.",
        "lead": "Todo pedido novo toca um alarme no painel até alguém aceitar, para nenhum pedido ficar esquecido.",
        "shots": [
            {"file": "aceite-popover", "kind": "compact",
             "title": "O aviso que não deixa passar pedido",
             "text": "Cada pedido aguardando aceite aparece no painel com cliente, valor, tipo e o prazo para responder. Você aceita ou recusa na hora.",
             "alt": "Aviso do painel: 1 pedido aguardando aceite, com valor, tipo, prazo e os botões Aceitar pedido e Recusar."},
            {"file": "aceite-kanban", "kind": "wide",
             "title": "Quadro de pedidos por etapa",
             "text": "No quadro, a coluna “Aguardando aceite” destaca o que ainda precisa de resposta. Os demais pedidos ficam organizados por etapa, e você arrasta de uma para outra.",
             "alt": "Quadro de pedidos com colunas Aguardando aceite, Agendado, Pendente e Ag. Pagamento, e um pedido com botões Aceitar e Recusar."},
        ],
        "steps": [
            ("O pedido chega", "Um pedido novo toca o alarme no painel. Balcão, cozinha e bar também podem aceitar."),
            ("A equipe aceita", "Alguém da equipe aceita e o pedido segue para o preparo."),
            ("Se passar do prazo", "Se você definiu um prazo de aceite e o pedido do chat não foi aceito a tempo, ele é cancelado, o cliente é avisado e o pagamento online é estornado."),
        ],
        "features": [
            "Alarme no painel até o pedido ser aceito",
            "Aceite pelo balcão, pela cozinha ou pelo bar",
            "Prazo de aceite definido por você",
            "Cancelamento automático, aviso ao cliente e estorno do pagamento online",
            "Pedidos feitos no PDV não disparam o alarme",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Para ouvir o alarme, ative o som no painel: enquanto estiver desligado, aparece o aviso “Som dos pedidos desligado” no topo, e basta tocar nele.",
        },
        "related": ["filas-cozinha-bar-entrega", "pagamentos", "marketplaces"],
    },

    "pdv": {
        "short": "PDV, mesas e caixa",
        "title": "PDV com mesas, comandas e caixa",
        "blurb": "Atendimento no salão e no balcão, com caixa e divisão de conta.",
        "tag": {"text": "Add-on · R$99/mês por filial", "kind": "addon"},
        "lead": "Atenda no salão e no balcão com mesas e comandas, controle o caixa e divida a conta, tudo no mesmo sistema que recebe os pedidos online.",
        "shots": [
            {"file": "pdv-terminal", "kind": "wide",
             "title": "Terminal de venda no balcão",
             "text": "Categorias, busca e cardápio com fotos de um lado, carrinho do outro. A barra do topo mostra o caixa aberto, o operador, o turno e atalhos de suprimento e sangria.",
             "alt": "Terminal do PDV com categorias, produtos com foto, carrinho vazio e barra com caixa aberto, suprimento e sangria."},
            {"file": "pdv-comandas", "kind": "wide",
             "title": "Mesas e comandas",
             "text": "Cada mesa abre a sua comanda. As mesas com conta aberta aparecem destacadas, com o número de comandas em andamento.",
             "alt": "Tela de mesas e comandas com as mesas numeradas e três mesas destacadas como abertas."},
            {"file": "pdv-relatorio", "kind": "wide",
             "title": "Relatório do PDV e sessões de caixa",
             "text": "Veja o total vendido por forma de pagamento (dinheiro, PIX e cartão), as sessões de caixa com o valor esperado e a lista de pedidos do período.",
             "alt": "Relatório do PDV com total vendido, valores em dinheiro, PIX e cartão, sessão de caixa aberta e lista de pedidos."},
            {"file": "pdv-taxas", "kind": "wide",
             "title": "Taxa de serviço e couvert",
             "text": "Configure por filial a taxa de serviço (em percentual ou valor fixo) e o couvert artístico. Elas entram automaticamente nos pedidos do PDV.",
             "alt": "Tela de taxa de serviço de 10% e couvert artístico de valor fixo de 5 reais."},
        ],
        "steps": [
            ("Ative o PDV", "É um add-on contratado por filial. Ao ativar no meio do ciclo, o valor proporcional é mostrado antes da confirmação."),
            ("Abra o caixa e atenda", "Informe o troco inicial e abra o caixa. Venda no balcão ou em mesas e comandas, com busca de produto e leitor de código de barras."),
            ("Feche a conta", "Aceite dinheiro (com troco calculado), maquininha e PIX, divida a conta em várias formas de pagamento, cobre couvert e taxa de serviço e imprima o recibo."),
            ("Feche o caixa", "Registre suprimento e sangria durante o turno e feche o caixa com relatório, inclusive às cegas, com conferência pelo administrador."),
        ],
        "features": [
            "Mesas e comandas, cadastradas por filial",
            "Venda no balcão com busca e leitor de código de barras",
            "Abertura e fechamento de caixa com relatório, inclusive às cegas",
            "Suprimento e sangria durante o turno",
            "Dinheiro com troco calculado, maquininha e PIX",
            "Divisão da conta em várias formas de pagamento",
            "Couvert e taxa de serviço, fixos ou em percentual",
            "Registro de consumo de funcionário",
            "Impressão de comandas e recibos direto na sua impressora local, com vias separadas para cozinha e bar",
            "Filas de cozinha, bar e entrega",
            "No combo com o Módulo Fiscal, libera o Estoque Geral gratuitamente",
        ],
        "related": ["garcom", "maquininha", "filas-cozinha-bar-entrega"],
        "segments": ["rede-de-restaurantes", "restaurante", "acai-lanchonete", "japones"],
    },

    "garcom": {
        "short": "Garçom no celular",
        "title": "Módulo Garçom: comandas pelo celular",
        "blurb": "O garçom lança o pedido na mesa e ele vai direto para a cozinha e o bar.",
        "tag": {"text": "Add-on · R$99/mês por filial", "kind": "addon"},
        "lead": "O garçom abre a comanda e lança os itens pelo celular, na mesa. O pedido segue direto para a fila da cozinha e do bar, e o caixa fecha a conta.",
        "shots": [
            {"file": "pdv-comandas", "kind": "wide",
             "title": "Mesas e comandas na palma da mão",
             "text": "O garçom vê as mesas da filial, abre uma comanda e lança os itens do cardápio, com adicionais e observações.",
             "alt": "Tela de mesas e comandas com as mesas numeradas e três mesas destacadas como abertas."},
            {"file": "fila-bar", "kind": "wide",
             "title": "O pedido chega na estação certa",
             "text": "Cada item vai para a fila da sua estação: bebidas para o bar, pratos para a cozinha. Sem papel e sem ida até o balcão.",
             "alt": "Tela Minha fila Bar com pedidos de bebidas de entrega e de mesas."},
        ],
        "steps": [
            ("Ative o Garçom na filial", "É um add-on de R$99/mês por filial e funciona junto com o PDV."),
            ("Cadastre os garçons", "Cada garçom recebe o próprio login com o papel de garçom. Dá para criar um garçom rápido direto pela tela de comandas."),
            ("Lance o pedido na mesa", "Pelo celular, o garçom abre a comanda, escolhe os itens e envia. Cozinha e bar recebem na hora."),
            ("O caixa fecha a conta", "O garçom não mexe no caixa: o fechamento, a divisão da conta e o pagamento ficam com quem opera o PDV."),
        ],
        "features": [
            "Mesas e comandas no celular do garçom",
            "Itens com adicionais e observações, iguais aos do cardápio",
            "Pedido enviado direto para as filas de cozinha e bar",
            "Login próprio para cada garçom, com papel de garçom",
            "Sem acesso ao caixa nem ao fechamento da conta",
            "Funciona no navegador do celular, sem instalar aplicativo",
        ],
        "note": {
            "title": "Requer o PDV",
            "text": "O Garçom depende do PDV na mesma filial: cancelar o PDV cancela também o Garçom. Os dois são cobrados na mesma fatura do plano.",
        },
        "related": ["pdv", "filas-cozinha-bar-entrega", "maquininha"],
        "segments": ["restaurante", "japones"],
    },

    "maquininha": {
        "short": "Maquininha integrada",
        "title": "Maquininha integrada ao PDV e ao totem",
        "blurb": "O valor sai do sistema direto para a maquininha, sem digitar.",
        "tag": {"text": "Add-on · R$60/mês por maquininha", "kind": "addon"},
        "lead": "O PDV e o totem enviam o valor da venda para a maquininha e recebem a confirmação do pagamento, sem digitar nada e sem erro de valor.",
        "steps": [
            ("Vincule a maquininha à filial", "Cadastre a maquininha Smart POS na filial pelo painel. Cada maquininha custa R$60/mês."),
            ("Cobre pelo sistema", "No PDV ou no totem, escolha cartão: o valor vai sozinho para a maquininha."),
            ("O cliente paga na máquina", "Aproximação, chip ou senha, como sempre. O sistema recebe a confirmação na hora."),
            ("Confira depois", "A tela de conciliação mostra as cobranças feitas na maquininha, para fechar o caixa sem surpresa."),
        ],
        "features": [
            "Valor enviado pelo sistema, sem digitação",
            "Confirmação do pagamento direto na venda",
            "Cartão no PDV, nas comandas e no totem",
            "Pix na maquininha do totem",
            "Várias maquininhas por filial",
            "Conciliação das cobranças feitas na maquininha",
        ],
        "note": {
            "title": "O que você precisa",
            "text": "O módulo PDV na filial e uma maquininha Smart POS compatível com o aplicativo ConnectTEF. As taxas da sua credenciadora são à parte e o dinheiro cai direto na sua conta da credenciadora.",
        },
        "related": ["pdv", "totem", "pagamentos"],
        "segments": ["hamburgueria", "acai-lanchonete"],
    },

    "totem": {
        "short": "Totem de autoatendimento",
        "title": "Totem de autoatendimento para pedir e pagar",
        "blurb": "O cliente pede e paga sozinho e retira por senha.",
        "tag": {"text": "Add-on · R$199/mês por filial", "kind": "addon"},
        "lead": "O cliente pede e paga sozinho no totem e retira o pedido por senha, com o mesmo cardápio e o mesmo painel da sua loja.",
        "shots": [
            {"file": "totem-inicio", "kind": "phone",
             "title": "Tela de início",
             "text": "O totem fica em tela cheia, com a sua marca, convidando o cliente a começar o pedido.",
             "alt": "Tela inicial do totem da loja de exemplo, com a frase Peça aqui, sem fila, e o botão Toque para começar."},
            {"file": "totem-cardapio", "kind": "phone",
             "title": "Escolha no cardápio",
             "text": "Categorias no topo, produtos em cartões e o total do pedido sempre visível.",
             "alt": "Cardápio do totem com categorias, produtos com preço e a barra do pedido com o total."},
            {"file": "totem-pagamento", "kind": "phone",
             "title": "Pagamento",
             "text": "Cartão, Pix ou pagamento no caixa, conforme o que você ligar em cada totem.",
             "alt": "Tela do totem perguntando como o cliente quer pagar, com as opções Cartão, Pix e Pagar no caixa."},
            {"file": "totem-senha", "kind": "phone",
             "title": "Senha de retirada",
             "text": "Cada pedido recebe uma senha. Quem paga no caixa informa a senha ao atendente, e o preparo começa depois do pagamento.",
             "alt": "Tela do totem com a senha 001 e a orientação para pagar no caixa."},
            {"file": "totem-painel", "kind": "wide",
             "title": "Totens no painel",
             "text": "Cadastre os totens de cada filial, gere o código de pareamento e crie o link do painel de senhas para a TV.",
             "alt": "Tela de totens no painel, com o endereço de instalação, um totem online e o painel de senhas."},
        ],
        "steps": [
            ("Ative o módulo na filial", "É um add-on de R$199/mês por filial, com até 3 totens em cada uma."),
            ("Instale e pareie o aparelho", "Abra o endereço do totem no navegador do aparelho, instale o app e informe o código gerado no painel."),
            ("O cliente pede e paga", "No cartão ou Pix, ou no caixa. O pedido só vai para a cozinha depois de pago."),
            ("Chame pela senha", "A TV do salão mostra o que está em preparo e o que está pronto."),
        ],
        "features": [
            "Pedido e pagamento sem atendente",
            "Cartão e Pix na maquininha do totem, ou pagamento no caixa",
            "Senha de retirada por filial e por dia",
            "Painel de senhas na TV, só com o número",
            "Mesmo cardápio, preços e estoque da loja",
            "Cupons de desconto também no totem",
            "NFC-e para quem tem o Módulo Fiscal",
        ],
        "note": {
            "title": "O que você precisa",
            "text": "Um aparelho com tela de toque (tablet, totem Android ou computador). Cartão no totem usa a maquininha integrada, de R$60/mês, que exige o módulo PDV na filial.",
        },
        "related": ["pdv", "filas-cozinha-bar-entrega", "pagamentos"],
        "segments": ["hamburgueria", "acai-lanchonete"],
    },

    "filas-cozinha-bar-entrega": {
        "short": "Filas de cozinha, bar e entrega",
        "title": "Fila de cozinha, bar e entrega",
        "blurb": "Cada estação vê só o que é dela, em uma fila feita para o celular.",
        "tag": {"text": "Incluído no PDV", "kind": "included"},
        "lead": "Cada estação vê só o que é dela, em uma fila feita para o celular, com avisos em tempo real.",
        "shots": [
            {"file": "fila-cozinha", "kind": "wide",
             "title": "A fila da cozinha",
             "text": "Cada cartão traz o tempo de espera, a forma de pagamento, os itens e o botão da próxima etapa: aceitar, marcar como pronto ou liberar para o entregador. Abas separam entregas, balcão e mesas, agendados e prontos.",
             "alt": "Tela Minha fila Cozinha, com abas Agora, Entregas, Balcão e mesas, Agendados e Prontos, e cartões de pedidos com botões de ação."},
            {"file": "fila-bar", "kind": "wide",
             "title": "A fila do bar",
             "text": "O bar vê só as bebidas dos pedidos, inclusive os de mesa e comanda, e acompanha o tempo de cada um.",
             "alt": "Tela Minha fila Bar com pedidos de bebidas de entrega e de mesas."},
            {"file": "fila-entrega", "kind": "wide",
             "title": "As entregas do entregador",
             "text": "O entregador vê suas entregas com valor e frete, liga para o cliente, abre o WhatsApp ou o mapa e marca quando saiu para a entrega.",
             "alt": "Tela Minhas entregas com a lista de pedidos, botões Ligar, WhatsApp e Mapa e o botão Saiu para entrega."},
        ],
        "steps": [
            ("O pedido vai para a fila certa", "Cozinha, bar e entrega enxergam apenas o que é responsabilidade de cada um. Cada categoria do cardápio é ligada a uma estação."),
            ("A equipe acompanha pelo celular", "A fila é feita para o celular, com avisos em tempo real a cada novo pedido."),
            ("A cozinha libera para a entrega", "Quando o pedido está pronto, a cozinha solta para o entregador. As entregas ficam no topo da fila."),
        ],
        "features": [
            "Filas separadas de cozinha, bar e entrega",
            "Cada pessoa vê só o que é da sua estação",
            "Interface pensada para o celular",
            "Avisos em tempo real",
            "Entregas no topo da fila",
            "Papéis de cozinha, bar e entrega para cada pessoa da equipe",
        ],
        "note": {
            "title": "Faz parte do PDV",
            "text": "As filas de cozinha, bar e entrega fazem parte do módulo PDV (R$99/mês por filial).",
        },
        "related": ["pdv", "equipe-permissoes", "aceite-de-pedidos"],
    },

    "equipe-permissoes": {
        "short": "Equipe e permissões",
        "title": "Equipe, papéis e permissões",
        "blurb": "Usuários por função, papéis personalizados e permissão por pessoa.",
        "lead": "Crie usuários para cada função da operação ou monte papéis personalizados, com as permissões que fizerem sentido para o seu negócio.",
        "shots": [
            {"file": "equipe-usuarios", "kind": "wide",
             "title": "Quem tem acesso",
             "text": "A lista mostra cada usuário com o seu tipo. Pelos atalhos ao lado você edita os dados e ajusta as permissões de cada pessoa.",
             "alt": "Lista de usuários da empresa com o tipo de cada um: cozinha, caixa, entrega, gerente de filial, administrador, garçom e bar."},
            {"file": "equipe-tipos", "kind": "wide",
             "title": "Tipos de usuário prontos e personalizados",
             "text": "O sistema já traz os tipos administrador, gerente de filial, caixa, cozinha, bar, entrega e garçom. Se precisar, crie um tipo próprio e marque as permissões que ele terá.",
             "alt": "Tela de tipos de usuário com os tipos padrão do sistema e o formulário para criar um novo tipo."},
        ],
        "steps": [
            ("Crie os usuários", "Cada pessoa da equipe recebe o próprio login."),
            ("Escolha o tipo", "Administrador, gerente de filial, caixa, cozinha, bar, entrega, garçom, ou um tipo personalizado com as permissões que você quiser."),
            ("Ajuste por pessoa, se precisar", "Além do tipo, dá para liberar ou bloquear uma permissão individual para cada usuário."),
        ],
        "features": [
            "Tipos prontos: administrador, gerente de filial, caixa, cozinha, bar, entrega e garçom",
            "Tipos personalizados com permissões sob medida",
            "Permissão individual por pessoa",
            "Controle de papéis por filial, em um painel unificado",
            "Registro das ações feitas no painel, para auditoria e suporte",
        ],
        "note": {
            "title": "Bom saber",
            "text": "O administrador responde pelas permissões que concede e deve remover o acesso de quem deixa a equipe.",
        },
        "segments": ["rede-de-restaurantes"],
        "related": ["pdv", "filas-cozinha-bar-entrega", "dashboard-relatorios"],
    },

    "dashboard-relatorios": {
        "short": "Dashboard e estoque",
        "title": "Dashboard, relatórios e controle de estoque",
        "blurb": "Pedidos do dia, faturamento e estoque em tempo real.",
        "lead": "Um painel em tempo real com pedidos do dia, faturamento e estoque, e relatórios de vendas por período para decidir com dados.",
        "shots": [
            {"file": "dashboard-resumo", "kind": "wide",
             "title": "O resumo do seu dia",
             "text": "Pedidos de hoje, receita, pedidos em preparo e total de pedidos, atualizados sozinhos, com a lista dos pedidos do dia logo abaixo. Quem está começando vê também um passo a passo de configuração.",
             "alt": "Dashboard com o resumo da loja, link do chat de pedidos, pedidos de hoje, receita, pedidos em preparo e lista de pedidos do dia."},
            {"file": "relatorio-pedidos", "kind": "wide",
             "title": "Relatório de pedidos",
             "text": "Filtre por período, filial, forma de pagamento e tipo. O relatório mostra o total de pedidos, a receita, o ticket médio e a principal forma de pagamento, e exporta em CSV e PDF.",
             "alt": "Relatório de pedidos com filtros, total de pedidos, receita, ticket médio e tabela de pedidos."},
            {"file": "estoque", "kind": "wide",
             "title": "Estoque por produto e por filial",
             "text": "Ative o controle nos produtos que quiser. A tela mostra a quantidade, o mínimo e o status de cada um, e destaca o que está com estoque baixo.",
             "alt": "Controle de estoque com produtos, quantidades, mínimos e status Baixo e OK."},
        ],
        "steps": [
            ("Acompanhe o dia", "Veja os pedidos, o faturamento e os pedidos pendentes do dia no painel, em tempo real."),
            ("Controle o estoque", "O estoque tem baixa automática a cada venda e avisa quando está baixo. Se a loja cancela um pedido, os itens voltam ao estoque automaticamente."),
            ("Consulte o histórico", "Cada ajuste de estoque fica registrado com o motivo, para você saber o que aconteceu."),
            ("Analise por período", "Consulte relatórios de vendas por período para entender o que está funcionando."),
        ],
        "features": [
            "Painel em tempo real com pedidos do dia e faturamento",
            "Comparativo de filiais: faturamento, pedidos, ticket médio, cancelados e variação de cada unidade",
            "Controle de estoque por produto e por filial, com baixa automática",
            "Aviso de estoque baixo e histórico de cada ajuste, com o motivo",
            "Relatórios de pedidos por período, filial, forma de pagamento e tipo",
            "Ticket médio e exportação em CSV e PDF",
            "Relatório de caixa no fechamento, quando você usa o PDV",
        ],
        "segments": ["rede-de-restaurantes"],
        "related": ["itens-vendidos", "carteira", "pdv"],
    },

    "itens-vendidos": {
        "short": "Itens vendidos",
        "title": "Itens vendidos e sugestões de venda",
        "blurb": "O que mais vende, com comparação e sugestões para vender mais.",
        "lead": "Veja o que mais vende por período, filial e canal, compare com o período anterior e receba sugestões para vender mais.",
        "shots": [
            {"file": "itens-graficos", "kind": "wide",
             "title": "Quando e onde você vende",
             "text": "Gráficos de vendas por dia, por canal, por categoria e por filial, e um mapa de calor que mostra em quais dias e horários a loja mais vende.",
             "alt": "Gráfico de vendas por dia, vendas por canal, categoria e filial, e mapa de calor por dia da semana e hora."},
            {"file": "itens-ranking", "kind": "wide",
             "title": "Ranking de produtos",
             "text": "Cada produto com quantidade, faturamento, participação nas vendas, pedidos, preço médio e data da última venda. Dá para buscar e ordenar.",
             "alt": "Ranking de produtos com quantidade vendida, faturamento, percentual, pedidos e preço médio."},
        ],
        "steps": [
            ("Escolha o recorte", "Filtre por período, filial, categoria e canal de venda."),
            ("Compare com o período anterior", "Veja o que cresceu e o que caiu em relação ao período anterior."),
            ("Aja nas sugestões", "Use as sugestões de venda, como combos e o melhor momento para divulgar, e acompanhe os avisos de vendas no sino do painel."),
            ("Exporte quando precisar", "Leve os números para uma planilha com a exportação em CSV."),
        ],
        "features": [
            "Itens mais vendidos por período, filial e canal",
            "Comparação com o período anterior",
            "Vendas por dia, por hora e por canal",
            "Sugestões para vender mais, com atalhos para criar cupom ou combo",
            "Avisos de vendas no sino do painel",
            "Exportação em CSV",
        ],
        "related": ["dashboard-relatorios", "cardapio-digital", "carteira"],
    },

    "carteira": {
        "short": "Carteira financeira",
        "title": "Carteira e gestão financeira",
        "blurb": "Extrato de cada venda, com taxas e valor líquido em tempo real.",
        "lead": "Acompanhe o extrato de cada venda, com as taxas e o valor líquido que você recebe, em tempo real.",
        "shots": [
            {"file": "carteira-extrato", "kind": "wide",
             "title": "Histórico de movimentações",
             "text": "Cada venda online vira um lançamento com data e valor. O botão “Ver Saldo” leva ao portal do parceiro de pagamento, onde ficam o saldo e o saque.",
             "alt": "Tela da carteira com o histórico de movimentações, listando cada venda com data e valor."},
        ],
        "steps": [
            ("A venda online é paga", "Cada pagamento online confirmado gera um lançamento na carteira da empresa."),
            ("Veja as taxas e o valor líquido", "O extrato mostra o valor líquido da venda, já descontadas as taxas do parceiro de pagamento e da plataforma."),
            ("Saldo e saque no parceiro", "Saldo e saque são consultados direto no portal do parceiro de pagamento, seguindo as regras e os prazos dele. O PIX fica disponível em D+1 e o cartão em D+2."),
        ],
        "features": [
            "Extrato de cada venda em tempo real",
            "Taxas e valor líquido visíveis, sem surpresa",
            "Em caso de estorno, as taxas correspondentes são revertidas na carteira",
            "Acesso rápido ao saldo e ao saque no portal do parceiro",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Pagamentos feitos direto à loja (dinheiro, maquininha, PIX ao receber) não passam pela carteira e ficam sob responsabilidade da empresa.",
        },
        "related": ["pagamentos", "financeiro", "nota-fiscal"],
    },

    "nota-fiscal": {
        "short": "Nota fiscal (NFC-e)",
        "title": "Emissão de nota fiscal (NFC-e) automática",
        "blurb": "Configure uma vez; a NFC-e sai sozinha a cada pagamento confirmado.",
        "tag": {"text": "Add-on · R$149/mês por filial", "kind": "addon"},
        "lead": "Configure seus dados fiscais uma vez. A partir daí, a NFC-e é emitida automaticamente assim que o pagamento do pedido é confirmado.",
        "shots": [
            {"file": "fiscal-dados", "kind": "wide",
             "title": "Dados fiscais, cadastrados uma vez",
             "text": "Informe os dados do emissor (razão social, endereço e inscrições) e, para emitir em produção, o CSC e o ID do token da NFC-e. Cada filial tem a sua configuração.",
             "alt": "Formulário de dados fiscais com razão social, endereço, inscrição e campos de CSC e ID do token."},
            {"file": "fiscal-notas", "kind": "wide",
             "title": "Notas emitidas",
             "text": "Cada nota aparece com status, chave de acesso e data de emissão, com as ações Consultar, Imprimir e Cancelar. Também dá para baixar o lote mensal para o seu escritório de contabilidade.",
             "alt": "Lista de notas fiscais com status Autorizada, chave de acesso, data e ações, e o bloco de lote mensal para o escritório."},
            {"file": "fiscal-controle", "kind": "wide",
             "title": "Controle de notas",
             "text": "Veja os pedidos pagos e a situação fiscal de cada um, filtre por período, canal, pagamento e filial e emita em lote os pedidos selecionados.",
             "alt": "Controle de notas fiscais com filtros e lista de pedidos pagos com a situação sem nota e a ação Emitir."},
        ],
        "steps": [
            ("Ative o Módulo Fiscal", "É um add-on contratado por filial, cobrado na mesma fatura do plano."),
            ("Configure uma única vez", "Informe Inscrição Estadual, regime tributário e certificado digital."),
            ("A nota é emitida sozinha", "Com o pagamento confirmado, a NFC-e é emitida automaticamente por filial, sem intervenção manual. Também é possível emitir direto no PDV ou em lote pelo Controle de notas."),
            ("Cancelamento junto com o pedido", "Se o pedido for cancelado dentro do prazo fiscal, a nota é cancelada junto."),
        ],
        "features": [
            "Emissão automática de NFC-e por filial",
            "Emissão direto no PDV ou em lote pelo Controle de notas",
            "Busca de notas e cancelamento dentro do prazo fiscal",
            "Lote mensal para o escritório de contabilidade",
            "CPF ou CNPJ na nota, quando o cliente pede",
            "Emissão feita por meio do provedor fiscal Focus NFe",
            "No combo com o PDV, libera o Estoque Geral gratuitamente",
        ],
        "note": {
            "title": "Responsabilidade fiscal",
            "text": "A empresa é responsável pela correção dos seus dados fiscais: regime tributário, inscrição estadual, certificado digital, credenciamento na Secretaria da Fazenda, tributação e cadastro fiscal dos produtos. Notas rejeitadas ou pendentes devem ser corrigidas pela empresa, e a emissão automática pode ser pausada após rejeições seguidas. O Veddi não presta consultoria contábil ou tributária.",
        },
        "segments": ["rede-de-restaurantes"],
        "related": ["pagamentos", "pdv", "estoque-geral"],
    },

    "financeiro": {
        "short": "Módulo Financeiro",
        "title": "Módulo Financeiro: contas, fluxo de caixa, DRE e impostos",
        "blurb": "Contas a pagar e a receber, conciliação bancária, fluxo de caixa e DRE.",
        "tag": {"text": "Add-on · R$49/mês por filial", "kind": "addon"},
        "lead": "Organize o dinheiro do restaurante: contas a pagar e a receber, recebíveis das vendas, conciliação bancária, fluxo de caixa, DRE e estimativa de impostos.",
        "steps": [
            ("Cadastre suas contas", "Banco, caixa de cada filial, conta do parceiro de pagamento, marketplaces, maquininhas e cartão da empresa, com saldo inicial. O plano de contas para restaurante já vem pronto."),
            ("As vendas viram recebíveis sozinhas", "Pagamentos online, maquininha, marketplaces e o caixa do PDV viram recebíveis previstos, com taxa e data de cada meio. Compras do estoque viram contas a pagar."),
            ("Concilie com o extrato do banco", "Importe o extrato em OFX ou CSV. O sistema casa os lançamentos sozinho, sugere o resto e aprende com as suas regras."),
            ("Feche o mês com o contador", "Veja fluxo de caixa e DRE, confira a estimativa de impostos e envie ao contador o pacote do mês."),
        ],
        "features": [
            "Contas a pagar e a receber, com parcelas, anexos e recorrência (aluguel, salários, energia)",
            "Compras do Estoque Geral viram contas a pagar, com as parcelas da nota",
            "Recebíveis automáticos de PIX, cartão online, maquininha, marketplaces e dinheiro do caixa",
            "Repasses dos marketplaces conferidos com as vendas",
            "Conciliação bancária por OFX ou CSV, com casamento automático e regras",
            "Fluxo de caixa realizado e previsto, por dia, semana ou mês",
            "DRE por competência ou caixa, por filial ou consolidado",
            "Painel com saldos, vencimentos, CMV e margem",
            "Estimativa de impostos (Simples Nacional e MEI) com provisão do DAS",
            "Pacote mensal para o contador e acesso de contador só para leitura",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Os impostos calculados pelo módulo são uma estimativa para planejamento e provisão. Quem apura e declara é o seu contador. O Veddi não presta consultoria contábil ou tributária.",
        },
        "related": ["carteira", "estoque-geral", "dashboard-relatorios"],
    },

    "estoque-geral": {
        "short": "Estoque Geral",
        "title": "Estoque Geral: insumos, fichas técnicas, NF-e e CMV",
        "blurb": "Controle ingredientes, embalagens, compras por XML, contagem e custo real.",
        "tag": {"text": "Add-on · R$49/mês por filial · Grátis com PDV + Fiscal", "kind": "addon"},
        "lead": "Controle insumos e embalagens com fichas técnicas, importação de XML NF-e, contagem pelo celular, lista de compras e CMV real × teórico.",
        "shots": [
            {"file": "estoque", "kind": "wide",
             "title": "Insumos e revenda no mesmo painel",
             "text": "Acompanhe saldo por filial, estoque mínimo, ideal e alertas automáticos. O Estoque Geral se integra diretamente ao cardápio, ao PDV e aos pedidos online.",
             "alt": "Tela de controle de estoque do painel Veddi com produtos, quantidades, mínimos e status de alerta."},
        ],
        "steps": [
            ("Cadastre insumos ou use uma lista pronta", "Comece em minutos com kits prontos por segmento (hamburgueria, pizzaria, embalagens, limpeza) ou importe sua planilha CSV."),
            ("Monte as fichas técnicas", "Vincule cada produto e adicional aos insumos consumidos, separando regras de viagem e salão e embalagens por pedido."),
            ("Lance entradas por XML ou leitor", "Importe XML de NF-e (ou receba automaticamente pela Focus NFe) e confira com leitor USB, Bluetooth ou câmera do celular."),
            ("Acompanhe compras, perdas e CMV", "Gere a lista de compras por fornecedor no WhatsApp, faça contagens cegas e compare CMV real × teórico e margem por produto."),
        ],
        "features": [
            "Cadastro de insumos (ingredientes, embalagens, descartáveis e limpeza) por filial",
            "Fichas técnicas por produto, adicional e contexto (viagem ou salão), com cópia em lote",
            "Baixa automática de insumos a cada pedido no chat, PDV, totem e marketplaces",
            "Auto-pausa opcional de produtos quando um insumo crítico zera",
            "Importação de XML NF-e, conferência por código de barras e atualização do custo médio",
            "Contagem física (inclusive cega), registro de perdas e transferência entre filiais",
            "Lista de compras automática por fornecedor com envio por WhatsApp",
            "Relatório de consumo, perdas, margem por produto e CMV real × teórico (com exportação CSV)",
            "R$49/mês por filial, ou grátis na filial com PDV + Módulo Fiscal",
        ],
        "note": {
            "title": "Grátis no combo PDV + Fiscal",
            "text": "Filiais com os módulos PDV e Nota Fiscal ativos têm acesso gratuito ao Estoque Geral — basta ativar em Assinatura ou Ajustes de Estoque.",
        },
        "segments": ["rede-de-restaurantes"],
        "related": ["financeiro", "pdv", "nota-fiscal"],
    },

    "marketplaces": {
        "short": "iFood, 99Food e Keeta",
        "title": "Integração com iFood, 99Food e Keeta",
        "blurb": "Pedidos dos marketplaces no mesmo painel do seu link.",
        "lead": "Receba os pedidos do iFood, da 99Food e da Keeta no mesmo painel do seu link e do PDV, sem ficar trocando de tablet.",
        "shots": [
            {"file": "marketplaces-integracoes", "kind": "wide",
             "title": "Integrações no painel",
             "text": "A página de Integrações mostra o status de cada marketplace e leva à configuração por filial. Quando uma plataforma nova for liberada, ela entra aqui.",
             "alt": "Página de integrações do painel com os cards do iFood e da 99Food, ambos com a opção Configurar, e o aviso de mais integrações em breve."},
        ],
        "steps": [
            ("Conecte a loja de cada filial", "Você autoriza a conexão, filial a filial, e pode desconectar a qualquer momento. A conexão depende da aprovação de cada marketplace."),
            ("Receba tudo no mesmo painel", "Os pedidos do iFood, da 99Food e da Keeta caem junto com os do seu link e do PDV. Aceite e etapas do pedido são feitos direto pelo Veddi."),
            ("Cardápio e pausas sincronizados", "Cardápio, horários e pausas ficam alinhados entre o Veddi e os marketplaces: a pausa de um produto ou da loja vale nos dois lados."),
        ],
        "features": [
            "Pedidos do iFood, da 99Food e da Keeta no painel do Veddi",
            "Aceite, status, cardápio e pausas sincronizados",
            "Você escolhe em quais marketplaces cada produto aparece",
            "Conexão por filial, que você controla",
            "Incluída no plano, sem add-on",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Os pedidos de cada marketplace seguem as regras de aceite, cancelamento, pagamento e repasse da própria plataforma.",
        },
        "segments": ["rede-de-restaurantes"],
        "related": ["aceite-de-pedidos", "agendamento-pausas", "cardapio-digital"],
    },

    "whatsapp": {
        "short": "Pedidos pelo WhatsApp",
        "title": "Pedidos pelo WhatsApp, por conversa",
        "blurb": "O cliente pede conversando no WhatsApp e o sistema entende o pedido.",
        "tag": {"text": "Em desenvolvimento", "kind": "soon"},
        "lead": "Em desenvolvimento: o cliente faz o pedido conversando no WhatsApp e o sistema entende, monta o pedido e manda direto para o seu painel.",
        "steps_title": "Como vai funcionar",
        "steps": [
            ("O cliente chama no WhatsApp", "Ele escreve do jeito dele, como faria com um atendente: “quero duas pizzas grandes, uma calabresa e uma marguerita”."),
            ("O sistema entende e monta o pedido", "O atendimento consulta o seu cardápio, os preços, os adicionais, a taxa de entrega e os cupons, e tira as dúvidas do cliente."),
            ("O cliente confirma o resumo", "Antes de fechar, o cliente recebe o resumo com itens, valores e forma de pagamento para confirmar."),
            ("O pedido cai no seu painel", "O pedido entra no Veddi como os do seu link, com aceite, alarme, impressão e acompanhamento de cada etapa."),
        ],
        "features": [
            "Pedido feito por conversa no WhatsApp, sem o cliente sair do app",
            "Entende o pedido escrito do jeito do cliente e pergunta o que faltar",
            "Preços, adicionais, taxa de entrega e cupons sempre do seu cardápio no Veddi",
            "Resumo do pedido confirmado pelo cliente antes de fechar",
            "Pagamento na entrega ou PIX online",
            "Pedidos no mesmo painel do link, do PDV e dos marketplaces",
        ],
        "note": {
            "title": "Bom saber",
            "text": "A integração ainda está em desenvolvimento e os recursos podem mudar até o lançamento. Fale com a gente para entrar na lista e ser avisado quando estiver disponível.",
        },
        "cta": {"text": "Quero entrar na lista", "href": WHATSAPP + "?text=Ol%C3%A1,%20quero%20saber%20quando%20os%20pedidos%20pelo%20WhatsApp%20estiverem%20dispon%C3%ADveis", "external": True},
        "related": ["link-de-pedidos", "aceite-de-pedidos", "marketplaces"],
    },
}
