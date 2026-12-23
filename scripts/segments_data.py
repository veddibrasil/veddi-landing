# -*- coding: utf-8 -*-
"""Páginas por tipo de negócio (/segmentos/<slug>.html).

Mesmas regras de modules_data.py: só recursos que existem no sistema, sem números,
clientes ou depoimentos inventados. Preços vêm de PRICES (iguais ao config do sistema).
"""

# Preços mensais (R$). Base: plano VEDDI com 1 filial. Add-ons por filial; maquininha por aparelho.
PRICES = {
    "base": 99,
    "branch": 79,
    "pdv": 99,
    "fiscal": 149,
    "garcom": 99,
    "estoque": 49,
    "financeiro": 49,
    "totem": 199,
    "maquininha": 60,
}

ACTIVATION_FEE = 99  # taxa única de ativação, cobrada na primeira mensalidade
TRIAL_DAYS = 7
MODULE_TRIAL_DAYS = 14  # teste grátis opcional de um módulo elegível, iniciado em Assinatura (uma vez por empresa e módulo)
# Data em que a tabela de preços foi conferida com o sistema (aparece em /precos.html).
# Atualize ao mudar PRICES, ACTIVATION_FEE ou TRIAL_DAYS.
PRICES_UPDATED = "2026-12-23"

LABELS = {
    "base": "Plano Veddi (1 filial, pedidos ilimitados)",
    "pdv": "PDV com mesas, comandas e caixa",
    "fiscal": "Módulo Fiscal (NFC-e automática)",
    "garcom": "Módulo Garçom",
    "estoque": "Estoque Geral",
    "financeiro": "Módulo Financeiro",
    "totem": "Totem de autoatendimento",
    "maquininha": "Maquininha integrada (1 aparelho)",
}

# Catálogo público de planos e add-ons. Fonte única para o JSON-LD de ofertas da home,
# o llms.txt, o index.md e a ferramenta WebMCP (assets/js/main.js). Os preços vêm de PRICES.
#   key       chave em PRICES
#   name      nome da oferta
#   unit      período de cobrança
#   module    slug da página do módulo (None = sem página própria)
#   requires  add-on obrigatório na filial
#   note      descrição curta (JSON-LD e listas para agentes)
PLANS = [
    {"key": "base", "name": "Plano Veddi", "unit": "mês", "module": None, "requires": None,
     "note": f"1 filial inclusa e R${PRICES['branch']}/mês por filial a mais, sem limite. Pedidos ilimitados, sem comissão por pedido."},
    {"key": "pdv", "name": "PDV", "unit": "mês por filial", "module": "pdv", "requires": None,
     "note": "Mesas, comandas, caixa e divisão de pagamento."},
    {"key": "garcom", "name": "Módulo Garçom", "unit": "mês por filial", "module": "garcom", "requires": "pdv",
     "note": "O garçom lança os pedidos na mesa pelo celular."},
    {"key": "fiscal", "name": "Módulo Fiscal", "unit": "mês por filial", "module": "nota-fiscal", "requires": None,
     "note": "Emissão automática de NFC-e a cada pagamento confirmado."},
    {"key": "estoque", "name": "Módulo Estoque Geral", "unit": "mês por filial", "module": "estoque-geral", "requires": None,
     "note": "Insumos, fichas técnicas, entrada por XML NF-e, lista de compras e CMV. Grátis na filial com PDV + Módulo Fiscal."},
    {"key": "financeiro", "name": "Módulo Financeiro", "unit": "mês por filial", "module": "financeiro", "requires": None,
     "note": "Contas a pagar e a receber, conciliação bancária, fluxo de caixa, DRE e estimativa de impostos."},
    {"key": "totem", "name": "Módulo Totem", "unit": "mês por filial", "module": "totem", "requires": None,
     "note": "Totem de autoatendimento, até 3 aparelhos por filial, com painel de senhas."},
    {"key": "maquininha", "name": "Maquininha integrada", "unit": "mês por maquininha", "module": "maquininha", "requires": "pdv",
     "note": "O valor sai do PDV ou do totem direto para a maquininha."},
]

