# -*- coding: utf-8 -*-
"""Conteúdo dos módulos do Veddi.

Fonte única para:
  - cards compactos na landing (index.html, entre os marcadores MODULES:START/END)
  - hub /modulos/
  - uma página por módulo em /modulos/<slug>.html

Todo texto aqui deriva do que já está publicado no site (funcionalidades, FAQ,
termos, privacidade, cancelamento e entrega). Não inventar recursos novos.
"""

WHATSAPP = "https://wa.me/5544991886565"
SIGNUP = "https://app.veddi.com.br/cadastro"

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
        "lead": "Salão, cozinha, bar, entrega e equipe no mesmo sistema.",
        "cols": 3,
        "slugs": ["pdv", "filas-cozinha-bar-entrega", "equipe-permissoes"],
    },
    {
        "id": "gestao",
        "title": "Gestão e financeiro",
        "lead": "Números, dinheiro e nota fiscal sob controle.",
        "cols": 4,
        "slugs": ["dashboard-relatorios", "itens-vendidos", "carteira", "nota-fiscal"],
    },
    {
        "id": "em-breve",
        "title": "Em breve",
        "lead": "Integrações que estamos finalizando.",
        "cols": 2,
        "slugs": ["marketplaces", "whatsapp"],
    },
]

# Ordem = ordem de exibição dentro dos grupos (definida acima). Cada módulo:
#   short      título curto (card)
#   title      título completo (h1 da página)
#   blurb      frase curta do card (landing/hub)
#   lead       parágrafo de abertura da página
#   tag        (opcional) selo: {"text":..., "kind": "addon" | "soon" | "included"}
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
        "steps": [
            ("Crie categorias e produtos", "Organize o menu em categorias e cadastre cada produto com foto, descrição e preço."),
            ("Ajuste o que está disponível", "Ative ou desative itens direto pelo painel, conforme o que você tem no dia."),
            ("O cliente pede pelo celular", "O cardápio aparece no seu link exclusivo e o cliente monta o pedido sem baixar nada."),
        ],
        "features": [
            "Categorias e produtos com fotos, descrições e preços",
            "Disponibilidade de cada item controlada pelo painel",
            "Pausa de um produto na hora, quando ele acaba",
            "Cardápio, horários e entrega próprios para cada filial",
            "Sem aplicativo: o cliente pede direto pelo navegador",
        ],
        "related": ["link-de-pedidos", "agendamento-pausas", "delivery-retirada"],
    },

    "link-de-pedidos": {
        "short": "Pedidos pelo seu link",
        "title": "Pedidos pelo seu link exclusivo",
        "blurb": "Um link próprio para o cliente pedir e pagar, sem baixar aplicativo.",
        "lead": "Cada empresa recebe um link próprio. Seus clientes montam o pedido, escolhem a modalidade e pagam, tudo sem baixar nenhum aplicativo.",
        "steps": [
            ("Pegue seu link", "Ao criar a conta, sua empresa já tem um link exclusivo de pedidos."),
            ("Compartilhe com seus clientes", "Envie o link e divulgue onde seus clientes estão. O pedido é feito no celular, sem cadastro de app."),
            ("Receba no painel", "O pedido chega ao painel, toca o alarme e segue o fluxo de aceite, preparo e entrega."),
        ],
        "features": [
            "Link exclusivo por empresa, com a sua marca",
            "Cliente escolhe a modalidade e paga no próprio link",
            "Cupons de desconto por percentual, valor fixo ou frete grátis, com validade, limite de usos e valor mínimo",
            "Meta Pixel, Google Analytics e Google Ads instaláveis na sua página de pedidos",
            "Os dados dos seus clientes são seus",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Meta Pixel, Google Analytics e Google Ads são de responsabilidade da empresa, que deve informar seus clientes e tratar os dados conforme a LGPD.",
        },
        "related": ["cardapio-digital", "pagamentos", "aceite-de-pedidos"],
    },

    "delivery-retirada": {
        "short": "Delivery, retirada e salão",
        "title": "Delivery, retirada ou consumo no local",
        "blurb": "Escolha as modalidades; o frete é calculado automaticamente.",
        "lead": "Configure as modalidades que seu negócio oferece. No delivery, o frete é calculado automaticamente por bairro ou distância no momento do pedido.",
        "steps": [
            ("Escolha as modalidades", "Por filial, defina se você oferece delivery, retirada no local, consumo no estabelecimento ou todas."),
            ("Defina a área de entrega", "Cadastre as zonas de entrega. O frete é calculado por bairro ou por distância."),
            ("O cliente escolhe ao pedir", "Ele seleciona a modalidade no pedido e o frete já é calculado automaticamente."),
        ],
        "features": [
            "Delivery com frete automático por bairro ou distância",
            "Retirada no local",
            "Consumo no estabelecimento",
            "Modalidades configuráveis por filial e alteráveis a qualquer momento",
        ],
        "note": {
            "title": "Bom saber",
            "text": "A entrega física dos pedidos é responsabilidade do estabelecimento. O Veddi fornece a tecnologia para gerenciar pedidos e pagamentos.",
        },
        "related": ["link-de-pedidos", "filas-cozinha-bar-entrega", "pagamentos"],
    },

    "pagamentos": {
        "short": "Pagamentos PIX e cartão",
        "title": "Pagamentos PIX e cartão com confirmação automática",
        "blurb": "O pedido é confirmado sozinho. Ou receba na entrega, se preferir.",
        "lead": "O cliente paga via PIX ou cartão de crédito e o pedido é confirmado automaticamente, sem você conferir comprovante.",
        "steps": [
            ("O cliente escolhe como pagar", "Pagamento online (PIX ou cartão) ou, se a loja permitir, ao receber na entrega ou na retirada."),
            ("O parceiro confirma o pagamento", "Assim que o cliente paga, o parceiro de pagamento avisa o Veddi automaticamente."),
            ("O pedido aparece como pago", "Em segundos o pedido fica como “pago” no painel. O código PIX expira em 30 minutos."),
        ],
        "features": [
            "PIX e cartão de crédito com confirmação automática",
            "Pagar ao receber: dinheiro, maquininha ou PIX, escolhido por filial",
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
        "steps": [
            ("Cadastre pausas e feriados", "Registre, por filial, os períodos em que a loja não funciona normalmente."),
            ("O cliente agenda o pedido", "Mesmo com a loja fechada, o cliente pode deixar o pedido agendado."),
            ("Pause um produto na hora", "Quando algo acaba, o caixa, a cozinha ou o bar pausam o produto direto do painel."),
        ],
        "features": [
            "Pedidos agendados com a loja fechada",
            "Horários de funcionamento, pausas e feriados por filial",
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
        "steps": [
            ("O pedido chega", "Um pedido novo toca o alarme no painel."),
            ("A equipe aceita", "Alguém da equipe aceita e o pedido segue para o preparo."),
            ("Se passar do prazo", "Se você definiu um prazo de aceite e o pedido do chat não foi aceito a tempo, ele é cancelado, o cliente é avisado e o pagamento online é estornado."),
        ],
        "features": [
            "Alarme no painel até o pedido ser aceito",
            "Prazo de aceite definido por você",
            "Cancelamento automático, aviso ao cliente e estorno do pagamento online",
            "Pedidos feitos no PDV não disparam o alarme",
        ],
        "related": ["filas-cozinha-bar-entrega", "pagamentos", "marketplaces"],
    },

    "pdv": {
        "short": "PDV, mesas e caixa",
        "title": "PDV com mesas, comandas e caixa",
        "blurb": "Atendimento no salão e no balcão, com caixa e divisão de conta.",
        "tag": {"text": "Add-on · R$99/mês", "kind": "addon"},
        "lead": "Atenda no salão e no balcão com mesas e comandas, controle o caixa e divida a conta, tudo no mesmo sistema que recebe os pedidos online.",
        "steps": [
            ("Ative o PDV", "É um add-on disponível em qualquer plano. Ao ativar no meio do ciclo, o valor proporcional é mostrado antes da confirmação."),
            ("Abra o caixa e atenda", "Abra o caixa, abra mesas e comandas e lance os pedidos do salão e do balcão."),
            ("Feche a conta", "Divida a conta em várias formas de pagamento, cobre couvert e taxa de serviço e imprima o recibo."),
            ("Feche o caixa", "Feche o caixa com relatório, inclusive às cegas, com conferência pelo administrador."),
        ],
        "features": [
            "Mesas e comandas",
            "Abertura e fechamento de caixa com relatório, inclusive às cegas",
            "Divisão da conta em várias formas de pagamento",
            "Couvert e taxa de serviço",
            "Registro de consumo de funcionário",
            "Impressão de comandas e recibos direto na sua impressora local",
            "Filas de cozinha, bar e entrega",
        ],
        "extra": {
            "id": "garcom",
            "label": "Módulo Garçom · R$99/mês",
            "title": "Garçom com acesso pelo celular",
            "lead": "Add-on para os garçons operarem mesas e comandas pelo celular.",
            "bullets": [
                "Acesso mobile para operar mesas e comandas",
                "Papel de garçom na equipe, com as permissões que você definir",
                "Requer o PDV ativo",
            ],
            "note": "O Garçom depende do PDV: cancelar o PDV cancela também o Garçom. Ambos são cobrados na mesma fatura do plano.",
        },
        "related": ["filas-cozinha-bar-entrega", "equipe-permissoes", "nota-fiscal"],
    },

    "filas-cozinha-bar-entrega": {
        "short": "Filas de cozinha, bar e entrega",
        "title": "Fila de cozinha, bar e entrega",
        "blurb": "Cada estação vê só o que é dela, em uma fila feita para o celular.",
        "tag": {"text": "Incluído no PDV", "kind": "included"},
        "lead": "Cada estação vê só o que é dela, em uma fila feita para o celular, com avisos em tempo real.",
        "steps": [
            ("O pedido vai para a fila certa", "Cozinha, bar e entrega enxergam apenas o que é responsabilidade de cada um."),
            ("A equipe acompanha pelo celular", "A fila é feita para o celular, com avisos em tempo real a cada novo pedido."),
            ("A cozinha libera para a entrega", "Quando o pedido está pronto, a cozinha solta para o entregador. As entregas ficam no topo da fila."),
        ],
        "features": [
            "Filas separadas de cozinha, bar e entrega",
            "Interface pensada para o celular",
            "Avisos em tempo real",
            "Entregas no topo da fila",
            "Papéis de cozinha, bar e entrega para cada pessoa da equipe",
        ],
        "note": {
            "title": "Faz parte do PDV",
            "text": "As filas de cozinha, bar e entrega fazem parte do módulo PDV (R$99/mês, disponível em qualquer plano).",
        },
        "related": ["pdv", "equipe-permissoes", "aceite-de-pedidos"],
    },

    "equipe-permissoes": {
        "short": "Equipe e permissões",
        "title": "Equipe, papéis e permissões",
        "blurb": "Usuários por função, papéis personalizados e vários negócios em um login.",
        "lead": "Crie usuários para cada função da operação ou monte papéis personalizados, com as permissões que fizerem sentido para o seu negócio.",
        "steps": [
            ("Crie os usuários", "Cada pessoa da equipe recebe o próprio login."),
            ("Escolha o papel", "Gerente de filial, caixa, cozinha, bar, entrega, garçom, ou um papel personalizado com as permissões que você quiser."),
            ("Troque de empresa quando precisar", "Um mesmo login pode operar mais de uma empresa, trocando pelo menu lateral."),
        ],
        "features": [
            "Papéis prontos: gerente de filial, caixa, cozinha, bar, entrega e garçom",
            "Papéis personalizados com permissões sob medida",
            "Controle de papéis por filial, em um painel unificado",
            "Registro das ações feitas no painel, para auditoria e suporte",
        ],
        "note": {
            "title": "Bom saber",
            "text": "O administrador responde pelas permissões que concede e deve remover o acesso de quem deixa a equipe.",
        },
        "related": ["pdv", "filas-cozinha-bar-entrega", "dashboard-relatorios"],
    },

    "dashboard-relatorios": {
        "short": "Dashboard e estoque",
        "title": "Dashboard, relatórios e controle de estoque",
        "blurb": "Pedidos do dia, faturamento e estoque em tempo real.",
        "lead": "Um painel em tempo real com pedidos do dia, faturamento e estoque, e relatórios de vendas por período para decidir com dados.",
        "steps": [
            ("Acompanhe o dia", "Veja os pedidos e o faturamento do dia no painel, em tempo real."),
            ("Controle o estoque", "O estoque acompanha os pedidos. Se a loja cancela um pedido, os itens voltam ao estoque automaticamente."),
            ("Analise por período", "Consulte relatórios de vendas por período para entender o que está funcionando."),
        ],
        "features": [
            "Painel em tempo real com pedidos do dia e faturamento",
            "Controle de estoque ligado aos pedidos",
            "Relatórios de vendas por período",
            "Relatório de caixa no fechamento, quando você usa o PDV",
        ],
        "related": ["itens-vendidos", "carteira", "pdv"],
    },

    "itens-vendidos": {
        "short": "Itens vendidos",
        "title": "Itens vendidos e sugestões de venda",
        "blurb": "O que mais vende, com comparação e sugestões para vender mais.",
        "lead": "Veja o que mais vende por período, filial e canal, compare com o período anterior e receba sugestões para vender mais.",
        "steps": [
            ("Escolha o recorte", "Filtre por período, filial e canal de venda."),
            ("Compare com o período anterior", "Veja o que cresceu e o que caiu em relação ao período anterior."),
            ("Aja nas sugestões", "Use as sugestões de venda e acompanhe os avisos de vendas no sino do painel."),
        ],
        "features": [
            "Itens mais vendidos por período, filial e canal",
            "Comparação com o período anterior",
            "Sugestões para vender mais",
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
        "steps": [
            ("A venda online é paga", "Cada pagamento online confirmado gera um lançamento na carteira da empresa."),
            ("Veja as taxas e o valor líquido", "O extrato mostra o valor líquido da venda, já descontadas as taxas do parceiro de pagamento e da plataforma."),
            ("Saldo e saque no parceiro", "Saldo e saque são consultados direto no portal do parceiro de pagamento, seguindo as regras e os prazos dele."),
        ],
        "features": [
            "Extrato de cada venda em tempo real",
            "Taxas e valor líquido visíveis, sem surpresa",
            "Em caso de estorno, as taxas correspondentes são revertidas na carteira",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Pagamentos feitos direto à loja (dinheiro, maquininha, PIX ao receber) não passam pela carteira e ficam sob responsabilidade da empresa.",
        },
        "related": ["pagamentos", "dashboard-relatorios", "nota-fiscal"],
    },

    "nota-fiscal": {
        "short": "Nota fiscal (NFC-e)",
        "title": "Emissão de nota fiscal (NFC-e) automática",
        "blurb": "Configure uma vez; a NFC-e sai sozinha a cada pagamento confirmado.",
        "tag": {"text": "Add-on · R$149/mês", "kind": "addon"},
        "lead": "Configure seus dados fiscais uma vez. A partir daí, a NFC-e é emitida automaticamente assim que o pagamento do pedido é confirmado.",
        "steps": [
            ("Ative o Módulo Fiscal", "É um add-on disponível em qualquer plano, cobrado na mesma fatura."),
            ("Configure uma única vez", "Informe Inscrição Estadual, regime tributário e certificado digital."),
            ("A nota é emitida sozinha", "Com o pagamento confirmado, a NFC-e é emitida automaticamente por filial, sem intervenção manual."),
            ("Cancelamento junto com o pedido", "Se o pedido for cancelado dentro do prazo fiscal, a nota é cancelada junto."),
        ],
        "features": [
            "Emissão automática de NFC-e por filial",
            "Cancelamento automático dentro do prazo fiscal",
            "CPF ou CNPJ na nota, quando o cliente pede",
            "Emissão feita por meio do provedor fiscal Focus NFe",
        ],
        "note": {
            "title": "Responsabilidade fiscal",
            "text": "A empresa é responsável pela correção dos seus dados fiscais: regime tributário, inscrição estadual, certificado digital, credenciamento na Secretaria da Fazenda, tributação e cadastro fiscal dos produtos. Notas rejeitadas ou pendentes devem ser corrigidas pela empresa, e a emissão automática pode ser pausada após rejeições seguidas. O Veddi não presta consultoria contábil ou tributária.",
        },
        "related": ["pagamentos", "pdv", "carteira"],
    },

    "marketplaces": {
        "short": "iFood, 99Food e Keeta",
        "title": "Integração com iFood, 99Food e Keeta",
        "blurb": "Pedidos dos marketplaces no mesmo painel do seu link.",
        "tag": {"text": "Em breve", "kind": "soon"},
        "lead": "Estamos finalizando a integração para você receber os pedidos do iFood, 99Food e Keeta no mesmo painel do seu link.",
        "steps_title": "Como vai funcionar",
        "steps": [
            ("Conecte a loja de cada filial", "Você autoriza a conexão, filial a filial, e pode desconectar a qualquer momento."),
            ("Receba tudo no mesmo painel", "Os pedidos dos marketplaces chegam junto com os do seu link, com aceite e status."),
            ("Cardápio e pausas sincronizados", "Cardápio, horários e pausas ficam alinhados entre o Veddi e os marketplaces."),
        ],
        "features": [
            "Pedidos de iFood, 99Food e Keeta no painel do Veddi",
            "Aceite, status, cardápio e pausas sincronizados",
            "Conexão por filial, que você controla",
            "Disponível em plano pago ou com algum add-on contratado",
        ],
        "note": {
            "title": "Bom saber",
            "text": "Os pedidos seguem as regras de aceite, cancelamento, pagamento e repasse de cada marketplace. A aprovação da loja depende deles, e o prazo de conexão pode variar.",
        },
        "cta": {"text": "Quero entrar na lista", "href": WHATSAPP + "?text=Ol%C3%A1,%20quero%20entrar%20na%20lista%20da%20integra%C3%A7%C3%A3o%20com%20iFood,%2099Food%20e%20Keeta", "external": True},
        "related": ["aceite-de-pedidos", "agendamento-pausas", "cardapio-digital"],
    },

    "whatsapp": {
        "short": "Avisos por WhatsApp",
        "title": "Avisos do pedido por WhatsApp",
        "blurb": "O cliente é avisado a cada etapa, pelo número da sua loja.",
        "tag": {"text": "Em breve", "kind": "soon"},
        "lead": "Estamos liberando o aviso automático ao cliente a cada etapa do pedido, pelo número do WhatsApp da sua própria loja.",
        "steps_title": "Como vai funcionar",
        "steps": [
            ("Conecte o número da loja", "Você conecta o número de WhatsApp da sua empresa."),
            ("Mensagens aprovadas pela Meta", "Os avisos usam mensagens pré-aprovadas pela Meta."),
            ("O cliente acompanha o pedido", "A cada etapa do pedido o cliente recebe um aviso, se tiver aceitado receber."),
        ],
        "features": [
            "Aviso automático a cada etapa do pedido",
            "Enviado pelo número da sua própria loja",
            "Só recebem aviso os clientes que aceitaram receber",
            "O cliente pode parar de receber quando quiser",
        ],
        "note": {
            "title": "Bom saber",
            "text": "A Meta pode cobrar pelas mensagens diretamente na conta WhatsApp Business da empresa, sem passar pelo Veddi. A empresa deve respeitar as políticas do WhatsApp.",
        },
        "cta": {"text": "Quero entrar na lista", "href": WHATSAPP + "?text=Ol%C3%A1,%20quero%20saber%20quando%20os%20avisos%20por%20WhatsApp%20estiverem%20dispon%C3%ADveis", "external": True},
        "related": ["aceite-de-pedidos", "link-de-pedidos", "marketplaces"],
    },
}
