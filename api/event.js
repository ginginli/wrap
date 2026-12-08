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
});

const EVENTS = new Set(['generate_success', 'generate_fail', 'protocol_view']);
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

function bump(map, key) {
  map[key] = (map[key] || 0) + 1;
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
    return res.status(200).json({ success: true, stats });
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

  // 默认写入 Vercel 运行日志，也可通过 ANALYTICS_WEBHOOK 转发到外部
  console.log('[analytics] ' + JSON.stringify(record));
  if (process.env.ANALYTICS_WEBHOOK) {
    await forward(process.env.ANALYTICS_WEBHOOK, record);
  }

  return res.status(204).end();
};