# Combos de exemplo usados na landing e nas páginas de segmento.
COMBOS = {
    "delivery": {"name": "Delivery próprio", "items": ["base"]},
    "balcao": {"name": "Delivery + balcão", "items": ["base", "pdv"]},
    "completo": {"name": "Restaurante completo", "items": ["base", "pdv", "garcom", "fiscal"], "free": ["estoque"]},
    "autoatendimento": {"name": "Autoatendimento", "items": ["base", "pdv", "totem", "maquininha"]},
    "balcao_nota": {"name": "Delivery + balcão com nota", "items": ["base", "pdv", "fiscal"], "free": ["estoque"]},
    "salao": {"name": "Salão com garçom", "items": ["base", "pdv", "garcom"]},
}


def combo_total(key):
    return sum(PRICES[i] for i in COMBOS[key]["items"])


ICON_PIZZA = [
    '<circle cx="12" cy="12" r="9"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M12 3v9"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M12 12l6.364 6.364"/>',
    '<circle cx="8.5" cy="9" r="1.2" fill="currentColor" stroke="none"/>',
    '<circle cx="15" cy="10.5" r="1.2" fill="currentColor" stroke="none"/>',
    '<circle cx="10" cy="16" r="1.2" fill="currentColor" stroke="none"/>',
]
ICON_BURGER = [
    '<path stroke-linecap="round" stroke-linejoin="round" d="M5 9a7 7 0 0 1 14 0H5z"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M3 12.5h18"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M3 15.5c1.5-.6 1.5.6 3 0s1.5.6 3 0 1.5.6 3 0 1.5.6 3 0 1.5.6 3 0"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M4 18h16v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2z"/>',
]
ICON_RESTAURANT = [
    '<path stroke-linecap="round" stroke-linejoin="round" d="M6 3v4M8 3v4M10 3v4a2 2 0 0 1-4 0V7M8 8.5V21"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M17 3c0 0 3 2.5 3 7h-3V21"/>',
]
ICON_HEART = [
    '<path stroke-linecap="round" stroke-linejoin="round" d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z"/>',
]
ICON_SUSHI = [
    '<path stroke-linecap="round" stroke-linejoin="round" d="M4 13h16"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M4 13Q12 22 20 13"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M9 4l-1 9"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M15 4l1 9"/>',
]
ICON_CUP = [
    '<path stroke-linecap="round" stroke-linejoin="round" d="M7 8h10l-1.5 12a1.5 1.5 0 0 1-1.5 1.5h-4A1.5 1.5 0 0 1 8.5 20L7 8z"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M5.5 8h13"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M14.5 8V4M14.5 4l3-1.5"/>',
]

ICON_NETWORK = [
    '<rect x="9" y="3" width="6" height="5" rx="1"/>',
    '<rect x="2.5" y="16" width="6" height="5" rx="1"/>',
    '<rect x="15.5" y="16" width="6" height="5" rx="1"/>',
    '<path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4M5.5 16v-4h13v4"/>',
]

NETWORK_SLUG = "rede-de-restaurantes"

