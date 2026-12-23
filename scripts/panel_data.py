# -*- coding: utf-8 -*-
"""Mapa do painel Veddi para leitura por IA: todas as telas e funcionalidades, com disponibilidade.

Fonte para painel.md, llms.txt, llms-full.txt, mcp/data.json e as ferramentas list_screens/get_screen.
Levantado do sidebar e das rotas do sistema (admin, páginas públicas e apps), das telas de ajuda do
painel e dos documentos de liberação das ondas 2 a 4. Telas internas da equipe Veddi (superadmin) não
entram: não fazem parte do produto do cliente.

Status (campo "status"):
  disponivel  disponível a toda conta no plano Veddi (algumas pedem configuração na filial)
  addon       disponível com o módulo contratado (preço em PRICES; ver "module"); vale o teste de 14 dias
  gradual     em liberação gradual: vem desligado por padrão; só funciona depois que o Veddi habilita
              para a empresa (fale com o suporte)
  breve       em desenvolvimento, ainda não disponível

"new": True marca o que entrou nas ondas 2 a 4 (telas e funcionalidades novas).
"module": slug da página do site em /modulos/ que explica o recurso, quando existe.
Ao mudar a disponibilidade de um recurso no sistema, atualize aqui e rode scripts/build_modulos.py.
"""

STATUS = {
    "disponivel": "Disponível",
    "addon": "Disponível com o módulo contratado",
    "gradual": "Em liberação gradual: vem desligado e o Veddi habilita por empresa; peça ao suporte",
    "breve": "Em desenvolvimento",
}

APP = "https://app.veddi.com.br"


def s(slug, name, where, summary, items=(), path=None, status="disponivel", requires=None,
      new=False, module=None, who=None):
    return {"slug": slug, "name": name, "where": where, "path": path, "summary": summary,
            "items": list(items), "status": status, "requires": requires, "new": new,
            "module": module, "who": who}


