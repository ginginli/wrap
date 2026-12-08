const crypto = require('crypto');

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

module.exports = async function handler(req, res) {
  // 允许跨域（方便本地调试或独立前端调用）
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  try {
    const { privateKey, publicKey } = generateWireGuardKeys();
    const licenseKey = (req.body && req.body.license) || (req.query && req.query.license) || '';

    const cfHeaders = {
      'Content-Type': 'application/json; charset=UTF-8',
      'User-Agent': 'okhttp/3.12.1',
      'CF-Client-Version': 'a-6.11-2223',
    };

    // 第一步：向 Cloudflare 注册新设备
    const regResponse = await fetch('https://api.cloudflareclient.com/v0a2158/reg', {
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
      const errText = await regResponse.text();
      return res.status(502).json({
        success: false,
        error: `Cloudflare API error: ${regResponse.status}`,
        detail: errText,
      });
    }

    const data = await regResponse.json();
    const deviceId = data.id;
    const token = data.token;
    let warpPlusApplied = false;

    // 第二步（可选）：如果用户填了 WARP+ 密钥，则自动绑定升级
    if (licenseKey && typeof licenseKey === 'string' && licenseKey.trim().length > 0) {
      const bindResponse = await fetch(
        `https://api.cloudflareclient.com/v0a2158/reg/${deviceId}/account`,
        {
          method: 'PUT',
          headers: {
            ...cfHeaders,
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ license: licenseKey.trim() }),
        }
      );
      if (bindResponse.ok) {
        warpPlusApplied = true;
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
    });
  } catch (err) {
    return res.status(500).json({
      success: false,
      error: err.message || 'Internal Server Error',
    });
  }
};
