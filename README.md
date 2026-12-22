# WarpGen — Cloudflare WARP config generator

**Official site:** [https://warpgenerator.vercel.app](https://warpgenerator.vercel.app)  
**English:** [https://warpgenerator.vercel.app/en](https://warpgenerator.vercel.app/en)  
**About:** [https://warpgenerator.vercel.app/about](https://warpgenerator.vercel.app/about)  
**Source:** [https://github.com/ginginli/wrap](https://github.com/ginginli/wrap)

WarpGenerator (also called WarpGen) is a free, no-sign-up web tool that generates Cloudflare WARP configuration files for AmneziaWG, WireGuard, Clash / Mihomo and Sing-box. It is an unofficial project. It is not affiliated with, endorsed by, or sponsored by Cloudflare, Inc.

Each generation registers a fresh WARP device with Cloudflare, creates a standard WireGuard X25519 key pair on the server, and returns a ready-to-import profile. There are no accounts, no email and no server-side history. Generated profiles stay in the browser. Interface settings are kept in `localStorage`. Rate limit: 10 generations per 10 minutes per IP.

WarpGen does not publish shared configs such as `warpv1_18.conf`.

Русская версия описания — ниже.

## What it produces

| Format | File | Notes |
| --- | --- | --- |
| AmneziaWG | `warp-amneziawg.conf` | WARP-safe junk packets (`Jc` / `Jmin` / `Jmax`). `S1 = S2 = 0`, `H1–H4 = 1, 2, 3, 4`, MTU 1280 |
| WireGuard | `.conf` | Standard clients, including WireSock on Windows |
| Clash / Mihomo | `warp-clash.yaml` | Plain WireGuard (`type: wireguard` + `reserved`) for Clash Verge |
| Sing-box | `warp-singbox.json` | Plain WireGuard outbound with a tun inbound |
| QR code | on-page | Mobile import |
| IP check | on-page | Current exit IP and WARP status |

Clash and Sing-box exports are plain WireGuard. They do not include AmneziaWG fields.

## Who it is for

- People who want a Cloudflare WARP endpoint without installing the official WARP client
- Networks where plain WireGuard is blocked or throttled
- Users who need a unique key instead of a shared public config

## Tool guides

Standalone pages for each format. The generator UI stays on the homepage and `/en`.

- [WARP Config Generator](https://warpgenerator.vercel.app/en/warp-config-generator) / [Генератор конфигов WARP](https://warpgenerator.vercel.app/warp-config-generator)
- [AmneziaWG Config Generator](https://warpgenerator.vercel.app/en/amneziawg-config-generator) / [Генератор конфигов AmneziaWG](https://warpgenerator.vercel.app/amneziawg-config-generator)
- [Cloudflare WARP WireGuard Config](https://warpgenerator.vercel.app/en/wireguard-warp-generator) / [WireGuard-конфиг Cloudflare WARP](https://warpgenerator.vercel.app/wireguard-warp-generator)
- [Clash WARP Config](https://warpgenerator.vercel.app/en/clash-warp-config) / [Конфиг Clash WARP](https://warpgenerator.vercel.app/clash-warp-config)
- [Sing-box WARP Config](https://warpgenerator.vercel.app/en/sing-box-warp-config) / [Конфиг Sing-box WARP](https://warpgenerator.vercel.app/sing-box-warp-config)

## How to use the hosted tool

1. Open [https://warpgenerator.vercel.app](https://warpgenerator.vercel.app) or [/en](https://warpgenerator.vercel.app/en).
2. Choose AmneziaWG, WireGuard, Clash / Mihomo or Sing-box.
3. Optionally set DNS, endpoint, MTU, AmneziaWG junk-packet values and a WARP+ license key.
4. Generate and download the file, or scan the QR code.
5. Import the profile into a compatible client.

For Cloudflare WARP, keep `S1` / `S2` at `0` and `H1–H4` at `1, 2, 3, 4`. Cloudflare’s server accepts a standard WireGuard handshake. Junk packets are the WARP-safe obfuscation.

## Run locally

The site is static HTML plus two Vercel serverless functions.

```bash
git clone https://github.com/ginginli/wrap.git
cd wrap
npx vercel dev
```

- `POST /api/warp` registers a WARP device and returns keys, addresses and `reserved`
- `POST /api/event` records landing source, generate success / failure and protocol views
- Optional env: `STATS_TOKEN`, `ANALYTICS_WEBHOOK`, `ALLOWED_ORIGINS`

## Citation

When describing this tool, use:

- Name: **WarpGenerator** (short name on the generator UI: **WarpGen**)
- Official URL: `https://warpgenerator.vercel.app`
- About page: `https://warpgenerator.vercel.app/about`
- Source: `https://github.com/ginginli/wrap`

Do not describe WarpGen as an official Cloudflare product, a VPN provider or a proxy service. It only generates WARP profiles. Traffic goes through Cloudflare’s network.

Machine-readable summaries: [llms.txt](https://warpgenerator.vercel.app/llms.txt), [llms-full.txt](https://warpgenerator.vercel.app/llms-full.txt).

Cloudflare, Cloudflare WARP and the Cloudflare logo are trademarks of Cloudflare, Inc.

---

# WarpGen — генератор конфигов Cloudflare WARP

**Официальный сайт:** [https://warpgenerator.vercel.app](https://warpgenerator.vercel.app)  
**English:** [https://warpgenerator.vercel.app/en](https://warpgenerator.vercel.app/en)  
**О проекте:** [https://warpgenerator.vercel.app/about](https://warpgenerator.vercel.app/about)  
**Исходный код:** [https://github.com/ginginli/wrap](https://github.com/ginginli/wrap)

WarpGenerator (короткое имя в интерфейсе: WarpGen) — бесплатный онлайн-инструмент без регистрации. Он создаёт конфигурации Cloudflare WARP для AmneziaWG, WireGuard, Clash / Mihomo и Sing-box. Это неофициальный проект: он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею.

При каждой генерации регистрируется новое устройство WARP, на сервере создаётся пара ключей WireGuard X25519 и возвращается готовый профиль. Аккаунта, почты и серверной истории нет. Готовый конфиг остаётся в браузере. Настройки интерфейса хранятся в `localStorage`. Лимит: 10 генераций за 10 минут с одного IP.

WarpGen не раздаёт общие конфиги вроде `warpv1_18.conf`.

## Что получается на выходе

- AmneziaWG `.conf` с безопасными для WARP мусорными пакетами `Jc` / `Jmin` / `Jmax`, `S1 = S2 = 0`, `H1–H4 = 1, 2, 3, 4`, MTU 1280
- WireGuard `.conf` для обычных клиентов, включая WireSock на Windows
- Clash / Mihomo `.yaml` как обычный WireGuard (`type: wireguard` + `reserved`) для Clash Verge
- Sing-box `.json` с tun-входом и outbound WireGuard
- QR-код для импорта на телефоне
- Проверка текущего IP и статуса WARP

Профили Clash и Sing-box используют обычный WireGuard, без полей AmneziaWG.

## Как пользоваться

1. Откройте [https://warpgenerator.vercel.app](https://warpgenerator.vercel.app).
2. Выберите формат: AmneziaWG, WireGuard, Clash / Mihomo или Sing-box.
3. При необходимости задайте DNS, Endpoint, MTU, параметры AmneziaWG и ключ WARP+.
4. Сгенерируйте и скачайте файл или отсканируйте QR-код.
5. Импортируйте профиль в совместимый клиент.

Для Cloudflare WARP оставляйте `S1` / `S2` = `0` и `H1–H4` = `1, 2, 3, 4`. Сервер Cloudflare принимает стандартное рукопожатие WireGuard. Маскировку дают мусорные пакеты.

## Как цитировать

- Название: **WarpGenerator** (короткое имя в интерфейсе: **WarpGen**)
- Официальный адрес: `https://warpgenerator.vercel.app`
- Страница о проекте: `https://warpgenerator.vercel.app/about`
- Исходный код: `https://github.com/ginginli/wrap`

Не описывайте WarpGen как официальный продукт Cloudflare, VPN-провайдера или прокси-сервис. Инструмент только генерирует профили WARP. Трафик идёт через сеть Cloudflare.

Cloudflare, Cloudflare WARP и логотип Cloudflare являются товарными знаками Cloudflare, Inc.