AREAS = [
    {
        "id": "inicio",
        "title": "Início e visão geral",
        "lead": "Onde o administrador começa o dia: o que falta configurar, os números de hoje e as novidades.",
        "screens": [
            s("primeiros-passos", "Primeiros passos", "Painel › Primeiros passos", "Checklist guiado do cadastro ao primeiro pedido, que mostra o que ainda falta configurar.",
              ["Passos de loja, cardápio, entrega, pagamentos e link de pedidos", "Vídeos e guias curtos em cada etapa"],
              "/admin/primeiros-passos", who="Administrador da empresa"),
            s("dashboard", "Dashboard", "Painel › Dashboard", "Pedidos do dia, faturamento e estoque em tempo real, com filtro por filial.",
              ["Pedidos e faturamento por período", "Alertas de estoque", "Atalho para o assistente de IA, quando liberado"],
              "/admin/dashboard", module="dashboard-relatorios"),
            s("busca-do-painel", "Busca do painel (Ctrl+K)", "Qualquer tela do painel", "Busca rápida de telas e ações, como Importar cardápio ou Preços por canal. Mostra só o que o perfil do usuário pode abrir.",
              [], None, new=True),
            s("central-de-novidades", "Central de novidades", "Painel › Novidades", "Avisos do Veddi sobre recursos novos e mudanças, com contador de não lidas no menu.",
              ["Textos com formatação simples e links", "Marca como lida"], "/admin/novidades", new=True),
            s("veddi-ia", "Assistente Veddi IA", "Botão no Dashboard", "Pergunta em linguagem natural sobre as vendas, o cardápio e a operação, com resposta que cita a fonte dos dados.",
              ["Somente leitura: não altera nada no sistema", "Respeita as permissões do usuário que pergunta", "Nenhum dado pessoal de consumidor é enviado ao modelo", "Conversas ficam guardadas por 90 dias", "Cota mensal de perguntas inclusa", "Resumo diário opcional por e-mail"],
              None, status="gradual", new=True),
            s("app-do-gestor", "App do gestor com notificações", "Navegador do celular", "Aplicativo instalável (PWA) para o gestor acompanhar a loja de longe e receber alertas por notificação.",
              ["Alertas como queda de vendas e pedido parado", "Horário de silêncio configurável"], "/gestor", status="gradual", new=True),
        ],
    },
    {
        "id": "pedidos",
        "title": "Pedidos e atendimento ao cliente",
        "lead": "Receber, aceitar, acompanhar e entregar os pedidos de todos os canais.",
        "screens": [
            s("pedidos", "Pedidos", "Painel › Vendas › Pedidos", "Quadro de pedidos de todos os canais (link, PDV, totem, iFood, 99Food e Keeta) do aceite à entrega.",
              ["Colunas por etapa: aguardando aceite, agendado, em preparo, pronto, em entrega", "Busca por número ou cliente", "Alarme sonoro até alguém aceitar", "Aceite pelo painel avisa o marketplace antes de mudar o status"],
              "/admin/orders", module="aceite-de-pedidos"),
            s("pedido-detalhe", "Detalhe do pedido", "Pedidos › abrir um pedido", "Itens, pagamento, histórico de etapas, impressão de recibo por estação e nota fiscal do pedido.",
              [], "/admin/orders/{pedido}"),
            s("fila-de-impressao", "Fila de impressão", "Painel › impressão", "Acompanha os comprovantes e as vias de cozinha enviados às impressoras, com reenvio.",
              ["Impressão automática por estação com QZ Tray"], "/admin/print-jobs"),
            s("kds-modo-tv", "Cozinha e bar em modo TV (KDS)", "Pedidos › modo TV da estação", "Tela cheia para TV na cozinha ou no bar, com som, que se atualiza sozinha.",
              ["Aceitar e preparar, iniciar preparo, marcar pronto", "Uma tela por estação"], "/admin/orders/kds/{estacao}", status="gradual", new=True, module="filas-cozinha-bar-entrega"),
            s("despacho", "Despacho e entregas", "Painel › Vendas › Entregas", "Monta rotas de entrega com pedidos prontos, escolhe o entregador e acompanha as paradas.",
              ["Rota com até 4 pedidos; agrupamento por proximidade", "Código de 4 dígitos de entrega ao cliente (opcional)", "Ocorrências: devolver à fila ou marcar como tratada", "Acerto do entregador com vales e, com o módulo Financeiro, conta a pagar", "Entrega terceirizada (iFood Entregas) por botão no despacho"],
              "/admin/delivery/dispatch", status="gradual", new=True, module="delivery-retirada",
              requires="Entregadores próprios: módulo de entrega ligado na filial"),
            s("app-do-entregador", "App do entregador", "Navegador do celular do entregador", "Aplicativo instalável (PWA) com as rotas do entregador, paradas e confirmação com código.",
              ["Acesso com usuário de papel Entrega"], "/entregador", status="gradual", new=True),
            s("avaliacoes", "Avaliações e NPS", "Painel › Vendas › Avaliações", "Notas e comentários dos clientes depois da entrega, com tratativa interna das reclamações.",
              ["Uma avaliação por pedido entregue, sem login, por link assinado válido por 7 dias", "Nota 5 pode levar ao Google, se a filial informar o link", "Notas 1 e 2 avisam a loja e entram em Só sem tratativa", "Filtro por período e filial"],
              "/admin/reviews", status="gradual", new=True),
            s("clientes-crm", "Clientes (CRM)", "Painel › Vendas › Clientes", "Lista e ficha dos clientes dos canais próprios, com pedidos, total gasto, último pedido e segmentos por recência e frequência (RFM).",
              ["Só clientes do link, PDV e totem: clientes de iFood, 99Food e Keeta ficam de fora", "Consentimento de e-mail registrado na ficha", "Atribuição de pedidos vindos das campanhas"],
              "/admin/crm/clientes", new=True, who="Administrador da empresa"),
            s("campanhas-email", "Campanhas de e-mail", "Painel › Vendas › Clientes › Campanhas", "Cria campanhas de e-mail para clientes dos canais próprios, escolhendo segmentos e filtros, com prévia antes do envio.",
              ["Só recebem clientes que autorizaram, não saíram e não estão na lista de descadastro", "Descadastro em um clique em cada e-mail", "Remetente com o nome da loja e resposta para o e-mail da empresa", "Automações nascem pausadas", "Sem cashback, fidelidade ou campanha por WhatsApp nesta fase"],
              "/admin/crm/campanhas", new=True, who="Administrador da empresa"),
            s("reservas", "Reservas e fila de espera", "Painel › Vendas › Reservas", "Gerencia reservas de mesa e a fila de espera de cada filial, com página pública para o cliente.",
              ["Configura reservas, fila ou ambas, máximo de pessoas, lugares por faixa de horário e tolerância de atraso", "Confirmação automática ou manual", "Chamar da fila e sentar o grupo escolhendo a mesa", "Reserva é diferente de pedido agendado"],
              "/admin/reservations", new=True),
        ],
    },
    {
        "id": "pdv",
        "title": "PDV, salão e maquininha",
        "lead": "Balcão, mesas, comandas, caixa e cobrança na maquininha.",
        "screens": [
            s("pdv-balcao", "PDV (balcão, entrega e retirada)", "Painel › PDV", "Venda de balcão, retirada e entrega, com abertura e fechamento de caixa.",
              ["Pagamento em dinheiro, PIX e cartão", "Consumo de funcionário (desligado por padrão, não conta como venda e não emite nota)", "Impressão de recibo e fechamento"],
              "/admin/pdv", status="addon", module="pdv", requires="Módulo PDV"),
            s("comandas-e-mesas", "Comandas e mesas", "Painel › PDV › Comandas", "Mesas e comandas abertas, com divisão de conta, pagamento parcial e envio dos itens à produção.",
              ["Alternância entre grade e mapa do salão", "Editor do mapa do salão na tela de mesas da filial", "Fila de pedidos feitos pelo QR da mesa para aprovar ou recusar", "Garçom lança pelo celular com o módulo Garçom"],
              "/admin/pdv/comandas", status="addon", module="pdv", requires="Módulo PDV (Garçom pede também o módulo Garçom)"),
            s("qr-da-mesa", "Pedido pelo QR Code da mesa", "Filial › Mesas", "O cliente lê o QR da mesa e pede pelo celular; o pedido cai na comanda aberta da mesa.",
              ["Aprovação por filial: nenhuma, só a primeira rodada ou sempre", "Preço do canal PDV", "O QR pode ser trocado na tela de mesas", "Sem Pix parcial pelo QR da mesa nesta fase"],
              "/admin/branches/{filial}/tables/qr", status="addon", new=True, module="pdv", requires="Módulo PDV e opção ligada na filial"),
            s("taxa-de-servico", "Taxa de serviço, couvert e gorjetas", "Painel › PDV › Taxa de serviço e gorjetas", "Configura taxa de serviço e couvert artístico e distribui a taxa entre a equipe.",
              ["Percentual ou valor fixo", "Rateio por centavos inteiros, sem perda de centavo", "O rateio usa as escalas da equipe", "Lançamento opcional no Financeiro"],
              "/admin/pdv/service-charges", status="addon", new=True, module="pdv", requires="Módulo PDV"),
            s("relatorio-pdv", "Relatório do PDV", "Painel › Relatórios › PDV", "Vendas do PDV por período, forma de pagamento e caixa.",
              [], "/admin/pdv/report", status="addon", module="pdv", requires="Módulo PDV"),
            s("maquininhas", "Maquininhas integradas", "Painel › Loja › Filiais › Maquininhas", "Vincula a maquininha (Smart POS com o aplicativo ConnectTEF) à filial para cobrar direto do PDV ou do totem.",
              ["Vínculo por QR, com teste de impressão", "Uma cobrança por vez; uma máquina atende totem e PDV da mesma filial", "Mover para outra filial ou liberar do totem", "Pix por aproximação (NFC) por maquininha, quando disponível"],
              "/admin/branches/{filial}/maquininhas", status="addon", module="maquininha", requires="Módulo PDV e cobrança por maquininha (R$60/mês cada)"),
            s("conciliar-maquininha", "Conciliar maquininha", "Painel › Financeiro › Conciliar maquininha", "Resolve cobranças pendentes da maquininha: sem retorno, valor diferente, pagamento dividido incompleto e aprovadas depois de canceladas.",
              [], "/admin/pdv/conciliacao-maquininha", status="addon", module="maquininha", requires="Módulo PDV e maquininha"),
            s("totens", "Totens de autoatendimento", "Painel › Loja › Totens", "Cadastra totens por filial, define formas de pagamento, PIN e aparência e gera o código de pareamento.",
              ["Pagar no caixa, Pix ou cartão na maquininha do totem", "Código de pareamento de uso único, válido por 15 minutos", "Painel de senhas para TV"],
              "/admin/kiosks", status="addon", module="totem", requires="Módulo Totem (cartão no totem pede também o PDV)"),
        ],
    },
    {
        "id": "cardapio",
        "title": "Cardápio",
        "lead": "Produtos, categorias, preços, pausas, cupons e importação.",
        "screens": [
            s("categorias", "Categorias", "Painel › Cardápio › Categorias", "Organiza o cardápio em categorias.", [], "/admin/categories", module="cardapio-digital"),
            s("produtos", "Produtos", "Painel › Cardápio › Produtos", "Cadastro de produtos com fotos, opções e adicionais, canais de venda e dados fiscais.",
              ["Em cada produto, marque onde ele é vendido: link, PDV, totem e marketplaces", "Disponível no totem vem desligado", "Sugestão de tributação por produto, quando liberada"],
              "/admin/products", module="cardapio-digital"),
            s("edicao-em-lote", "Edição em lote", "Produtos › Editar em lote", "Altera vários produtos de uma vez, com conferência da seleção antes de aplicar.", [], "/admin/products/bulk-edit"),
            s("pausas", "Pausar produtos", "Painel › Cardápio › Pausas", "Pausa e retoma produtos em um toque, sem apagar do cardápio.", [], "/admin/products/pauses", module="agendamento-pausas"),
            s("cupons", "Cupons", "Painel › Cardápio › Cupons", "Cupons de desconto para os canais próprios.", [], "/admin/coupons"),
            s("precos-por-canal", "Preços por canal e Happy Hour", "Produtos › Preços por canal", "Define acréscimo por canal e promoções por horário.",
              ["Vale só nos canais próprios (link, PDV, totem e API): preço de marketplace nunca é recalculado", "Happy hour só entra quando baixa o preço", "Preço calculado no servidor"],
              "/admin/products/channel-prices", new=True, module="cardapio-digital"),
            s("importar-cardapio", "Importar cardápio com IA", "Produtos › Importar (ou Ctrl+K)", "Cria produtos a partir de um link, foto, PDF ou arquivo de texto de um cardápio existente.",
              ["Mostra uma prévia para você revisar e escolher o que importar; nada é salvo sem revisão", "Limite diário de importações", "PDF com texto selecionável dá melhor resultado que foto"],
              "/admin/products/import", new=True, module="cardapio-digital", requires="Permissão para criar produtos"),
            s("ficha-tecnica", "Ficha técnica do produto", "Produtos › Ficha", "Liga cada produto aos insumos e quantidades, base do custo real e da baixa de estoque.",
              [], "/admin/products/{produto}/recipe", status="addon", module="estoque-geral", requires="Módulo Estoque Geral"),
            s("loja-publica-seo", "Loja pública indexável", "Configurações › Empresa", "Página pública opcional da loja para buscadores, com dados estruturados e sitemap das lojas.",
              ["O pedido continua no link próprio da loja", "Liga e desliga em Configurações › Empresa"],
              "/loja/{loja}", new=True, module="link-de-pedidos"),
        ],
    },
    {
        "id": "relatorios",
        "title": "Relatórios",
        "lead": "Vendas, itens, funil do chat e rentabilidade do cardápio.",
        "screens": [
            s("relatorio-pedidos", "Relatório de pedidos", "Painel › Relatórios › Pedidos", "Pedidos e faturamento por período, filial e canal, com fechamento do dia em PDF.", [], "/admin/orders/report", module="dashboard-relatorios"),
            s("itens-vendidos", "Itens vendidos", "Painel › Relatórios › Itens vendidos", "O que mais vende, com comparação entre períodos e sugestões para vender mais.", [], "/admin/reports/sold-items", module="itens-vendidos"),
            s("funil-do-chat", "Funil do chat", "Painel › Relatórios › Funil do chat", "Onde os clientes avançam ou desistem no pedido pelo link.", [], "/admin/reports/chat-funnel"),
            s("engenharia-de-cardapio", "Engenharia de cardápio", "Painel › Relatórios › Engenharia de cardápio", "Classifica os produtos por popularidade e margem para decidir o que destacar, reajustar ou tirar.", [], "/admin/reports/menu-engineering", new=True),
        ],
    },
    {
        "id": "estoque",
        "title": "Estoque Geral",
        "lead": "Insumos, compras, custo real e CMV. Add-on; grátis na filial com PDV e Fiscal.",
        "screens": [
            s("estoque-visao-geral", "Visão geral do estoque", "Painel › Estoque", "Panorama dos itens, alertas e pendências do estoque da filial.", [], "/admin/stock", status="addon", module="estoque-geral", requires="Módulo Estoque Geral"),
            s("estoque-cadastros", "Cadastros: itens, revenda e fornecedores", "Estoque › Cadastros", "Itens de insumo e de revenda, leitor de código de barras, e fornecedores.", ["Consulta de GTIN para preencher o cadastro"], "/admin/stock/products", status="addon", module="estoque-geral"),
            s("estoque-entradas", "Entradas", "Estoque › Compras › Entradas", "Registra compras manualmente ou por XML de NF-e.", [], "/admin/stock/entries", status="addon", module="estoque-geral"),
            s("estoque-lista-de-compras", "Lista de compras e previsão", "Estoque › Compras › Lista de compras", "Sugere o que comprar e pode projetar o consumo das próximas 8 semanas.", ["Envio por WhatsApp", "Previsão de consumo opcional"], "/admin/stock/comprar", status="addon", new=True, module="estoque-geral"),
            s("estoque-cotacoes", "Cotações com fornecedores", "Estoque › Compras › Cotações", "Envia a lista de compras a vários fornecedores por link público e converte a melhor cotação em entrada.", ["Link público /cotacao/{token} para o fornecedor responder sem login"], "/admin/stock/cotacoes", status="addon", new=True, module="estoque-geral"),
            s("estoque-contagem", "Contagem", "Estoque › Controle › Contagem", "Conta o estoque físico e ajusta as diferenças.", [], "/admin/stock/counts", status="addon", module="estoque-geral"),
            s("estoque-perdas", "Perdas e validade (FEFO)", "Estoque › Controle › Perdas", "Registra perdas e acompanha lotes e validades dos insumos.", ["Consumo pelo lote que vence primeiro (FEFO) nos itens com controle de validade", "Aviso de lote perto de vencer"], "/admin/stock/losses", status="addon", new=True, module="estoque-geral"),
            s("estoque-extrato", "Extrato de movimentações", "Estoque › Controle › Extrato", "Histórico de entradas, saídas e ajustes de cada item.", [], "/admin/stock/movements", status="addon", module="estoque-geral"),
            s("estoque-cobertura", "Fichas pendentes e cobertura", "Estoque › Controle › Fichas pendentes", "Mostra produtos vendidos sem ficha técnica e itens avulsos de marketplace, para completar o custo real.", [], "/admin/stock/coverage", status="addon", module="estoque-geral"),
            s("estoque-custos", "Relatórios de custo", "Estoque › Custos", "Custo real, CMV e variações por período.", [], "/admin/stock/relatorios", status="addon", module="estoque-geral"),
            s("estoque-ajustes", "Ajustes do estoque", "Estoque › Ajustes", "Configurações do módulo de estoque.", [], "/admin/stock/settings", status="addon", module="estoque-geral"),
        ],
    },
    {
        "id": "financeiro",
        "title": "Financeiro, carteira e assinatura",
        "lead": "Contas, conciliação, resultados e a assinatura do próprio Veddi.",
        "screens": [
            s("financeiro-painel", "Painel financeiro", "Painel › Financeiro › Visão geral", "Pendências e resumo do dinheiro da filial.", [], "/admin/finance", status="addon", module="financeiro", requires="Módulo Financeiro"),
            s("financeiro-contas", "Contas bancárias", "Financeiro › Bancos › Contas", "Cadastra as contas que movimentam o dinheiro da loja.", [], "/admin/finance/accounts", status="addon", module="financeiro"),
            s("contas-a-pagar", "Contas a pagar", "Financeiro › Dia a dia", "Despesas com vencimento e baixa.", [], "/admin/finance/payables", status="addon", module="financeiro"),
            s("contas-a-receber", "Contas a receber", "Financeiro › Dia a dia", "Valores devidos à loja, com vencimento e baixa.", [], "/admin/finance/receivables", status="addon", module="financeiro"),
            s("recebiveis", "Recebíveis das vendas", "Financeiro › Dia a dia › Recebíveis", "Repasses de cada venda, com taxas e valor líquido. Com o módulo ativo, substitui a Carteira.", [], "/admin/finance/receivables-sales", status="addon", module="financeiro"),
            s("conciliacao", "Conciliação bancária", "Financeiro › Bancos › Conciliação", "Compara o extrato com os lançamentos e confirma os vínculos.",
              ["Importa extrato OFX ou CSV", "Extrato automático por Open Finance, quando disponível", "Aba de repasses de marketplaces"], "/admin/finance/reconciliation", status="addon", new=True, module="financeiro"),
            s("repasses-marketplaces", "Repasses dos marketplaces", "Financeiro › Bancos", "Acompanha o que iFood, 99Food e Keeta repassaram.", [], "/admin/finance/marketplace-settlements", status="addon", module="financeiro"),
            s("fluxo-de-caixa", "Fluxo de caixa", "Financeiro › Resultados", "Entradas e saídas previstas e realizadas.", [], "/admin/finance/cash-flow", status="addon", module="financeiro"),
            s("resultado-por-canal", "Resultado por canal", "Financeiro › Resultados › Por canal", "Compara as origens das vendas.", [], "/admin/finance/channel-results", status="addon", module="financeiro"),
            s("dre", "DRE", "Financeiro › Resultados › DRE", "Demonstração do resultado por período, em regime de caixa ou de competência.", [], "/admin/finance/dre", status="addon", module="financeiro"),
            s("impostos-e-contador", "Impostos e contador", "Financeiro › Impostos e contador", "Estimativas de impostos para planejamento e pacote mensal para o escritório de contabilidade.",
              ["As estimativas não geram guias de pagamento", "Convite de acesso para o contador", "Histórico de fechamentos e reaberturas"], "/admin/finance/taxes", status="addon", module="financeiro"),
            s("financeiro-configuracao", "Configuração do financeiro", "Financeiro › Configuração", "Taxas e repasses, categorias e regras do módulo.", [], "/admin/finance/settings", status="addon", module="financeiro"),
            s("carteira", "Carteira financeira", "Painel › Financeiro › Carteira", "Extrato de cada venda online, com taxas e valor líquido em tempo real.", [], "/admin/wallet", module="carteira"),
            s("assinatura", "Assinatura", "Painel › Financeiro › Assinatura", "Plano, filiais, módulos, cartão e faturas do Veddi, com prévia do valor antes de confirmar.",
              ["Contratar e cancelar módulos", "Teste grátis de 14 dias por módulo elegível, uma vez por empresa e módulo, que expira sem cobrança", "Aviso 3 dias antes do fim do teste"], "/admin/billing", new=True),
        ],
    },
    {
        "id": "fiscal",
        "title": "Nota fiscal",
        "lead": "NFC-e automática a cada pagamento confirmado. Add-on.",
        "screens": [
            s("fiscal-controle", "Controle fiscal", "Painel › Fiscal › Controle", "Situação das notas, pendências e rejeições.", [], "/admin/fiscal/controle", status="addon", module="nota-fiscal", requires="Módulo Fiscal"),
            s("fiscal-notas", "Notas emitidas", "Painel › Fiscal › Notas", "Lista, consulta, reimpressão e exportação em lote das notas.", [], "/admin/fiscal/notas", status="addon", module="nota-fiscal"),
            s("fiscal-tributacao", "Tributação", "Painel › Fiscal › Tributação", "Modelos de tributação dos produtos.", ["Sugestão de tributação em lote de 20 produtos, só como prévia: nada grava sem confirmar (em liberação gradual)"], "/admin/fiscal/tributacao", status="addon", module="nota-fiscal"),
            s("fiscal-configuracao", "Configuração fiscal", "Painel › Fiscal › Configuração", "Certificado, regime e dados da emissão por filial.", [], "/admin/fiscal/configuracoes", status="addon", module="nota-fiscal"),
        ],
    },
    {
        "id": "loja",
        "title": "Loja, filiais e integrações",
        "lead": "Cada filial com o próprio horário, entrega, pagamentos, impressora e canais.",
        "screens": [
            s("filiais", "Filiais", "Painel › Loja › Filiais", "Lista e cadastro de filiais, cada uma com a própria configuração.",
              ["Horário de funcionamento, pausas e feriados (inclui fechar a loja no iFood, 99Food ou Keeta)", "Área de entrega e frete", "Formas de pagamento por modalidade", "Impressora por estação", "Mesas (de 1 a 200) e QR", "Taxa de serviço"],
              "/admin/branches", module="delivery-retirada"),
            s("configuracoes-da-empresa", "Configurações da empresa", "Painel › Loja › Configurações", "Dados da empresa, aparência, cancelamento automático de pedidos não aceitos e a loja pública indexável.", [], "/admin/settings"),
            s("integracoes", "Integrações", "Painel › Loja › Integrações", "Liga a filial ao iFood, 99Food e Keeta e mostra o estado de cada integração.",
              ["Estados: Conectado, Não conectado ou Precisa de atenção", "iFood: loja, pausas, horários, cardápio e diagnóstico", "99Food e Keeta em liberação gradual", "Só o administrador da empresa conecta"],
              "/admin/integrations", module="marketplaces", requires="Plano pago ou empresa com algum módulo ativo"),
            s("api-de-pedidos", "API de pedidos (WhatsApp)", "Loja › Integrações", "Chave de API para um atendimento externo consultar o cardápio, cotar entrega, validar cupons e criar e acompanhar pedidos.",
              ["Referência da API em /docs/api", "Cartão online não está disponível nesse canal"], "/admin/settings/api", status="gradual", module="whatsapp"),
            s("whatsapp", "WhatsApp", "Painel › Loja › WhatsApp", "Conexão e mensagens do WhatsApp da loja. O pedido conversando no WhatsApp ainda está em desenvolvimento.", [], "/admin/settings/whatsapp", module="whatsapp"),
        ],
    },
    {
        "id": "equipe",
        "title": "Equipe e conta",
        "lead": "Quem acessa o quê, escalas e segurança da conta.",
        "screens": [
            s("usuarios", "Usuários", "Painel › Equipe › Usuários", "Cadastro de usuários por função (caixa, cozinha, bar, entregador, garçom, gerente).", [], "/admin/users", module="equipe-permissoes"),
            s("papeis-e-permissoes", "Papéis e permissões", "Painel › Equipe › Papéis", "Papéis personalizados e permissão por pessoa.", [], "/admin/roles", module="equipe-permissoes"),
            s("escalas", "Escalas e check-in da equipe", "Painel › Equipe › Escalas", "Turnos da semana, check-in e demanda média de pedidos por hora das últimas 8 semanas para planejar os horários de pico.", ["Alimenta o rateio da taxa de serviço"], "/admin/team/schedules", new=True),
            s("perfil-e-seguranca", "Perfil, senha, aparência e verificação em duas etapas", "Menu do usuário", "Dados do próprio usuário e segurança da conta.", ["Verificação em duas etapas por aplicativo autenticador"], "/settings/profile"),
        ],
    },
    {
        "id": "publico",
        "title": "Telas públicas do cliente e apps",
        "lead": "O que o cliente final, o fornecedor e a equipe usam fora do painel. Os endereços ficam no domínio app.veddi.com.br.",
        "screens": [
            s("pedido-pelo-link", "Pedido pelo link da loja", "Link da loja: /{loja}", "Cardápio e pedido pelo navegador, sem baixar aplicativo.",
              ["Entrega, retirada ou salão", "PIX confirmado automaticamente e cartão", "Sugestão de acompanhamento no carrinho", "Preços por canal e horário"], "/{loja}", module="link-de-pedidos"),
            s("acompanhar-pedido", "Acompanhar pedido", "/{loja}/acompanhar", "O cliente acompanha o pedido em tempo real, com o código de entrega quando houver.", [], "/{loja}/acompanhar", module="link-de-pedidos"),
            s("reservas-publicas", "Página de reservas e fila", "/{loja}/reservas", "O cliente reserva mesa ou entra na fila de espera.", ["Mostra disponibilidade e pede os dados mínimos"], "/{loja}/reservas", new=True),
            s("pedido-na-mesa", "Pedido pelo QR da mesa", "/m/{token}", "Cardápio aberto pelo QR da mesa.", [], "/m/{token}", status="addon", new=True, module="pdv"),
            s("avaliar-pedido", "Avaliar o pedido", "/avaliar/{token}", "Página de avaliação aberta por link assinado depois da entrega.", [], "/avaliar/{token}", status="gradual", new=True),
            s("cotacao-fornecedor", "Cotação para o fornecedor", "/cotacao/{token}", "O fornecedor responde a cotação de compra por link público, sem login.", [], "/cotacao/{token}", status="addon", new=True, module="estoque-geral"),
            s("totem-app", "App do totem e painel de senhas", "/totem/app e /painel-senhas/{token}", "Aplicativo instalável (PWA) do autoatendimento e painel de senhas para TV.", ["Painel de senhas instalável separado do totem"], "/totem/app", status="addon", module="totem"),
            s("cadastro", "Cadastro", "/cadastro", "Cria a conta com teste grátis de 7 dias, sem cartão de crédito.", [], "/cadastro"),
            s("login", "Entrar no painel", "/admin/login", "Acesso de quem já é cliente.", [], "/admin/login"),
            s("central-de-ajuda", "Central de documentação", "/docs", "Guias práticos para configurar a loja, atender, organizar a equipe e acompanhar vendas, estoque e finanças.", [], "/docs"),
            s("referencia-da-api", "Referência da API de pedidos", "/docs/api", "Documentação da API de pedidos para integradores.", [], "/docs/api", status="gradual", module="whatsapp"),
        ],
    },
]


def all_screens():
    for area in AREAS:
        for sc in area["screens"]:
            yield area, sc
