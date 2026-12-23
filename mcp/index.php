<?php
/**
 * Servidor MCP público e somente leitura do site Veddi.
 *
 * Transporte: Streamable HTTP sem sessão (cada POST é uma requisição JSON-RPC 2.0
 * independente, resposta em application/json; sem SSE). Endpoint: https://veddi.com.br/mcp
 * Dados: mcp/data.json, gerado por scripts/build_ai.py a partir do conteúdo do site.
 * Não grava nada, não lê nada além de data.json e não tem autenticação.
 */
declare(strict_types=1);

ini_set('display_errors', '0');

const PROTOCOLS = ['2025-06-18', '2025-03-26', '2024-11-05'];
const MAX_BODY = 65536;

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function send(int $status, $body = null): void
{
    http_response_code($status);
    if ($body !== null) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($body, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }
    exit;
}

function rpc_error($id, int $code, string $message): array
{
    return ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]];
}

function data(): array
{
    static $data = null;
    if ($data === null) {
        $raw = @file_get_contents(__DIR__ . '/data.json');
        $data = $raw === false ? [] : (json_decode($raw, true) ?: []);
    }
    return $data;
}

function obj(array $props, array $required = []): array
{
    $schema = ['type' => 'object', 'properties' => $props ?: new stdClass(), 'additionalProperties' => false];
    if ($required) {
        $schema['required'] = $required;
    }
    return $schema;
}

function tool_list(): array
{
    $d = data();
    $moduleSlugs = array_column($d['modules'] ?? [], 'slug');
    $segmentSlugs = array_column($d['segments'] ?? [], 'slug');
    $screenSlugs = array_column($d['screens'] ?? [], 'slug');
    $schemas = [
        'get_plans' => obj([]),
        'list_modules' => obj(['group' => [
            'type' => 'string',
            'description' => 'Filtra por grupo de módulos.',
            'enum' => $d['groups'] ?? [],
        ]]),
        'get_module' => obj(['slug' => [
            'type' => 'string',
            'description' => 'Identificador do módulo (veja list_modules).',
            'enum' => $moduleSlugs,
        ]], ['slug']),
        'list_segments' => obj([]),
        'get_segment' => obj(['slug' => [
            'type' => 'string',
            'description' => 'Identificador do tipo de negócio (veja list_segments).',
            'enum' => $segmentSlugs,
        ]], ['slug']),
        'list_screens' => obj([
            'area' => [
                'type' => 'string',
                'description' => 'Filtra por área do painel.',
                'enum' => $d['screen_areas'] ?? [],
            ],
            'status' => [
                'type' => 'string',
                'description' => 'Filtra por disponibilidade.',
                'enum' => ['disponivel', 'addon', 'gradual'],
            ],
            'new' => ['type' => 'boolean', 'description' => 'true lista só as funcionalidades novas.'],
        ]),
        'get_screen' => obj(['slug' => [
            'type' => 'string',
            'description' => 'Identificador da tela (veja list_screens).',
            'enum' => $screenSlugs,
        ]], ['slug']),
    ];
    $tools = [];
    foreach ($d['tools'] ?? [] as $t) {
        if (!isset($schemas[$t['name']])) {
            continue;
        }
        $tools[] = $t + [
            'inputSchema' => $schemas[$t['name']],
            'annotations' => ['readOnlyHint' => true, 'idempotentHint' => true, 'openWorldHint' => false],
        ];
    }
    return $tools;
}

function find_by_slug(array $items, $slug): ?array
{
    foreach ($items as $item) {
        if (is_string($slug) && $item['slug'] === $slug) {
            return $item;
        }
    }
    return null;
}

function tool_result(array $payload, bool $isError = false): array
{
    $text = json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT);
    $result = ['content' => [['type' => 'text', 'text' => $text]], 'structuredContent' => $payload];
    if ($isError) {
        $result['isError'] = true;
    }
    return $result;
}

