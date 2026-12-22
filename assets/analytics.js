// First-party attribution: AI / search / referral sources, no cookies or PII.
(function () {
  const ENDPOINT = "/api/event";
  const ATTR_KEY = "warpgen:attr:v1";
  const LANDED_KEY = "warpgen:landed:v1";
  const enabled = navigator.doNotTrack !== "1" && location.protocol !== "file:";

  const AI_HOSTS = [
    ["chatgpt.com", "chatgpt"],
    ["chat.openai.com", "chatgpt"],
    ["openai.com", "chatgpt"],
    ["perplexity.ai", "perplexity"],
    ["claude.ai", "claude"],
    ["anthropic.com", "claude"],
    ["gemini.google.com", "gemini"],
    ["bard.google.com", "gemini"],
    ["copilot.microsoft.com", "copilot"],
    ["edgeservices.bing.com", "copilot"],
    ["grok.com", "grok"],
    ["x.ai", "grok"],
    ["grok.x.ai", "grok"],
    ["you.com", "you"],
    ["poe.com", "poe"],
    ["meta.ai", "meta"],
    ["chat.deepseek.com", "deepseek"],
    ["kimi.moonshot.cn", "kimi"],
    ["www.kimi.com", "kimi"],
    ["kimi.com", "kimi"],
    ["doubao.com", "doubao"],
    ["www.doubao.com", "doubao"],
    ["tongyi.aliyun.com", "tongyi"],
    ["chat.qwen.ai", "tongyi"],
    ["alice.yandex.ru", "alice"]
  ];

  const SEARCH_HOSTS = [
    ["google.", "google"],
    ["bing.com", "bing"],
    ["yandex.", "yandex"],
    ["ya.ru", "yandex"],
    ["duckduckgo.com", "duckduckgo"],
    ["search.brave.com", "brave"],
    ["baidu.com", "baidu"]
  ];

  const SOCIAL_HOSTS = [
    ["t.me", "telegram"],
    ["telegram.org", "telegram"],
    ["telegram.me", "telegram"],
    ["vk.com", "vk"],
    ["ok.ru", "ok"],
    ["reddit.com", "reddit"],
    ["x.com", "x"],
    ["twitter.com", "x"],
    ["facebook.com", "facebook"],
    ["youtube.com", "youtube"]
  ];

  function hostOf(value) {
    if (!value || typeof value !== "string") return "";
    try {
      return new URL(value).hostname.replace(/^www\./, "").toLowerCase();
    } catch (err) {
      return "";
    }
  }

  function matchHost(host, pairs) {
    if (!host) return "";
    for (let i = 0; i < pairs.length; i += 1) {
      const needle = pairs[i][0];
      if (host === needle || host.endsWith("." + needle) || host.includes(needle)) {
        return pairs[i][1];
      }
    }
    return "";
  }

  function landingPath() {
    var path = (location.pathname || "/").replace(/\/+$/, "") || "/";
    if (path === "/en") return "/en";
    return path;
  }

  function classifyUtm(params) {
    const raw = (params.get("utm_source") || params.get("ref") || "").toLowerCase().slice(0, 40);
    if (!raw) return null;
    if (/chatgpt|openai|gpt/.test(raw)) return { channel: "ai", source: "chatgpt" };
    if (/perplexity/.test(raw)) return { channel: "ai", source: "perplexity" };
    if (/claude|anthropic/.test(raw)) return { channel: "ai", source: "claude" };
    if (/gemini|bard/.test(raw)) return { channel: "ai", source: "gemini" };
    if (/copilot/.test(raw)) return { channel: "ai", source: "copilot" };
    if (/grok/.test(raw)) return { channel: "ai", source: "grok" };
    if (/google/.test(raw)) return { channel: "search", source: "google" };
    if (/yandex/.test(raw)) return { channel: "search", source: "yandex" };
    if (/bing/.test(raw)) return { channel: "search", source: "bing" };
    return { channel: "referral", source: raw.replace(/[^a-z0-9._-]/g, "").slice(0, 32) || "utm" };
  }

  function classifyVisit() {
    const params = new URLSearchParams(location.search);
    const utm = classifyUtm(params);
    if (utm) {
      return {
        channel: utm.channel,
        source: utm.source,
        referrer_host: hostOf(document.referrer),
        landing: landingPath()
      };
    }

    const refHost = hostOf(document.referrer);
    const selfHost = location.hostname.replace(/^www\./, "").toLowerCase();
    if (!refHost || refHost === selfHost) {
      return {
        channel: refHost === selfHost ? "internal" : "direct",
        source: refHost === selfHost ? "internal" : "direct",
        referrer_host: refHost,
        landing: landingPath()
      };
    }

    const ai = matchHost(refHost, AI_HOSTS);
    if (ai) {
      return { channel: "ai", source: ai, referrer_host: refHost, landing: landingPath() };
    }

    // Bing chat / Copilot often arrives as bing.com with a chat path; treat known chat referrers as AI.
    if (refHost.indexOf("bing.com") !== -1 && /\/(chat|copilot)/i.test(document.referrer)) {
      return { channel: "ai", source: "copilot", referrer_host: refHost, landing: landingPath() };
    }

    const search = matchHost(refHost, SEARCH_HOSTS);
    if (search) {
      return { channel: "search", source: search, referrer_host: refHost, landing: landingPath() };
    }

    const social = matchHost(refHost, SOCIAL_HOSTS);
    if (social) {
      return { channel: "social", source: social, referrer_host: refHost, landing: landingPath() };
    }

    return {
      channel: "referral",
      source: "referral",
      referrer_host: refHost,
      landing: landingPath()
    };
  }

  function readStored() {
    try {
      const raw = sessionStorage.getItem(ATTR_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (err) {
      return null;
    }
  }

  function writeStored(attr) {
    try {
      sessionStorage.setItem(ATTR_KEY, JSON.stringify(attr));
    } catch (err) {
      // private mode
    }
  }

  function getAttribution() {
    const stored = readStored();
    if (stored && stored.channel && stored.source) return stored;
    const attr = classifyVisit();
    writeStored(attr);
    return attr;
  }

  function send(event, props) {
    const payload = JSON.stringify({ event: event, props: props });
    try {
      if (navigator.sendBeacon) {
        navigator.sendBeacon(ENDPOINT, new Blob([payload], { type: "application/json" }));
        return;
      }
      fetch(ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: payload,
        keepalive: true
      }).catch(function () {});
    } catch (err) {
      // analytics must never block generation
    }
  }

  function pushDataLayer(event, props) {
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({
        event: "warpgen_" + event,
        warpgen_channel: props.channel,
        warpgen_source: props.source,
        warpgen_protocol: props.protocol || undefined
      });
    } catch (err) {
      // GTM is optional
    }
  }

  function trackEvent(event, extra) {
    if (!enabled) return;
    const attr = getAttribution();
    const props = Object.assign(
      {
        channel: attr.channel,
        source: attr.source,
        landing: attr.landing
      },
      extra || {}
    );
    if (attr.referrer_host) props.referrer_host = attr.referrer_host;
    send(event, props);
    pushDataLayer(event, props);
  }

  function trackLandingOnce() {
    if (!enabled) return;
    try {
      if (sessionStorage.getItem(LANDED_KEY)) return;
      sessionStorage.setItem(LANDED_KEY, "1");
    } catch (err) {
      // still send the landing if storage is blocked
    }
    trackEvent("landing", { lang: (document.documentElement.lang || "").slice(0, 8) });
  }

  window.WarpGenAnalytics = {
    trackEvent: trackEvent,
    getAttribution: getAttribution
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", trackLandingOnce);
  } else {
    trackLandingOnce();
  }
})();
