<?php
// Popula o banco veddi_demo com UMA empresa 100% fictícia ("Sabor da Casa").
// Rodar só dentro do container veddi-demo (DB_DATABASE=veddi_demo).
require '/var/www/html/vendor/autoload.php';
$app = require '/var/www/html/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

use App\Models\{Branch, BranchPause, BranchPrinter, BranchServiceCharge, Company, CompanyFiscalConfig, CompanyWalletEntry,
    CompanyTransaction, Coupon, Customer, DeliveryNeighborhood, DeliverySetting, FiscalNote, Order, OrderItem, OrderStatusHistory,
    Payment, PdvCashSession, Product, ProductCategory, ProductOption, ProductOptionGroup, RestaurantTable, StockMovement, User};
use App\Services\Company\UserPermissionService;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Carbon\Carbon;

if (config('database.connections.mysql.database') !== 'veddi_demo') {
    fwrite(STDERR, "ABORTADO: banco não é veddi_demo\n");
    exit(1);
}
Model::unguard();
mt_srand(42);
Carbon::setLocale('pt_BR');

DB::transaction(function () {
    // ───────── empresa ─────────
    $company = Company::create([
        'name' => 'Sabor da Casa', 'slug' => 'sabor-da-casa', 'plan' => 'pro', 'status' => 'ACTIVE', 'active' => true,
        'order_prefix' => 'SDC', 'email' => 'contato@saboradacasa.demo',
        'primary_color' => '#C2410C', 'primary_color_dark' => '#9A3412', 'primary_color_light' => '#EA580C',
        'secondary_color' => '#7A00A3', 'secondary_color_light' => '#9B10C8', 'accent_color' => '#FFF1E6',
        'tagline' => 'Lanches, pizzas e porções feitos na hora',
        'footer_text' => '© 2026 Sabor da Casa. Todos os direitos reservados.',
        'chat_highlights' => [
            ['icon' => '🍔', 'title' => 'Feito na hora', 'description' => 'Ingredientes frescos em cada pedido'],
            ['icon' => '⚡', 'title' => 'Pedido rápido', 'description' => 'Monte seu pedido em poucos cliques'],
            ['icon' => '💳', 'title' => 'Pague por PIX', 'description' => 'Confirmação automática'],
        ],
        'setup_fee_paid_at' => now()->subMonths(3), 'terms_accepted_at' => now()->subMonths(3), 'terms_version' => '2026-12',
        'pdv_module_enabled' => true, 'waiter_module_enabled' => true, 'fiscal_notes_enabled' => true,
        'pdv_manual_discount_enabled' => true, 'chat_acceptance_timeout_minutes' => 10,
        'pix_fee_absorbed_by_company' => false, 'card_fee_absorbed_by_company' => false,
        'schedule_min_advance_minutes' => 60, 'order_sequence' => 0,
        'created_at' => now()->subMonths(3),
    ]);
    app()->instance('current.company', $company);
    DB::table('subscriptions')->insert(['company_id' => $company->id, 'asaas_subscription_id' => 'demo', 'plan' => 'pro', 'status' => 'active',
        'amount' => 119, 'billing_cycle' => 'MONTHLY', 'next_due_date' => now()->addDays(12), 'last_payment_at' => now()->subDays(18), 'created_at' => now(), 'updated_at' => now()]);

    // ───────── filiais ─────────
    $hours = [];
    foreach (range(0, 6) as $d) { $hours[$d] = ['opens_at' => '11:00', 'closes_at' => $d >= 5 ? '23:59' : '23:00']; }
    $mk = fn ($name, $addr, $num, $nb, $phone, $lat, $lng) => Branch::withoutGlobalScopes()->create([
        'company_id' => $company->id, 'name' => $name, 'order_prefix' => null, 'phone' => $phone, 'active' => true,
        'address' => $addr, 'number' => $num, 'neighborhood' => $nb, 'city' => 'Maringá', 'state' => 'PR', 'cep' => '87020-000',
        'opens_at' => '11:00', 'closes_at' => '23:00', 'available_days' => [0, 1, 2, 3, 4, 5, 6], 'business_hours' => $hours,
    ]);
    $matriz = $mk('Matriz — Centro', 'Av. Brasil', '1200', 'Centro', '(44) 3000-0001', -23.4205, -51.9331);
    $sul = $mk('Filial — Zona Sul', 'Rua das Palmeiras', '350', 'Jardim Alvorada', '(44) 3000-0002', -23.4510, -51.9400);
    $branches = [$matriz, $sul];
    foreach ($branches as $b) {
        $b->update(['payment_methods' => [
            'chat' => ['delivery' => ['pix_online', 'card_online', 'cash', 'card_on_receipt'], 'pickup' => ['pix_online', 'card_online', 'cash', 'card_on_receipt']],
            'pdv' => ['entrega' => ['cash', 'pix', 'credit_card'], 'retirar' => ['cash', 'pix', 'credit_card'], 'balcao' => ['cash', 'pix', 'credit_card', 'staff'], 'mesa' => ['cash', 'pix', 'credit_card']],
        ]]);
        $ds = DeliverySetting::create(['branch_id' => $b->id, 'company_id' => $company->id, 'fee_type' => 'neighborhood', 'flat_fee' => 6,
            'minimum_order_value' => 25, 'free_delivery_above' => 90, 'active' => true]);
        foreach ([['Centro', 4], ['Zona 7', 6], ['Jardim Alvorada', 5], ['Vila Esperança', 8], ['Novo Centro', 7]] as [$n, $f]) {
            DeliveryNeighborhood::create(['delivery_setting_id' => $ds->id, 'neighborhood' => $n, 'fee' => $f, 'active' => true]);
        }
        BranchServiceCharge::create(['branch_id' => $b->id, 'company_id' => $company->id, 'service_fee_enabled' => true, 'service_fee_type' => 'percent',
            'service_fee_value' => 10, 'couvert_enabled' => true, 'couvert_type' => 'fixed', 'couvert_value' => 5]);
        foreach (['cozinha' => 'Impressora Cozinha', 'bar' => 'Impressora Bar'] as $st => $nm) {
            BranchPrinter::create(['branch_id' => $b->id, 'company_id' => $company->id, 'station' => $st, 'connection_type' => 'qz', 'name' => $nm,
                'printer_name' => $nm, 'paper_width' => 80, 'auto_print' => true, 'active' => true]);
        }
        foreach (range(1, 12) as $n) { RestaurantTable::create(['company_id' => $company->id, 'branch_id' => $b->id, 'number' => $n, 'active' => true]); }
    }
    BranchPause::create(['company_id' => $company->id, 'branch_id' => $matriz->id, 'reason' => 'Natal', 'recurring_annual' => true,
        'starts_at' => '2026-12-25 00:00:00', 'ends_at' => '2026-12-25 23:59:59']);
    BranchPause::create(['company_id' => $company->id, 'branch_id' => $matriz->id, 'reason' => 'Ano Novo', 'recurring_annual' => true,
        'starts_at' => '2027-01-01 00:00:00', 'ends_at' => '2027-01-01 23:59:59']);
    BranchPause::create(['company_id' => $company->id, 'branch_id' => $sul->id, 'reason' => 'Manutenção da cozinha', 'recurring_annual' => false,
        'starts_at' => '2026-12-08 08:00:00', 'ends_at' => '2026-12-08 16:00:00']);

    // ───────── equipe ─────────
    $team = [
        ['Marina Souza', 'marina@saboradacasa.demo', 'company_admin', null],
        ['Henrique Prado', 'henrique@saboradacasa.demo', 'branch_manager', $matriz->id],
        ['Carlos Lima', 'carlos@saboradacasa.demo', 'caixa', $matriz->id],
        ['Bruna Alves', 'bruna@saboradacasa.demo', 'cozinha', $matriz->id],
        ['Tiago Mendes', 'tiago@saboradacasa.demo', 'bar', $matriz->id],
        ['Diego Nunes', 'diego@saboradacasa.demo', 'entrega', $matriz->id],
        ['Rafael Costa', 'rafael@saboradacasa.demo', 'garcom', $matriz->id],
    ];
    $users = [];
    foreach ($team as [$name, $email, $role, $branchId]) {
        $u = User::create(['name' => $name, 'email' => $email, 'password' => Hash::make('demo1234'), 'email_verified_at' => now()]);
        $company->users()->attach($u->id, ['role' => $role, 'branch_id' => $branchId]);
        UserPermissionService::assignRolePermissions($u, $company, $role);
        $users[$role] = $u;
    }

    // ───────── cardápio ─────────
    $cats = [];
    foreach ([['Hambúrgueres', 'cozinha'], ['Pizzas', 'cozinha'], ['Porções', 'cozinha'], ['Bebidas', 'bar'], ['Sobremesas', 'cozinha']] as $i => [$n, $st]) {
        $cats[$n] = ProductCategory::create(['company_id' => $company->id, 'name' => $n, 'station' => $st, 'sort_order' => $i, 'active' => true]);
    }
    $ponto = ProductOptionGroup::create(['company_id' => $company->id, 'name' => 'Ponto da carne', 'total_qty' => 1, 'min_qty' => 1, 'fixed' => false, 'allow_skip' => false, 'sort_order' => 0]);
    foreach (['Ao ponto', 'Bem passado', 'Mal passado'] as $i => $n) { ProductOption::create(['product_option_group_id' => $ponto->id, 'name' => $n, 'active' => true, 'additional_price' => 0, 'default_qty' => $i === 0 ? 1 : 0, 'max_qty' => 1, 'sort_order' => $i]); }
    $adic = ProductOptionGroup::create(['company_id' => $company->id, 'name' => 'Adicionais', 'total_qty' => 4, 'min_qty' => 0, 'fixed' => false, 'allow_skip' => true, 'sort_order' => 1]);
    foreach ([['Bacon crocante', 5], ['Queijo cheddar', 4], ['Ovo', 3], ['Cebola caramelizada', 3]] as $i => [$n, $p]) { ProductOption::create(['product_option_group_id' => $adic->id, 'name' => $n, 'active' => true, 'additional_price' => $p, 'default_qty' => 0, 'max_qty' => 2, 'sort_order' => $i]); }
    $borda = ProductOptionGroup::create(['company_id' => $company->id, 'name' => 'Borda recheada', 'total_qty' => 1, 'min_qty' => 0, 'fixed' => false, 'allow_skip' => true, 'sort_order' => 2]);
    foreach ([['Catupiry', 8], ['Cheddar', 8], ['Chocolate', 9]] as $i => [$n, $p]) { ProductOption::create(['product_option_group_id' => $borda->id, 'name' => $n, 'active' => true, 'additional_price' => $p, 'default_qty' => 0, 'max_qty' => 1, 'sort_order' => $i]); }

    $catalog = [
        ['Hambúrgueres', 'X-Burger Clássico', 'Pão brioche, blend 160g, queijo prato, alface, tomate e molho da casa.', 28.90, 'burger', [$ponto, $adic]],
        ['Hambúrgueres', 'X-Bacon Duplo', 'Dois blends de 120g, bacon crocante, cheddar e cebola caramelizada.', 38.90, 'burger2', [$ponto, $adic]],
        ['Hambúrgueres', 'Smash da Casa', 'Smash 90g, queijo derretido, picles e molho especial.', 24.90, 'smash', [$adic]],
        ['Hambúrgueres', 'Burger Vegetariano', 'Hambúrguer de grão-de-bico, rúcula, tomate seco e maionese verde.', 29.90, 'veg', [$adic]],
        ['Pizzas', 'Pizza Margherita', 'Molho de tomate, mussarela, manjericão fresco e azeite.', 49.90, 'pizza', [$borda]],
        ['Pizzas', 'Pizza Calabresa', 'Calabresa fatiada, cebola e azeitonas.', 52.90, 'pizza2', [$borda]],
        ['Pizzas', 'Pizza Quatro Queijos', 'Mussarela, provolone, gorgonzola e parmesão.', 58.90, 'pizza3', [$borda]],
        ['Porções', 'Batata Frita', 'Porção de 400g com sal e páprica.', 22.00, 'fries', []],
        ['Porções', 'Anéis de Cebola', 'Porção crocante com molho barbecue.', 24.00, 'onion', []],
        ['Porções', 'Frango à Passarinho', 'Porção de 500g temperada com alho e salsinha.', 39.90, 'chicken', []],
        ['Bebidas', 'Refrigerante Lata 350ml', 'Cola, guaraná ou limão.', 6.50, 'soda', []],
        ['Bebidas', 'Suco Natural 400ml', 'Laranja, limão ou abacaxi com hortelã.', 9.90, 'juice', []],
        ['Bebidas', 'Cerveja Long Neck', 'Long neck gelada 330ml.', 11.90, 'beer', []],
        ['Sobremesas', 'Brownie com Sorvete', 'Brownie quente com bola de sorvete de creme.', 18.90, 'brownie', []],
        ['Sobremesas', 'Pudim de Leite', 'Fatia de pudim cremoso com calda de caramelo.', 12.90, 'pudding', []],
    ];
    $products = [];
    foreach ($catalog as $i => [$cat, $name, $desc, $price, $img, $groups]) {
        $p = Product::create(['company_id' => $company->id, 'product_category_id' => $cats[$cat]->id, 'name' => $name, 'description' => $desc,
            'price' => $price, 'image_path' => "demo/{$img}.jpg", 'active' => true, 'available_in_pdv' => true, 'available_in_delivery' => true,
            'available_in_ifood' => false, 'available_in_99food' => false, 'available_in_keeta' => false, 'is_variant' => false, 'sort_order' => $i]);
        foreach ($groups as $gi => $g) { DB::table('option_group_product')->insert(['product_option_group_id' => $g->id, 'product_id' => $p->id, 'sort_order' => $gi]); }
        foreach ($branches as $b) {
            $track = in_array($cat, ['Bebidas', 'Sobremesas', 'Porções'], true);
            DB::table('branch_product')->insert(['branch_id' => $b->id, 'product_id' => $p->id, 'available' => true, 'quantity' => $track ? mt_rand(18, 80) : 0,
                'min_quantity' => $track ? 10 : 0, 'track_stock' => $track]);
        }
        $products[$name] = $p;
    }
    // Estoque baixo e item pausado, para as telas de estoque e pausa
    DB::table('branch_product')->where('branch_id', $matriz->id)->where('product_id', $products['Pudim de Leite']->id)->update(['quantity' => 6]);
    DB::table('branch_product')->where('branch_id', $matriz->id)->where('product_id', $products['Cerveja Long Neck']->id)->update(['quantity' => 8]);
    DB::table('branch_product')->where('branch_id', $matriz->id)->where('product_id', $products['Anéis de Cebola']->id)->update(['paused_at' => now()->subMinutes(40), 'paused_by' => $users['cozinha']->id]);

    // ───────── cupons ─────────
    Coupon::create(['company_id' => $company->id, 'code' => 'BEMVINDO10', 'name' => '10% na primeira compra', 'type' => 'percentage', 'discount_value' => 10,
        'scope' => 'order', 'minimum_order_value' => 30, 'max_uses' => 200, 'max_uses_per_customer' => 1, 'starts_at' => now()->subDays(20), 'expires_at' => now()->addDays(40), 'active' => true]);
    Coupon::create(['company_id' => $company->id, 'code' => 'FRETEGRATIS', 'name' => 'Frete grátis no fim de semana', 'type' => 'free_delivery', 'discount_value' => 0,
        'scope' => 'order', 'minimum_order_value' => 50, 'max_uses' => 100, 'starts_at' => now()->subDays(5), 'expires_at' => now()->addDays(30), 'active' => true]);

    // ───────── fiscal ─────────
    $fiscalCfg = CompanyFiscalConfig::create(['company_id' => $company->id, 'branch_id' => $matriz->id, 'is_default' => true, 'enabled' => true, 'crt' => 1,
        'inscricao_estadual' => '9000000000', 'provider' => 'focus_nfe', 'environment' => 'homologacao', 'nfce_serie' => 1, 'auto_issue_enabled' => true,
        'auto_issue_enabled_at' => now()->subDays(25), 'legal_name' => 'Sabor da Casa Alimentos Ltda', 'issuer_cnpj' => '00000000000191', 'emission_environment' => 'homologacao']);

    // ───────── clientes ─────────
    $names = ['Ana Beatriz Lopes', 'João Pedro Martins', 'Camila Ferreira', 'Lucas Oliveira', 'Fernanda Rocha', 'Gustavo Ribeiro', 'Patrícia Gomes', 'Rodrigo Teixeira',
        'Juliana Barros', 'Marcelo Duarte', 'Larissa Cardoso', 'Felipe Araújo', 'Aline Moreira', 'Bruno Carvalho', 'Vanessa Pinto', 'Thiago Nascimento',
        'Daniela Freitas', 'Eduardo Castro', 'Priscila Monteiro', 'Renato Batista', 'Sabrina Dias', 'Vinícius Correia', 'Tatiane Ramos', 'Leandro Siqueira'];
    $customers = [];
    foreach ($names as $i => $n) {
        $customers[] = Customer::create(['company_id' => $company->id, 'name' => $n, 'phone' => sprintf('(44) 90000-%04d', 1000 + $i)]);
    }

    // ───────── pedidos históricos (30 dias) ─────────
    $prodList = array_values($products);
    $nb = ['Centro', 'Zona 7', 'Jardim Alvorada', 'Vila Esperança', 'Novo Centro'];
    $seq = 0;
    $pickItems = function () use ($prodList) {
        $items = [];
        foreach ((array) array_rand($prodList, mt_rand(1, 3)) as $k) {
            $items[] = [$prodList[$k], mt_rand(1, 2)];
        }
        // sempre uma bebida de vez em quando
        return $items;
    };
    $makeOrder = function (array $o) use ($company, &$seq, $pickItems) {
        $seq++;
        $items = $o['items'] ?? $pickItems();
        $subtotal = 0;
        foreach ($items as [$p, $q]) { $subtotal += $p->price * $q; }
        $fee = $o['delivery_fee'] ?? 0;
        $total = round($subtotal + $fee + ($o['service_fee'] ?? 0) + ($o['couvert_fee'] ?? 0), 2);
        $created = $o['created_at'];
        $order = Order::create(array_merge([
            'company_id' => $company->id, 'order_number' => 'SDC-'.str_pad($seq, 5, '0', STR_PAD_LEFT), 'subtotal' => $subtotal, 'total' => $total,
            'delivery_fee' => $fee, 'discount' => 0, 'channel' => 'chat', 'created_at' => $created, 'updated_at' => $created,
        ], collect($o)->except(['items'])->all(), ['subtotal' => $subtotal, 'total' => $total]));
        foreach ($items as [$p, $q]) {
            OrderItem::create(['order_id' => $order->id, 'product_id' => $p->id, 'product_name' => $p->name, 'unit_price' => $p->price, 'quantity' => $q,
                'subtotal' => $p->price * $q, 'created_at' => $created, 'updated_at' => $created]);
        }
        return $order;
    };
    $payFor = function (Order $o, string $method, \Carbon\CarbonInterface $when) use ($company) {
        $gross = (float) $o->total;
        if ($method === 'pix') { $fee = round($gross * 0.0095, 2); $plat = round($gross * 0.0005, 2); } else { $fee = round($gross * 0.0299, 2); $plat = 0.0; }
        $net = round($gross - $fee - $plat, 2);
        $pay = Payment::create(['order_id' => $o->id, 'payment_gateway' => 'vindi', 'amount' => $gross, 'original_amount' => $gross, 'platform_fee' => $plat,
            'company_net_amount' => $net, 'pix_fee' => $method === 'pix' ? $fee : 0, 'card_fee' => $method === 'pix' ? null : $fee, 'installments' => $method === 'pix' ? null : 1,
            'status' => 'paid', 'paid_at' => $when, 'created_at' => $when, 'updated_at' => $when]);
        CompanyWalletEntry::create(['company_id' => $company->id, 'order_id' => $o->id, 'type' => 'credit', 'amount' => $gross, 'description' => 'Venda '.$o->order_number, 'created_at' => $when, 'updated_at' => $when]);
        CompanyWalletEntry::create(['company_id' => $company->id, 'order_id' => $o->id, 'type' => $method === 'pix' ? 'pix_fee' : 'card_fee', 'amount' => -$fee, 'description' => ($method === 'pix' ? 'Taxa PIX ' : 'Taxa cartão ').$o->order_number, 'created_at' => $when, 'updated_at' => $when]);
        if ($plat > 0) { CompanyWalletEntry::create(['company_id' => $company->id, 'order_id' => $o->id, 'type' => 'fee', 'amount' => -$plat, 'description' => 'Taxa da plataforma '.$o->order_number, 'created_at' => $when, 'updated_at' => $when]); }
        $release = $method === 'pix' ? $when->copy()->addDay() : $when->copy()->addDays(2);
        CompanyTransaction::create(['company_id' => $company->id, 'order_id' => $o->id, 'payment_id' => $pay->id, 'type' => $method === 'pix' ? 'pix' : 'cartao',
            'status' => $release->isPast() ? 'released' : 'confirmed', 'value' => $gross, 'net_value' => $net, 'payment_date' => $when->toDateString(), 'release_date' => $release->toDateString(),
            'description' => 'Venda '.$o->order_number, 'created_at' => $when, 'updated_at' => $when]);
        $o->update(['fee' => $fee + $plat, 'net_value' => $net]);
    };

    $delivered = [];
    for ($day = 29; $day >= 1; $day--) {
        $n = mt_rand(5, 9) + ($day % 7 >= 5 ? 4 : 0);
        for ($i = 0; $i < $n; $i++) {
            $when = now()->subDays($day)->setTime(mt_rand(11, 22), mt_rand(0, 59));
            $isPdv = mt_rand(1, 100) <= 30;
            $branch = mt_rand(1, 100) <= 70 ? $matriz : $sul;
            $cust = $customers[array_rand($customers)];
            $cancel = mt_rand(1, 100) <= 4;
            if ($isPdv) {
                $o = $makeOrder(['branch_id' => $branch->id, 'customer_id' => null, 'order_type' => 'pdv', 'channel' => 'chat', 'status' => $cancel ? 'cancelled' : 'delivered',
                    'payment_method' => ['cash', 'pix', 'credit_card'][mt_rand(0, 2)], 'table_label' => mt_rand(0, 1) ? 'Mesa '.mt_rand(1, 12) : 'Balcão', 'attendant_id' => $users['caixa']->id, 'created_at' => $when]);
            } else {
                $delivery = mt_rand(1, 100) <= 65;
                $online = mt_rand(1, 100) <= 75;
                $o = $makeOrder(['branch_id' => $branch->id, 'customer_id' => $cust->id, 'order_type' => $delivery ? 'delivery' : 'pickup', 'delivery_type' => $delivery ? 'delivery' : 'pickup',
                    'delivery_fee' => $delivery ? [4, 5, 6, 7][mt_rand(0, 3)] : 0, 'status' => $cancel ? 'cancelled' : 'delivered',
                    'payment_method' => $online ? (mt_rand(0, 1) ? 'pix' : 'credit_card') : 'cash', 'payment_on_delivery' => ! $online, 'created_at' => $when,
                    'chat_accepted_at' => $when->copy()->addMinutes(2)]);
                if ($online && ! $cancel) { $payFor($o, $o->payment_method === 'pix' ? 'pix' : 'card', $when->copy()->addMinutes(1)); }
            }
            if (! $cancel) { $delivered[] = $o; }
        }
    }
    foreach ($delivered as $k => $o) {
        if ($k % 4 === 0) { // notas fiscais de parte dos pedidos
            FiscalNote::create(['company_id' => $company->id, 'order_id' => $o->id, 'branch_id' => $o->branch_id, 'status' => 'authorized', 'model' => '65', 'fiscal_config_id' => $fiscalCfg->id,
                'environment' => 'homologacao', 'issuer_cnpj' => '00000000000191', 'number' => (string) (1000 + $k), 'series' => 1,
                'access_key' => '4126'.str_pad((string) mt_rand(0, 99999999), 8, '0').str_pad((string) $k, 32, '0', STR_PAD_LEFT), 'protocol' => '141260000'.str_pad((string) $k, 6, '0', STR_PAD_LEFT),
                'created_at' => $o->created_at, 'updated_at' => $o->created_at]);
        }
    }

    // ───────── pedidos de HOJE (para o kanban, aceite e filas) ─────────
    $today = fn ($min) => now()->subMinutes($min);
    $p = $products;
    $live = [
        // [min atrás, status, tipo, itens, cliente idx, branch, pagamento, online]
        [2, 'pending', 'delivery', [[$p['X-Bacon Duplo'], 2], [$p['Refrigerante Lata 350ml'], 2]], 0, 'pix', true],
        [4, 'pending', 'pickup', [[$p['Pizza Quatro Queijos'], 1]], 1, 'credit_card', true],
        [9, 'paid', 'delivery', [[$p['Smash da Casa'], 2], [$p['Batata Frita'], 1], [$p['Suco Natural 400ml'], 2]], 2, 'pix', true],
        [14, 'preparing', 'delivery', [[$p['Pizza Calabresa'], 1], [$p['Cerveja Long Neck'], 2]], 3, 'pix', true],
        [18, 'preparing', 'pickup', [[$p['X-Burger Clássico'], 2], [$p['Brownie com Sorvete'], 1]], 4, 'cash', false],
        [24, 'ready', 'delivery', [[$p['Burger Vegetariano'], 1], [$p['Anéis de Cebola'], 1]], 5, 'pix', true],
        [31, 'out_for_delivery', 'delivery', [[$p['Frango à Passarinho'], 1], [$p['Batata Frita'], 1]], 6, 'credit_card', true],
        [47, 'delivered', 'delivery', [[$p['Pizza Margherita'], 1], [$p['Pudim de Leite'], 2]], 7, 'pix', true],
    ];
    foreach ($live as $k => [$min, $status, $type, $items, $ci, $pm, $online]) {
        $when = $today($min);
        $delivery = $type === 'delivery';
        $o = $makeOrder(['branch_id' => $matriz->id, 'customer_id' => $customers[$ci]->id, 'order_type' => $type, 'delivery_type' => $type, 'delivery_fee' => $delivery ? 5 : 0,
            'status' => $status, 'payment_method' => $pm, 'payment_on_delivery' => ! $online, 'created_at' => $when, 'items' => $items,
            'chat_acceptance_expires_at' => $status === 'pending' ? $when->copy()->addMinutes(10) : null, 'chat_accepted_at' => $status === 'pending' ? null : $when->copy()->addMinutes(2)]);
        if ($online && $status !== 'pending') { $payFor($o, $pm === 'pix' ? 'pix' : 'card', $when->copy()->addMinute()); }
        if ($online && $status === 'pending') {
            Payment::create(['order_id' => $o->id, 'payment_gateway' => 'vindi', 'amount' => $o->total, 'original_amount' => $o->total, 'status' => 'paid', 'paid_at' => $when->copy()->addMinute(), 'platform_fee' => 0, 'company_net_amount' => $o->total]);
        }
        OrderStatusHistory::create(['company_id' => $company->id, 'order_id' => $o->id, 'user_id' => null, 'from_status' => null, 'to_status' => 'pending', 'created_at' => $when, 'updated_at' => $when]);
    }
    // Pedido agendado
    $makeOrder(['branch_id' => $matriz->id, 'customer_id' => $customers[8]->id, 'order_type' => 'delivery', 'delivery_type' => 'delivery', 'delivery_fee' => 5, 'status' => 'scheduled',
        'payment_method' => 'pix', 'payment_on_delivery' => false, 'scheduled_at' => now()->addDay()->setTime(19, 30), 'created_at' => $today(60), 'items' => [[$p['Pizza Calabresa'], 2], [$p['Refrigerante Lata 350ml'], 3]]]);

    // ───────── PDV: caixa aberto + comandas ─────────
    $session = PdvCashSession::create(['company_id' => $company->id, 'branch_id' => $matriz->id, 'user_id' => $users['caixa']->id, 'terminal_name' => 'Caixa 1',
        'opening_amount' => 150, 'created_at' => now()->setTime(10, 45), 'updated_at' => now()->setTime(10, 45)]);
    foreach ([[3, [[$p['X-Burger Clássico'], 2], [$p['Batata Frita'], 1], [$p['Cerveja Long Neck'], 3]], 'Rafael'], [7, [[$p['Pizza Margherita'], 1], [$p['Refrigerante Lata 350ml'], 2]], 'Rafael'], [10, [[$p['Smash da Casa'], 1], [$p['Suco Natural 400ml'], 1]], 'Rafael']] as [$mesa, $items, $att]) {
        $table = RestaurantTable::where('branch_id', $matriz->id)->where('number', $mesa)->first();
        $o = $makeOrder(['branch_id' => $matriz->id, 'customer_id' => null, 'order_type' => 'pdv', 'status' => 'preparing', 'payment_method' => null, 'table_label' => 'Mesa '.$mesa,
            'restaurant_table_id' => $table->id, 'is_open_tab' => true, 'attendant_id' => $users['garcom']->id, 'pdv_cash_session_id' => $session->id,
            'service_fee' => 0, 'couvert_fee' => 0, 'created_at' => $today(mt_rand(15, 70)), 'items' => $items]);
    }
    foreach ([[$p['X-Burger Clássico'], 1], [$p['Refrigerante Lata 350ml'], 1]] as $_) {}
    foreach (range(1, 6) as $i) {
        $o = $makeOrder(['branch_id' => $matriz->id, 'customer_id' => null, 'order_type' => 'pdv', 'status' => 'delivered', 'payment_method' => ['cash', 'pix', 'credit_card'][$i % 3],
            'table_label' => 'Balcão', 'attendant_id' => $users['caixa']->id, 'pdv_cash_session_id' => $session->id, 'created_at' => $today(mt_rand(80, 190))]);
    }

    // ───────── carteira: saldo ─────────
    $released = (float) CompanyTransaction::where('company_id', $company->id)->where('status', 'released')->sum('net_value');
    $pending = (float) CompanyTransaction::where('company_id', $company->id)->where('status', 'confirmed')->sum('net_value');
    DB::table('company_balances')->updateOrInsert(['company_id' => $company->id], ['total_balance' => $released + $pending, 'blocked_balance' => $pending,
        'available_balance' => $released, 'withdrawn_balance' => 0, 'reserve_balance' => 0, 'last_calculated_at' => now(), 'created_at' => now(), 'updated_at' => now()]);

    echo "empresa={$company->id} pedidos=".Order::withoutGlobalScopes()->where('company_id', $company->id)->count()."\n";
});