function call_tool(string $name, array $args): ?array
{
    $d = data();
    switch ($name) {
        case 'get_plans':
            return tool_result($d['plans'] ?? []);
        case 'list_modules':
            $group = $args['group'] ?? null;
            $list = [];
            foreach ($d['modules'] ?? [] as $m) {
                if ($group !== null && $m['group'] !== $group) {
                    continue;
                }
                $list[] = array_intersect_key($m, array_flip(['slug', 'name', 'group', 'summary', 'tag', 'status', 'url']));
            }
            return tool_result(['modules' => $list]);
        case 'get_module':
            $m = find_by_slug($d['modules'] ?? [], $args['slug'] ?? null);
            return $m ? tool_result($m) : tool_result(['error' => 'Módulo não encontrado. Use list_modules para ver os slugs.'], true);
        case 'list_segments':
            $list = array_map(
                fn ($s) => array_intersect_key($s, array_flip(['slug', 'name', 'summary', 'url'])),
                $d['segments'] ?? []
            );
            return tool_result(['segments' => $list]);
        case 'get_segment':
            $s = find_by_slug($d['segments'] ?? [], $args['slug'] ?? null);
            return $s ? tool_result($s) : tool_result(['error' => 'Tipo de negócio não encontrado. Use list_segments para ver os slugs.'], true);
        case 'list_screens':
            $area = is_string($args['area'] ?? null) ? $args['area'] : null;
            $status = is_string($args['status'] ?? null) ? $args['status'] : null;
            $new = is_bool($args['new'] ?? null) ? $args['new'] : null;
            $list = [];
            foreach ($d['screens'] ?? [] as $sc) {
                if (($area !== null && $sc['area'] !== $area) || ($status !== null && $sc['status'] !== $status)
                    || ($new !== null && $sc['new'] !== $new)) {
                    continue;
                }
                $list[] = array_intersect_key($sc, array_flip(['slug', 'name', 'area', 'where', 'summary', 'status', 'new']));
            }
            return tool_result(['screens' => $list]);
        case 'get_screen':
            $sc = find_by_slug($d['screens'] ?? [], $args['slug'] ?? null);
            return $sc ? tool_result($sc) : tool_result(['error' => 'Tela não encontrada. Use list_screens para ver os slugs.'], true);
    }
    return null;
}

function handle($msg): ?array
{
    if (!is_array($msg) || ($msg['jsonrpc'] ?? null) !== '2.0' || !is_string($msg['method'] ?? null)) {
        return rpc_error($msg['id'] ?? null, -32600, 'Invalid Request');
    }
    if (!array_key_exists('id', $msg)) {
        return null; // notificação (ex.: notifications/initialized): sem resposta
    }
    $id = $msg['id'];
    $params = is_array($msg['params'] ?? null) ? $msg['params'] : [];

    switch ($msg['method']) {
        case 'initialize':
            $asked = $params['protocolVersion'] ?? null;
            $d = data();
            return ['jsonrpc' => '2.0', 'id' => $id, 'result' => [
                'protocolVersion' => in_array($asked, PROTOCOLS, true) ? $asked : PROTOCOLS[0],
                'capabilities' => ['tools' => ['listChanged' => false]],
                'serverInfo' => $d['server'] ?? ['name' => 'veddi', 'version' => '1.0.0'],
                'instructions' => $d['instructions'] ?? '',
            ]];
        case 'ping':
            return ['jsonrpc' => '2.0', 'id' => $id, 'result' => new stdClass()];
        case 'tools/list':
            return ['jsonrpc' => '2.0', 'id' => $id, 'result' => ['tools' => tool_list()]];
        case 'tools/call':
            $name = $params['name'] ?? null;
            $args = is_array($params['arguments'] ?? null) ? $params['arguments'] : [];
            $result = is_string($name) ? call_tool($name, $args) : null;
            return $result === null
                ? rpc_error($id, -32602, 'Ferramenta desconhecida: ' . (is_string($name) ? $name : '?'))
                : ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result];
        case 'resources/list':
            return ['jsonrpc' => '2.0', 'id' => $id, 'result' => ['resources' => []]];
        case 'prompts/list':
            return ['jsonrpc' => '2.0', 'id' => $id, 'result' => ['prompts' => []]];
    }
    return rpc_error($id, -32601, 'Method not found: ' . $msg['method']);
}

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'OPTIONS') {
    send(204);
}
if ($method !== 'POST') {
    header('Allow: POST, OPTIONS');
    send(405, [
        'error' => 'Servidor MCP (Streamable HTTP): envie JSON-RPC 2.0 por POST.',
        'serverCard' => 'https://veddi.com.br/.well-known/mcp/server-card.json',
    ]);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > MAX_BODY) {
    send(413, rpc_error(null, -32600, 'Request too large'));
}

$raw = (string) file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if (strlen($raw) > MAX_BODY) {
    send(413, rpc_error(null, -32600, 'Request too large'));
}
$input = json_decode($raw, true);
if ($input === null && json_last_error() !== JSON_ERROR_NONE) {
    send(400, rpc_error(null, -32700, 'Parse error'));
}

$isBatch = is_array($input) && array_is_list($input) && $input !== [];
$responses = array_values(array_filter(array_map('handle', $isBatch ? $input : [$input])));

if (!$responses) {
    send(202);
}
send(200, $isBatch ? $responses : $responses[0]);
