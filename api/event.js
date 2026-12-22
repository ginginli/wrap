const { getClientIp, applyCors, checkRateLimit } = require('../lib/http');

const RATE_WINDOW_MS = 60 * 1000;
const RATE_MAX = 120;

const buckets = globalThis.__eventRateBuckets || (globalThis.__eventRateBuckets = new Map());

// 计数器只在单个 Serverless 实例内有效，仅用于快速观察趋势
const stats = globalThis.__eventStats || (globalThis.__eventStats = {
  startedAt: new Date().toISOString(),
  total: 0,
  events: {},
  protocols: {},
  reasons: {},
  channels: {},
  sources: {},
  aiSources: {},
  landings: 0,
  conversions: 0,
  aiLandings: 0,
  aiConversions: 0,
});

const EVENTS = new Set(['generate_success', 'generate_fail', 'protocol_view', 'landing']);
const PROTOCOLS = new Set(['amneziawg', 'wireguard', 'clash', 'singbox']);
const REASONS = new Set([
  'timeout',
  'rate_limited',
  'invalid_license',
  'origin_not_allowed',
  'upstream_busy',
  'upstream_error',
  'network',
  'http_error',
  'api_error',
]);
const CHANNELS = new Set(['ai', 'search', 'social', 'referral', 'direct', 'internal']);
const SOURCES = new Set([
  'chatgpt',
  'perplexity',
  'claude',
  'gemini',
  'copilot',
  'grok',
  'you',
  'poe',
  'meta',
  'deepseek',
  'kimi',
  'doubao',
  'tongyi',
  'alice',
  'google',
  'bing',
  'yandex',
  'duckduckgo',
  'brave',
  'baidu',
  'telegram',
  'vk',
  'ok',
  'reddit',
  'x',
  'facebook',
  'youtube',
  'direct',
  'internal',
  'referral',
  'utm',
]);
const LANDING_RE =
  /^\/(?:about|en(?:\/(?:warp-config-generator|amneziawg-config-generator|wireguard-warp-generator|clash-warp-config|sing-box-warp-config))?|(?:warp-config-generator|amneziawg-config-generator|wireguard-warp-generator|clash-warp-config|sing-box-warp-config))?$/;
const LANGS = new Set(['ru', 'en', 'ru-RU', 'en-US', 'en-GB']);

function bump(map, key) {
  map[key] = (map[key] || 0) + 1;
}

function cleanHost(value) {
  if (typeof value !== 'string') return '';
  const host = value.trim().toLowerCase().replace(/^www\./, '');
  if (!/^[a-z0-9.-]{1,80}$/.test(host)) return '';
  return host;
}

function cleanSource(value) {
  if (typeof value !== 'string') return '';
  const source = value.trim().toLowerCase().slice(0, 32);
  if (SOURCES.has(source)) return source;
  if (/^[a-z0-9._-]{1,32}$/.test(source)) return source;
  return '';
}

// 只接受白名单字段，避免客户端把任意内容写进日志
function sanitizeProps(props) {
  const clean = {};
  if (!props || typeof props !== 'object') return clean;

  if (PROTOCOLS.has(props.protocol)) clean.protocol = props.protocol;
  if (typeof props.warp_plus === 'boolean') clean.warp_plus = props.warp_plus;
  if (REASONS.has(props.reason)) clean.reason = props.reason;
  if (Number.isInteger(props.status) && props.status >= 100 && props.status <= 599) {
    clean.status = props.status;
  }
  if (CHANNELS.has(props.channel)) clean.channel = props.channel;
  const source = cleanSource(props.source);
  if (source) clean.source = source;
  const host = cleanHost(props.referrer_host);
  if (host) clean.referrer_host = host;
  if (typeof props.landing === 'string') {
    const landing = props.landing.replace(/\/+$/, '') || '/';
    if (LANDING_RE.test(landing) && landing.length <= 64) clean.landing = landing;
  }
  if (LANGS.has(props.lang)) clean.lang = props.lang;
  return clean;
}

async function forward(webhook, record) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 2000);
  try {
    await fetch(webhook, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(record),
      signal: controller.signal,
    });
  } catch (err) {
    // 转发失败不影响事件的记录
  } finally {
    clearTimeout(timeoutId);
  }
}

function conversionRate(success, visits) {
  if (!visits) return 0;
  return Math.round((success / visits) * 1000) / 10;
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');

  if (!applyCors(req, res, 'GET, POST, OPTIONS')) {
    return res.status(403).json({ success: false, error: 'origin_not_allowed' });
  }

  // 读取聚合数据需要 STATS_TOKEN，未配置时保持隐藏
  if (req.method === 'GET') {
    const token = process.env.STATS_TOKEN;
    const provided =
      (req.query && req.query.token) || req.headers['x-stats-token'] || '';
    if (!token || provided !== token) {
      return res.status(404).json({ success: false });
    }
    return res.status(200).json({
      success: true,
      stats: {
        ...stats,
        conversionRate: conversionRate(stats.conversions, stats.landings),
        aiConversionRate: conversionRate(stats.aiConversions, stats.aiLandings),
      },
    });
  }

  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'GET, POST, OPTIONS');
    return res.status(405).json({ success: false, error: 'method_not_allowed' });
  }

  const rate = checkRateLimit(buckets, getClientIp(req), RATE_WINDOW_MS, RATE_MAX);
  if (!rate.allowed) {
    return res.status(429).json({ success: false, error: 'rate_limited' });
  }

  let body;
  try {
    body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : req.body;
  } catch (err) {
    return res.status(400).json({ success: false, error: 'invalid_json' });
  }

  if (!body || typeof body !== 'object' || !EVENTS.has(body.event)) {
    return res.status(400).json({ success: false, error: 'invalid_event' });
  }

  const props = sanitizeProps(body.props);
  const record = { event: body.event, props, ts: new Date().toISOString() };

  stats.total += 1;
  bump(stats.events, record.event);
  if (props.protocol && record.event !== 'protocol_view') bump(stats.protocols, props.protocol);
  if (props.reason) bump(stats.reasons, props.reason);
  if (props.channel) bump(stats.channels, props.channel);
  if (props.source) bump(stats.sources, props.source);

  if (record.event === 'landing') {
    stats.landings += 1;
    if (props.channel === 'ai') {
      stats.aiLandings += 1;
      if (props.source) bump(stats.aiSources, props.source);
    }
  }
  if (record.event === 'generate_success') {
    stats.conversions += 1;
    if (props.channel === 'ai') stats.aiConversions += 1;
  }

  // 默认写入 Vercel 运行日志，也可通过 ANALYTICS_WEBHOOK 转发到外部
  console.log('[analytics] ' + JSON.stringify(record));
  if (process.env.ANALYTICS_WEBHOOK) {
    await forward(process.env.ANALYTICS_WEBHOOK, record);
  }

  return res.status(204).end();
};
