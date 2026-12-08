const crypto = require('crypto');
const { getClientIp, applyCors, checkRateLimit } = require('../lib/http');

const CF_API_BASE = 'https://api.cloudflareclient.com/v0a2158';
const UPSTREAM_TIMEOUT_MS = 4000;
const RATE_LIMIT_WINDOW_MS = 10 * 60 * 1000;
const RATE_LIMIT_MAX = 10;
const LICENSE_RE = /^[A-Za-z0-9]{8}-[A-Za-z0-9]{8}-[A-Za-z0-9]{8}$/;

// Serverless 实例复用时共享计数，冷启动会重置：只能挡住明显的批量刷取
const rateBuckets = globalThis.__warpRateBuckets || (globalThis.__warpRateBuckets = new Map());

// 使用 Node.js 原生 crypto 生成标准的 WireGuard (X25519) 密钥对
function generateWireGuardKeys() {
  const { privateKey, publicKey } = crypto.generateKeyPairSync('x25519');
  const privDer = privateKey.export({ type: 'pkcs8', format: 'der' });
  const pubDer = publicKey.export({ type: 'spki', format: 'der' });

  // X25519 的原始 32 字节密钥位于 DER 编码的末尾
  return {
    privateKey: privDer.subarray(privDer.length - 32).toString('base64'),
    publicKey: pubDer.subarray(pubDer.length - 32).toString('base64'),
  };
}

// 将 Cloudflare 返回的 client_id 转为 Clash / Sing-box 所需的 reserved 数组
function decodeReserved(clientId) {
  if (!clientId) return [0, 0, 0];
  const buf = Buffer.from(clientId, 'base64');
  return [buf[0] || 0, buf[1] || 0, buf[2] || 0];
}

async function fetchWithRetry(url, options, attempts = 2) {
  let lastError;

  for (let attempt = 0; attempt < attempts; attempt++) {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), UPSTREAM_TIMEOUT_MS);

    try {
      const response = await fetch(url, { ...options, signal: controller.signal });
      clearTimeout(timeoutId);

      if (response.status >= 500 && attempt < attempts - 1) {
        lastError = new Error(`Upstream ${response.status}`);
        continue;
      }
      return response;
    } catch (err) {
      clearTimeout(timeoutId);
      lastError = err;
      if (attempt === attempts - 1) throw err;
    }
  }

  throw lastError;
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Vary', 'Origin');

  if (!applyCors(req, res)) {
    return res.status(403).json({ success: false, error: 'origin_not_allowed' });
  }

  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST, OPTIONS');
    return res.status(405).json({ success: false, error: 'method_not_allowed' });
  }

  const rate = checkRateLimit(rateBuckets, getClientIp(req), RATE_LIMIT_WINDOW_MS, RATE_LIMIT_MAX);
  if (!rate.allowed) {
    res.setHeader('Retry-After', String(rate.retryAfter));
    return res.status(429).json({
      success: false,
      error: 'rate_limited',
      retryAfter: rate.retryAfter,
    });
  }

  let licenseKey = '';
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : req.body || {};
    licenseKey = typeof body.license === 'string' ? body.license.trim() : '';
  } catch (err) {
    return res.status(400).json({ success: false, error: 'invalid_json' });
  }

  if (licenseKey && !LICENSE_RE.test(licenseKey)) {
    return res.status(400).json({ success: false, error: 'invalid_license' });
  }

  try {
    const { privateKey, publicKey } = generateWireGuardKeys();

    const cfHeaders = {
      'Content-Type': 'application/json; charset=UTF-8',
      'User-Agent': 'okhttp/3.12.1',
      'CF-Client-Version': 'a-6.11-2223',
    };

    // 第一步：向 Cloudflare 注册新设备
    const regResponse = await fetchWithRetry(`${CF_API_BASE}/reg`, {
      method: 'POST',
      headers: cfHeaders,
      body: JSON.stringify({
        key: publicKey,
        install_id: '',
        fcm_token: '',
        tos: new Date().toISOString(),
        model: 'Android',
        serial_number: '',
        locale: 'ru_RU',
      }),
    });

    if (!regResponse.ok) {
      if (regResponse.status === 429) {
        return res.status(503).json({ success: false, error: 'upstream_busy' });
      }
      return res.status(502).json({
        success: false,
        error: 'upstream_error',
        upstreamStatus: regResponse.status,
      });
    }

    const data = await regResponse.json();
    const deviceId = data.id;
    const token = data.token;
    const warnings = [];
    let warpPlusApplied = false;

    // 第二步（可选）：如果用户填了 WARP+ 密钥，则自动绑定升级
    if (licenseKey) {
      try {
        const bindResponse = await fetchWithRetry(
          `${CF_API_BASE}/reg/${deviceId}/account`,
          {
            method: 'PUT',
            headers: {
              ...cfHeaders,
              Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ license: licenseKey }),
          },
          1
        );
        warpPlusApplied = bindResponse.ok;
        if (!bindResponse.ok) warnings.push('license_bind_failed');
      } catch (err) {
        warnings.push('license_bind_failed');
      }
    }

    const cfg = data.config || {};
    const addresses = (cfg.interface && cfg.interface.addresses) || {};
    const peer = (cfg.peers && cfg.peers[0]) || {};

    return res.status(200).json({
      success: true,
      privateKey,
      publicKey,
      ipv4: addresses.v4 || '172.16.0.2',
      ipv6: addresses.v6 || '',
      peerPublicKey: peer.public_key || 'bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=',
      clientId: cfg.client_id || '',
      reserved: decodeReserved(cfg.client_id),
      warpPlus: warpPlusApplied,
      warnings,
    });
  } catch (err) {
    console.error('warp registration failed:', err && err.message);
    return res.status(500).json({ success: false, error: 'internal_error' });
  }
};