# Conteúdo da página de redes. Tudo conferido no sistema (10/12):
# painel/relatórios com filtro por filial, comparativo de filiais no dashboard (2+ filiais ativas),
# cardápio da rede com branch_product por filial (preço único no produto), papéis presos à filial
# (User::lockedBranchId), fiscal por filial, cópia de cardápio, transferência de insumos (Estoque Geral).
NETWORK = {
    "pains": [
        ("Um sistema para cada loja", "Cada unidade com o seu tablet, o seu login e a sua senha. Para saber como foi o dia, você liga para cada gerente."),
        ("Cardápio desencontrado", "O preço muda numa loja e fica velho na outra. Produto novo é cadastrado de novo em cada lugar."),
        ("Mês fechado na planilha", "Para comparar as filiais, alguém junta relatórios de sistemas diferentes e confere tudo na mão."),
    ],
    "matrix": {
        "rede": [
            "Painel de pedidos com todas as filiais e todos os canais",
            "Cardápio: produtos, categorias, preços, fotos e opções",
            "Usuários, tipos de usuário e permissões",
            "Relatórios, comparativo de filiais e carteira",
            "Um link de pedidos para a marca, em que o cliente escolhe a unidade",
        ],
        "filial": [
            "Horário de funcionamento, pausas e área de entrega com frete",
            "O que vende do cardápio e o estoque de cada produto",
            "Caixa, impressoras, mesas e taxa de serviço",
            "Formas de pagamento por canal, maquininha e totem",
            "Nota fiscal com o CNPJ da filial",
            "Loja própria no iFood, na 99Food e na Keeta",
        ],
    },
    "shots": [
        {"file": "rede-comparativo", "kind": "wide",
         "title": "Comparativo de filiais no dashboard",
         "text": "Faturamento, pedidos, ticket médio, cancelados e a participação de cada filial em hoje, 7 ou 30 dias, com a variação contra o período anterior. A rede toda fica na última linha.",
         "alt": "Card Comparativo de filiais no dashboard com as filiais Centro, Zona Norte e Shopping Sul, faturamento, pedidos, ticket médio, cancelados e variação."},
        {"file": "rede-relatorio", "kind": "wide",
         "title": "Relatório da rede, ou de uma filial só",
         "text": "Todos os pedidos da rede numa tabela, com a filial de cada um. Filtre por filial, período, pagamento e tipo, e exporte em CSV ou PDF.",
         "alt": "Relatório de pedidos com filtro de filial em Todas, total de pedidos, receita, ticket médio e pedidos das filiais Centro, Zona Norte e Shopping Sul."},
    ],
    "flow": [
        ("O cliente abre o link da marca", "Ele escolhe a unidade. Se ela estiver fechada ou pausada naquele momento, o pedido não passa."),
        ("O pedido cai na filial certa", "Alarme, aceite e fila da cozinha daquela unidade, com o prefixo dela no número do pedido."),
        ("A filial prepara e entrega", "Com o caixa, a impressora e a nota fiscal da própria filial."),
        ("Você acompanha tudo junto", "O pedido entra no painel e nos relatórios da rede, ao lado das outras filiais."),
    ],
    "roles": [
        ("Dono e administrador", "Vê e configura todas as filiais, os relatórios da rede e o comparativo de filiais."),
        ("Gerente de filial", "Cuida da própria unidade e vê os pedidos, o caixa e os relatórios só dela."),
        ("Equipe da loja", "Caixa, cozinha, bar, entrega e garçom abrem direto na sua tela, só com os pedidos da filial onde trabalham."),
    ],
    "open_branch": [
        ("Crie a filial", "Endereço, horário e entrega. O valor proporcional da filial nova aparece antes de você confirmar."),
        ("Copie o cardápio", "Traga os produtos de uma filial que já funciona, em vez de cadastrar tudo de novo."),
        ("Siga o guia", "O guia de primeiros passos mostra o que falta configurar para começar a vender."),
    ],
    "price_rows": [2, 3, 5, 10],
    "compare": [
        ("Ver como foi o dia", "Abrir sistema por sistema", "Um painel com todas as filiais"),
        ("Cadastrar um produto novo", "Em cada loja", "Uma vez, e cada filial escolhe se vende"),
        ("Comparar as filiais", "Planilha montada na mão", "Comparativo pronto no dashboard"),
        ("Abrir uma loja nova", "Nova contratação e novo cadastro", "R$79/mês e cardápio copiado"),
        ("Acesso da equipe", "Um login em cada sistema", "Um login, preso à filial certa"),
        ("Comissão no seu link", "Depende do sistema", "0%"),
    ],
}

