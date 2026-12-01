# VEDDI Landing Page

Site público de marketing do VEDDI — HTML/CSS/JS puro, sem dependências de build.

## Estrutura

```
veddi-landing/
  index.html          ← página principal (resumo dos módulos em cards)
  modulos/            ← hub + 1 página por módulo (GERADAS, não editar à mão)
  scripts/            ← gerador das páginas de módulos (build_modulos.py)
  sitemap.xml · robots.txt
  termos-de-uso.html · politica-*.html  ← páginas legais
  assets/
    css/style.css     ← estilos
    js/main.js        ← interatividade (navbar mobile, FAQ, fade-in)
    images/           ← logos e imagens (copiar do projeto Laravel)
  nginx.conf          ← configuração do servidor web
```

## Páginas de módulos

O conteúdo de todos os módulos fica em `scripts/modules_data.py`. Depois de editar:

```bash
python3 scripts/build_modulos.py
```

Isso regenera `modulos/*.html`, o `sitemap.xml` e o trecho de cards da landing
(entre `<!-- MODULES:START -->` e `<!-- MODULES:END -->` no `index.html`).
O rodapé das páginas geradas é copiado do `index.html`: se mudar o rodapé, rode o script de novo
(e ajuste à mão as páginas legais, que têm cópia própria).

Depois de qualquer alteração de conteúdo ou metadados, valide o SEO técnico:

```bash
python3 scripts/check_seo.py
```

O verificador cobre títulos e descrições únicos, URL canônica, Open Graph, Twitter Cards,
um único `h1`, JSON-LD válido, links e imagens locais, manifesto e correspondência com o sitemap.

## Imagens necessárias

Copiar do projeto Laravel (`public/`):

```bash
cp /caminho/para/mistercoxinha/public/logo_roxa.png  assets/images/
cp /caminho/para/mistercoxinha/public/logo_branca.png assets/images/
cp /caminho/para/mistercoxinha/public/favicon/favicon.ico assets/images/
```

## Desenvolvimento local

Abrir direto no browser ou usar um servidor estático:

```bash
# Python (mais simples)
python3 -m http.server 3000

# Node.js (npx)
npx serve .

# VS Code: instale a extensão "Live Server" e clique em "Go Live"
```

Acesse: http://localhost:3000

## Deploy no VPS

### 1. Copiar arquivos

```bash
# Via SCP
scp -r . user@SEU_IP:/var/www/veddi-landing

# Ou clonar via git no servidor
git clone https://github.com/seu-usuario/veddi-landing /var/www/veddi-landing
```

### 2. Configurar nginx

```bash
# Copiar configuração
sudo cp /var/www/veddi-landing/nginx.conf /etc/nginx/sites-available/veddi-landing
sudo ln -s /etc/nginx/sites-available/veddi-landing /etc/nginx/sites-enabled/

# Testar e recarregar
sudo nginx -t
sudo systemctl reload nginx
```

### 3. SSL com Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d veddi.com.br -d www.veddi.com.br
```

### 4. Permissões

```bash
sudo chown -R www-data:www-data /var/www/veddi-landing
sudo chmod -R 755 /var/www/veddi-landing
```

## Atualizações

```bash
# No servidor, dentro do diretório do projeto
git pull origin main
# Sem necessidade de rebuild — nginx serve os arquivos diretamente
```

## Personalização

- **URL do app**: Substituir `https://app.veddi.com.br/cadastro` pelo domínio real do app Laravel
- **Logos**: Adicionar `assets/images/logo_roxa.png` e `assets/images/logo_branca.png`
- **Preços**: Editar diretamente no `index.html` se os planos mudarem
- **Open Graph image**: Adicionar `assets/images/og-image.png` (1200×630px)

## Google Analytics 4

O site possui integração com Google Analytics 4 e consentimento opt-in. Nenhuma
tag ou dado de analytics é enviado antes da autorização do visitante.

O ID de medição `G-C48NBDSG6E`, associado ao contêiner `GTM-TS29GMG5`, está
configurado em `assets/js/main.js`. Após publicar, abra o site, aceite os cookies
de analytics e confira a visita no relatório **Tempo real** da propriedade GA4.

São medidos visualizações de página e os eventos `signup_click`, `login_click`,
`whatsapp_click`, `email_click` e `module_click`. URLs são enviadas sem query
strings para reduzir o risco de coleta acidental de dados pessoais. A coleta só
é ativada em `veddi.com.br` e `www.veddi.com.br`.
