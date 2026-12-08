// 共用工具：CORS 来源校验与 Serverless 实例内的简易速率限制

function getClientIp(req) {
  const forwarded = req.headers['x-forwarded-for'];
  if (typeof forwarded === 'string' && forwarded.length > 0) {
    return forwarded.split(',')[0].trim();
  }
  return req.socket && req.socket.remoteAddress ? req.socket.remoteAddress : 'unknown';
}

// 返回 null 表示请求没有 Origin（同源或非浏览器），返回 '' 表示来源不受信任
function resolveAllowedOrigin(req) {
  const origin = req.headers.origin;
  if (!origin) return null;

  try {
    const url = new URL(origin);
    if (url.hostname === 'localhost' || url.hostname === '127.0.0.1') return origin;

    const host = (req.headers.host || '').split(':')[0];
    if (host && url.hostname === host) return origin;

    const extra = (process.env.ALLOWED_ORIGINS || '')
      .split(',')
      .map((item) => item.trim())
      .filter(Boolean);
    return extra.includes(origin) ? origin : '';
  } catch (err) {
    return '';
  }
}

// 设置 CORS 头；返回 false 表示来源不受信任
function applyCors(req, res, methods = 'POST, OPTIONS') {
  res.setHeader('Vary', 'Origin');
  const origin = resolveAllowedOrigin(req);
  if (origin === '') return false;
  if (origin) {
    res.setHeader('Access-Control-Allow-Origin', origin);
    res.setHeader('Access-Control-Allow-Methods', methods);
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  }
  return true;
}

function checkRateLimit(store, ip, windowMs, max) {
  const now = Date.now();
  const bucket = store.get(ip);

  if (!bucket || now - bucket.start >= windowMs) {
    if (store.size > 5000) {
      for (const [key, value] of store) {
        if (now - value.start >= windowMs) store.delete(key);
      }
    }
    store.set(ip, { start: now, count: 1 });
    return { allowed: true, retryAfter: 0 };
  }

  bucket.count += 1;
  if (bucket.count > max) {
    return {
      allowed: false,
      retryAfter: Math.ceil((bucket.start + windowMs - now) / 1000),
    };
  }
  return { allowed: true, retryAfter: 0 };
}

module.exports = { getClientIp, resolveAllowedOrigin, applyCors, checkRateLimit };