# Cada segmento:
#   short     nome no card da landing e no rodapé
#   card      frase do card na landing
#   title     <title> (com a palavra-chave principal)
#   h1, lead  topo da página
#   shot      tela real do sistema (assets/images/modulos)
#   wins      [(título, texto)]  -> "O que muda na sua operação"
#   features  [str]              -> "Recursos que mais ajudam"
#   modules   [slug]             -> cards de módulos recomendados
#   combos    [chave de COMBOS]  -> quanto custa
#   faq       [(pergunta, resposta)]
SEGMENTS = {
    # Página própria (rede_page em build_modulos.py): só usa short, icon, card, title, description,
    # h1, lead, modules e faq daqui; o resto do conteúdo fica em NETWORK.
    "rede-de-restaurantes": {
        "short": "Rede de restaurantes",
        "icon": ICON_NETWORK,
        "featured": True,
        "card": "Várias filiais em um painel só: pedidos, cardápio, equipe e relatórios da rede, com R$79 por filial a mais.",
        "title": "Sistema para Rede de Restaurantes e Filiais | Veddi",
        "description": "Sistema para rede de restaurantes: pedidos, cardápio, equipe e relatórios de todas as filiais em um painel. R$79 por filial a mais, sem comissão. Teste grátis.",
        "h1": "Sistema para rede de restaurantes: todas as filiais em uma tela",
        "lead": "Pedidos do link, do balcão, do totem, do iFood, da 99Food e da Keeta de todas as unidades chegam no mesmo painel. Cada filial tem horário, entrega, caixa e nota fiscal próprios, e cada filial a mais custa R$79 por mês, sem limite.",
        "modules": ["equipe-permissoes", "dashboard-relatorios", "estoque-geral", "nota-fiscal", "marketplaces", "pdv"],
        "faq": [
            ("Quanto custa o Veddi para uma rede?", "O plano custa R$99 por mês com 1 filial e R$79 por mês a cada filial a mais, sem limite de filiais e sem comissão por pedido. Os add-ons, como PDV e Fiscal, são contratados por filial. Com 5 filiais, o plano fica em R$415 por mês."),
            ("Consigo ver todas as filiais juntas?", "Sim. O painel de pedidos mostra todas as filiais, e o dashboard tem o comparativo de filiais, com faturamento, pedidos, ticket médio e cancelados de cada unidade em hoje, 7 ou 30 dias, contra o período anterior. Os relatórios também filtram por filial."),
            ("Cada filial pode vender um cardápio diferente?", "O cardápio é da rede: você cadastra o produto uma vez, com o mesmo preço, e cada filial escolhe o que vende e controla o próprio estoque. Uma filial também pode pausar um produto sem mexer nas outras."),
            ("Cada filial emite nota com o próprio CNPJ?", "Sim. Com o módulo Fiscal, a configuração fiscal é feita por filial, com o CNPJ e o certificado de cada unidade."),
            ("O gerente de uma filial vê os números das outras?", "Não. O gerente de filial e a equipe ficam presos à unidade onde trabalham, nos pedidos, nos relatórios e no caixa. Só o administrador vê a rede inteira."),
            ("Dá para conectar o iFood de cada filial?", "Sim. Cada filial conecta a própria loja do iFood, da 99Food e da Keeta, e os pedidos caem no mesmo painel, sem add-on. A conexão depende da aprovação de cada plataforma."),
            ("Funciona para franquia?", "O Veddi foi feito para redes do mesmo dono, em que uma empresa administra todas as filiais. Se cada franqueado precisa da própria empresa e do próprio acesso separado da marca, fale com a gente antes de contratar."),
        ],
    },

    "pizzaria": {
        "short": "Pizzaria",
        "icon": ICON_PIZZA,
        "card": "Tamanhos, bordas e adicionais, frete por bairro e pedidos agendados para a noite toda.",
        "title": "Sistema para Pizzaria com Delivery, Cardápio e PDV | Veddi",
        "description": "Sistema para pizzaria: cardápio digital com tamanhos e bordas, delivery com frete automático, PIX confirmado sozinho, PDV e NFC-e. Sem comissão. Teste 7 dias grátis.",
        "h1": "Sistema para pizzaria: delivery próprio, sem comissão",
        "lead": "Receba pedidos de pizza pelo seu link, com tamanhos, bordas e adicionais, frete calculado sozinho e pagamento PIX confirmado na hora. iFood, 99Food e Keeta caem no mesmo painel.",
        "shot": {"file": "entrega-bairros", "kind": "wide",
                 "title": "Frete por bairro, distância ou área no mapa",
                 "text": "Cadastre a taxa de cada bairro, o pedido mínimo e o frete grátis acima de um valor. O cliente vê o frete certo antes de pagar.",
                 "alt": "Tela de configuração de entrega da filial com bairros e taxas."},
        "wins": [
            ("Pedido completo, sem ligação", "Tamanho, borda e adicionais entram como opções do produto. O cliente monta a pizza no celular e o pedido chega certo na cozinha."),
            ("Pico de sexta sem caos", "O alarme toca até alguém aceitar, a cozinha vê a fila no celular e as entregas ficam no topo."),
            ("Agendado para mais tarde", "O cliente agenda o pedido mesmo com a loja fechada, e você planeja o forno."),
            ("Marketplace sem trocar de tablet", "Pedidos do iFood, da 99Food e da Keeta chegam no mesmo painel do seu link."),
        ],
        "features": [
            "Tamanhos, bordas e adicionais como grupos de opções",
            "Frete por bairro, distância ou área desenhada no mapa",
            "PIX e cartão online com confirmação automática",
            "Pagamento na entrega: dinheiro, maquininha ou PIX",
            "Cupons de frete grátis e desconto",
            "Fila da cozinha e do entregador no celular",
        ],
        "modules": ["delivery-retirada", "aceite-de-pedidos", "filas-cozinha-bar-entrega"],
        "combos": ["delivery", "balcao_nota"],
        "faq": [
            ("Dá para vender pizza por tamanho e com borda recheada?", "Sim. Cada pizza tem grupos de opções, como tamanho, borda e adicionais, cada um com o seu preço. O total é calculado no sistema."),
            ("O frete é calculado automaticamente?", "Sim. Você escolhe por filial se o frete é fixo, por bairro, por distância ou por uma área desenhada no mapa, com pedido mínimo e frete grátis acima de um valor."),
            ("Recebo os pedidos do iFood junto?", "Sim. Você conecta a loja de cada filial e os pedidos do iFood, da 99Food e da Keeta caem no mesmo painel, sem add-on. A conexão depende da aprovação de cada plataforma."),
        ],
    },

    "hamburgueria": {
        "short": "Hamburgueria",
        "icon": ICON_BURGER,
        "card": "Ponto da carne, adicionais e totem para o cliente pedir sozinho no balcão.",
        "title": "Sistema para Hamburgueria com Delivery, Totem e PDV | Veddi",
        "description": "Sistema para hamburgueria: cardápio com ponto da carne e adicionais, delivery sem comissão, totem de autoatendimento, PDV e fila da cozinha. Teste 7 dias grátis.",
        "h1": "Sistema para hamburgueria: do delivery ao totem",
        "lead": "Ponto da carne, adicionais e observações entram no pedido sem erro. Venda pelo seu link, no balcão e no totem de autoatendimento, com a cozinha vendo tudo na mesma fila.",
        "shot": {"file": "cardapio-chat", "kind": "phone",
                 "title": "O cliente monta o burger no celular",
                 "text": "Categorias, fotos e o botão Adicionar. Nos itens com complementos aparecem as opções, como ponto da carne e adicionais.",
                 "alt": "Cardápio no celular do cliente, com fotos dos hambúrgueres, preços e botão Adicionar."},
        "wins": [
            ("Adicional cobrado certo", "Cada adicional tem preço próprio e entra no total sozinho. Nada de esquecer o bacon extra na conta."),
            ("Fila menor no balcão", "Com o totem, o cliente pede e paga sozinho e retira pela senha que aparece na TV."),
            ("Cozinha organizada", "Pedido do link, do balcão, do totem e do iFood na mesma fila, com o tempo de espera de cada um."),
            ("Acabou o pão? Pausa na hora", "A cozinha pausa o produto e ele sai do link, do PDV e do totem ao mesmo tempo."),
        ],
        "features": [
            "Ponto da carne, adicionais e observações por item",
            "Totem com senha de retirada e painel de senhas na TV",
            "Maquininha integrada: valor enviado sem digitar",
            "Fila da cozinha e do bar no celular",
            "Pausa de produto pela cozinha",
            "Itens mais vendidos e horários de pico",
        ],
        "modules": ["totem", "maquininha", "itens-vendidos"],
        "combos": ["delivery", "autoatendimento"],
        "faq": [
            ("O totem funciona em qualquer tablet?", "O totem roda no navegador de um aparelho com tela de toque, como tablet, totem Android ou computador. Para cartão no totem é preciso a maquininha integrada, que exige o PDV na filial."),
            ("O pedido do totem vai direto para a cozinha?", "Vai depois de pago. No cartão ou Pix, o preparo começa quando o pagamento é confirmado; quem escolhe pagar no caixa informa a senha ao atendente."),
            ("Consigo ver quais burgers vendem mais?", "Sim. O relatório de itens vendidos mostra o ranking por período, filial e canal, com comparação e mapa de calor por dia e hora."),
        ],
    },

    "restaurante": {
        "short": "Restaurante e marmitaria",
        "icon": ICON_RESTAURANT,
        "card": "Salão com mesas e garçom, marmitas no delivery, nota fiscal e custo real dos insumos.",
        "title": "Sistema para Restaurante com Comanda, Garçom e NFC-e | Veddi",
        "description": "Sistema para restaurante e marmitaria: mesas e comandas, garçom no celular, caixa, NFC-e automática, estoque de insumos e delivery próprio. Teste grátis.",
        "h1": "Sistema para restaurante e marmitaria: salão e delivery juntos",
        "lead": "Mesas e comandas no salão, garçom lançando pelo celular, marmitas no delivery e nota fiscal emitida sozinha. Tudo no mesmo sistema e no mesmo caixa.",
        "shot": {"file": "pdv-comandas", "kind": "wide",
                 "title": "Mesas e comandas",
                 "text": "Cada mesa abre a sua comanda. As mesas com conta aberta aparecem destacadas, com o número de comandas em andamento.",
                 "alt": "Tela de mesas e comandas com as mesas numeradas e três mesas destacadas como abertas."},
        "wins": [
            ("Garçom sem bloquinho", "O garçom lança o pedido na mesa pelo celular e ele chega na cozinha e no bar na hora."),
            ("Conta fechada sem briga", "Divida a conta em várias formas de pagamento, com couvert e taxa de serviço calculados."),
            ("Caixa que fecha", "Abertura, sangria, suprimento e fechamento às cegas, com conferência pelo administrador."),
            ("Custo real do prato", "Com o Estoque Geral, as fichas técnicas baixam os insumos a cada venda e mostram o CMV."),
        ],
        "features": [
            "Mesas e comandas por filial",
            "Garçom no celular, sem acesso ao caixa",
            "Divisão da conta, couvert e taxa de serviço",
            "NFC-e automática a cada pagamento confirmado",
            "Estoque de insumos, fichas técnicas e CMV",
            "Pausa da marmita quando acabar, no link e no PDV",
        ],
        "modules": ["pdv", "garcom", "nota-fiscal"],
        "combos": ["salao", "completo"],
        "faq": [
            ("O garçom pode fechar a conta?", "Não. O garçom abre comandas e lança itens; o fechamento, a divisão da conta e o pagamento ficam com quem opera o caixa no PDV."),
            ("A nota fiscal sai sozinha?", "Com o Módulo Fiscal, a NFC-e é emitida automaticamente quando o pagamento é confirmado. Você também pode emitir direto no PDV ou em lote. Os dados fiscais são de responsabilidade da empresa."),
            ("O Estoque Geral é cobrado à parte?", "Custa R$49 por mês por filial, mas sai grátis na filial que tem PDV e Módulo Fiscal."),
        ],
    },

    "comida-caseira": {
        "short": "Comida caseira e saudável",
        "icon": ICON_HEART,
        "card": "Venda pelo link no WhatsApp e no Instagram, com encomendas agendadas e PIX automático.",
        "title": "Cardápio Digital para Comida Caseira e Saudável | Veddi",
        "description": "Cardápio digital para comida caseira, fit e congelados: venda pelo link no WhatsApp e Instagram, encomendas agendadas e PIX automático. Sem comissão.",
        "h1": "Cardápio digital para comida caseira, fit e congelados",
        "lead": "Troque o pedido anotado no WhatsApp por um link com seu cardápio. O cliente escolhe, agenda a entrega e paga por PIX, e o pedido chega organizado no seu painel.",
        "shot": {"file": "link-chat", "kind": "wide",
                 "title": "Seu link de pedidos",
                 "text": "Sua marca e destaques de um lado, o pedido como numa conversa do outro. O cliente pede sem baixar aplicativo nem criar conta.",
                 "alt": "Página do chat de pedidos com a marca da loja e a escolha de filial."},
        "wins": [
            ("Chega de anotar pedido", "O cliente monta o pedido sozinho, com os itens, a entrega e o pagamento. Você só prepara."),
            ("Encomendas agendadas", "O cliente agenda para o dia e o horário disponíveis, mesmo com a loja fechada."),
            ("PIX sem conferir comprovante", "O pagamento é confirmado sozinho e o pedido aparece como pago."),
            ("Preço que cabe no começo", "R$99 por mês, sem comissão por pedido e com pedidos ilimitados."),
        ],
        "features": [
            "Link próprio com a sua marca, para o WhatsApp e o Instagram",
            "Pedidos agendados para o dia e o horário que você abrir",
            "PIX e cartão online com confirmação automática",
            "Retirada ou entrega com frete automático",
            "Cupons para primeira compra e recompra",
            "Os dados dos seus clientes são seus",
        ],
        "modules": ["link-de-pedidos", "agendamento-pausas", "pagamentos"],
        "combos": ["delivery"],
        "faq": [
            ("Preciso de CNPJ para começar?", "Não. O cadastro aceita CPF ou CNPJ. Para receber pagamentos online, o parceiro de pagamento pode pedir dados e documentos do negócio; fale com a gente se tiver dúvida sobre o seu caso."),
            ("O cliente precisa baixar aplicativo?", "Não. O pedido é feito pelo navegador, a partir do seu link, e o cliente só informa o telefone."),
            ("Posso receber só encomendas agendadas?", "Sim. Com a loja fechada, o cliente agenda o pedido para um horário disponível, e você define os horários e pausas de cada filial."),
        ],
    },

    "japones": {
        "short": "Sushi e japonês",
        "icon": ICON_SUSHI,
        "card": "Cardápio com fotos, observações por peça, delivery próprio e salão com comandas.",
        "title": "Sistema para Restaurante Japonês e Sushi Delivery | Veddi",
        "description": "Sistema para restaurante japonês e sushi delivery: cardápio com fotos, observações por item, PIX automático, comandas e garçom no celular. Teste grátis.",
        "h1": "Sistema para restaurante japonês e sushi delivery",
        "lead": "Cardápio com fotos que dão vontade, observações em cada item e pagamento confirmado na hora. No salão, mesas e comandas com o garçom lançando pelo celular.",
        "shot": {"file": "fila-cozinha", "kind": "wide",
                 "title": "A fila da cozinha",
                 "text": "Cada cartão traz o tempo de espera, a forma de pagamento, os itens e as observações, com o botão da próxima etapa.",
                 "alt": "Tela Minha fila Cozinha com cartões de pedidos e botões de ação."},
        "wins": [
            ("Foto vende sushi", "Categorias com fotos e descrições, do combinado ao temaki, no seu link."),
            ("Observação que chega", "Sem cebolinha, sem cream cheese: a observação vai junto do item para a fila do sushiman."),
            ("Salão e delivery juntos", "Mesas e comandas no PDV e pedidos online na mesma operação."),
            ("Bebida no bar, peça na cozinha", "Cada estação vê só o que é dela."),
        ],
        "features": [
            "Cardápio com fotos e descrições",
            "Observações por item até a cozinha",
            "Mesas, comandas e garçom no celular",
            "Fila separada para cozinha e bar",
            "PIX e cartão com confirmação automática",
            "iFood, 99Food e Keeta no mesmo painel",
        ],
        "modules": ["cardapio-digital", "pdv", "garcom"],
        "combos": ["delivery", "salao"],
        "faq": [
            ("Dá para separar o que vai para a cozinha e para o bar?", "Sim. Cada categoria do cardápio é ligada a uma estação, e cozinha e bar veem só os itens delas, com impressão separada quando você usa o PDV."),
            ("Funciona para salão e delivery ao mesmo tempo?", "Sim. Os pedidos do link, do PDV e dos marketplaces chegam no mesmo painel e nas mesmas filas."),
            ("Tem taxa por pedido?", "Não. O plano é mensal, com pedidos ilimitados. As taxas do meio de pagamento (PIX e cartão) são à parte."),
        ],
    },

    "acai-lanchonete": {
        "short": "Açaí, sucos e lanchonete",
        "icon": ICON_CUP,
        "card": "Tamanhos e complementos, venda rápida no balcão com leitor e senha de retirada.",
        "title": "Sistema para Açaiteria e Lanchonete com PDV e Totem | Veddi",
        "description": "Sistema para açaiteria e lanchonete: tamanhos e complementos, PDV rápido no balcão, totem com senha, delivery próprio e PIX automático. Teste 7 dias grátis.",
        "h1": "Sistema para açaiteria, casa de sucos e lanchonete",
        "lead": "Copo de 300, 500 ou 700 com os complementos que o cliente quiser, cobrado certo. Venda rápida no balcão, totem com senha e delivery próprio no mesmo sistema.",
        "shot": {"file": "pdv-terminal", "kind": "wide",
                 "title": "Venda rápida no balcão",
                 "text": "Categorias, busca e cardápio com fotos de um lado, carrinho do outro, com leitor de código de barras para o que é revenda.",
                 "alt": "Terminal do PDV com categorias, produtos com foto e carrinho."},
        "wins": [
            ("Complemento cobrado certo", "Tamanho e complementos como opções do produto, com o preço de cada um somado sozinho."),
            ("Balcão que anda", "PDV com busca, leitor de código de barras e maquininha integrada, sem digitar valor."),
            ("Cliente pede sozinho", "No totem, o cliente monta o açaí, paga e espera a senha na TV."),
            ("Revenda no controle", "Bebidas e itens de revenda com estoque por produto e aviso de estoque baixo."),
        ],
        "features": [
            "Tamanhos e complementos com preço por opção",
            "PDV com busca e leitor de código de barras",
            "Totem com senha de retirada",
            "Maquininha integrada ao PDV e ao totem",
            "Estoque por produto com aviso de estoque baixo",
            "Delivery e retirada pelo seu link",
        ],
        "modules": ["pdv", "totem", "maquininha"],
        "combos": ["balcao", "autoatendimento"],
        "faq": [
            ("Consigo cobrar cada complemento separado?", "Sim. Cada grupo de opções tem preço por item, com limite de quantidade, e o total é calculado pelo sistema."),
            ("Preciso de maquininha nova?", "Para a maquininha integrada, sim: uma Smart POS compatível com o aplicativo ConnectTEF, por R$60/mês. Sem ela, o PDV registra o pagamento feito em qualquer maquininha."),
            ("Posso usar só o balcão, sem delivery?", "Pode. Você escolhe por filial as modalidades: delivery, retirada, consumo no local ou todas."),
        ],
    },
}
