#!/usr/bin/env python3
"""Generate bilingual WarpGen tool-solution pages from structured copy."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://warpgenerator.vercel.app"
TODAY = "2026-12-22"

PAGES = [
    {
        "slug": "warp-config-generator",
        "format": None,
        "en": {
            "title": "WARP Config Generator — Free Cloudflare WARP Config | WarpGen",
            "description": "WARP config generator for a personal Cloudflare WARP profile. Download AmneziaWG, WireGuard, Clash or Sing-box files with unique keys, no sign-up.",
            "keywords": "warp config generator, warp generator, cloudflare warp config, generate warp config, download warp config",
            "h1": "WARP Config Generator",
            "lead": "Create a personal Cloudflare WARP configuration file without the official WARP app. WarpGen registers a new device and returns a ready profile for AmneziaWG, WireGuard, Clash or Sing-box.",
            "problem_h": "What problem a WARP config generator solves",
            "problem": [
                "People search for a WARP config generator when they need the WireGuard keys and addresses of a Cloudflare WARP device, but they do not want to install or rely on the official 1.1.1.1 / WARP client. The official app hides those keys, talks to a fixed domain, and uses plain WireGuard. On filtered networks that combination often fails. A generator turns the same WARP service into a file you can import into the client you already use.",
                "The other common need is a file that is actually yours. Lists of warpv1_18.conf downloads are someone else’s device. Those shared keys slow down, get revoked, and send your traffic through a profile other people already use. A generator exists so each run creates a fresh WARP identity instead of recycling a public config.",
            ],
            "why_h": "Why generate the config instead of installing the official app",
            "why": [
                "The official client is the right choice if it connects on your network and you only need a simple WARP tunnel. You need a generator when that client is blocked, when you want AmneziaWG junk packets, or when the rest of your setup already lives in Clash, Mihomo or Sing-box.",
                "WarpGen is an unofficial tool. It does not replace Cloudflare, sell WARP+, or relay your traffic. After you import the file, your device talks to Cloudflare’s network directly. The site only creates the keys and writes the profile.",
            ],
            "clients_h": "Which clients this WARP config generator supports",
            "clients_intro": "One generation can be exported in four formats. Pick the format that matches the app you will actually open.",
            "clients": [
                ("AmneziaWG / Amnezia VPN", "warp-amneziawg.conf or QR. Use this when plain WireGuard is blocked and you need WARP-safe junk packets."),
                ("WireGuard / WireSock", "warp-wg.conf. Standard WireGuard for the official WireGuard apps and WireSock on Windows."),
                ("Clash Verge / Mihomo", "warp-clash.yaml. A full profile with proxies, a PROXY group and rules, not a bare .conf."),
                ("Sing-box / NekoBox", "warp-singbox.json. Tun inbound plus a WireGuard outbound with the WARP reserved field."),
            ],
            "generate_h": "How to generate a WARP config",
            "generate": [
                "Open the WarpGen generator. Leave the default endpoint unless you already know a port that works on your network.",
                "Choose the format for your client: AmneziaWG, WireGuard, Clash / Mihomo or Sing-box.",
                "Click Generate config. The server registers a new Cloudflare WARP device and fills the profile with fresh keys, addresses and reserved values.",
                "Download the file, copy the text, or show the QR code. Generate again whenever you need a new identity.",
            ],
            "import_h": "How to import the generated config",
            "import": [
                "AmneziaWG and Amnezia VPN: import the .conf or scan the QR code, then connect.",
                "WireGuard and WireSock: import warp-wg.conf. Do not paste AmneziaWG junk-packet fields into a standard WireGuard client.",
                "Clash Verge or Mihomo: import warp-clash.yaml under Profiles and switch to Rule mode.",
                "Sing-box or NekoBox: import warp-singbox.json and allow the VPN / tun interface.",
                "After connecting, refresh the IP check on the generator page. WARP: on and a Cloudflare address mean the tunnel is up.",
            ],
            "issues_h": "Common problems and fixes",
            "issues": [
                ("The official WARP app will not connect", "Generate an AmneziaWG profile and import it into AmneziaWG. If the handshake still fails, change the endpoint port from 2408 to 1701 or 4500."),
                ("You downloaded a public warpv1 config", "Stop using it. Generate a personal file. Shared keys are slower and can be revoked without notice."),
                ("The tunnel is up but sites stall", "Keep MTU at 1280. If pages load only in part, try 1200 and generate or edit the profile again."),
                ("You need routing rules, not a system VPN", "Use the Clash or Sing-box format. Those files are built for rule-based clients, not for the WireGuard app."),
            ],
            "faq": [
                ("Is WarpGen an official Cloudflare WARP config generator?", "No. WarpGen is unofficial and is not affiliated with Cloudflare, Inc. It only creates WARP profiles that compatible clients can import."),
                ("Do I get my own keys?", "Yes. Each generation registers a new WARP device. WarpGen does not publish shared warpv1_xx.conf files."),
                ("Which format should I download first?", "If your provider blocks WireGuard, start with AmneziaWG. If you already live in Clash or Sing-box, download that client’s profile instead of converting a .conf by hand."),
                ("Does the generator keep my traffic or keys?", "No account is required. Profiles stay in the browser. After import, traffic goes from your device to Cloudflare, not through this website."),
                ("Where is the official WarpGen address?", "The generator lives at warpgenerator.vercel.app. The English tool is at /en and the Russian tool is on the homepage."),
            ],
            "cta": "Open the WARP config generator",
            "cta_note": "The tool itself stays on the main generator page. This page explains when to use it and which file to download.",
            "nav_guides": "Guides",
            "nav_tool": "Generator",
            "nav_home": "Home",
            "related_h": "Other WARP tool guides",
            "faq_h": "WARP config generator FAQ",
            "steps_label": "Step",
            "clients_label": "Supported clients",
            "disclaimer": "WarpGen is an unofficial tool. It is not affiliated with, endorsed or sponsored by Cloudflare, Inc. Cloudflare and Cloudflare WARP are trademarks of Cloudflare, Inc.",
        },
        "ru": {
            "title": "Генератор конфигов WARP — скачать конфиг Cloudflare WARP | WarpGen",
            "description": "Генератор конфигов WARP: личный профиль Cloudflare WARP для AmneziaWG, WireGuard, Clash и Sing-box. Уникальные ключи, без регистрации.",
            "keywords": "генератор конфигов warp, варп генератор, скачать конфиг варп, cloudflare warp конфиг, генератор варп конфигов",
            "h1": "Генератор конфигов WARP",
            "lead": "Соберите личный конфиг Cloudflare WARP без официального приложения. WarpGen регистрирует новое устройство и отдаёт готовый профиль для AmneziaWG, WireGuard, Clash или Sing-box.",
            "problem_h": "Какую задачу закрывает генератор конфигов WARP",
            "problem": [
                "Генератор конфигов WARP нужен, когда требуются ключи и адреса устройства Cloudflare WARP, но официальный клиент 1.1.1.1 ставить не хочется или он не подключается. Приложение прячет ключи, ходит на фиксированный домен и использует обычный WireGuard. В сетях с фильтрацией такая связка часто не работает. Генератор превращает тот же сервис WARP в файл, который можно импортировать в уже установленный клиент.",
                "Вторая типичная задача — получить свой файл, а не чужой. Подборки warpv1_18.conf — это чужое устройство. Общий ключ медленнее, его могут отключить, а трафик идёт через профиль, которым уже пользуются другие. Генератор каждый раз создаёт новую личность WARP, а не раздаёт публичный конфиг.",
            ],
            "why_h": "Зачем генерировать конфиг, если есть официальное приложение",
            "why": [
                "Официальный клиент подходит, если он у вас подключается и нужен только простой туннель WARP. Генератор нужен, когда клиент блокируют, когда требуются junk-пакеты AmneziaWG, или когда остальная схема уже собрана в Clash, Mihomo или Sing-box.",
                "WarpGen — неофициальный инструмент. Он не заменяет Cloudflare, не продаёт WARP+ и не пропускает ваш трафик через себя. После импорта файла устройство само соединяется с сетью Cloudflare. Сайт только создаёт ключи и записывает профиль.",
            ],
            "clients_h": "Какие клиенты поддерживает генератор конфигов WARP",
            "clients_intro": "Одна генерация выгружается в четырёх форматах. Выбирайте тот, который открывает ваше приложение.",
            "clients": [
                ("AmneziaWG / Amnezia VPN", "warp-amneziawg.conf или QR. Этот формат нужен, когда обычный WireGuard режут и требуются безопасные для WARP junk-пакеты."),
                ("WireGuard / WireSock", "warp-wg.conf. Стандартный WireGuard для официальных приложений WireGuard и WireSock на Windows."),
                ("Clash Verge / Mihomo", "warp-clash.yaml. Полный профиль с proxies, группой PROXY и rules, а не голый .conf."),
                ("Sing-box / NekoBox", "warp-singbox.json. Tun-вход и исходящий WireGuard с полем reserved."),
            ],
            "generate_h": "Как сгенерировать конфиг WARP",
            "generate": [
                "Откройте генератор WarpGen. Endpoint можно оставить по умолчанию, если вы ещё не знаете рабочий порт.",
                "Выберите формат под клиент: AmneziaWG, WireGuard, Clash / Mihomo или Sing-box.",
                "Нажмите «Сгенерировать конфиг». Сервер регистрирует новое устройство Cloudflare WARP и записывает свежие ключи, адреса и reserved.",
                "Скачайте файл, скопируйте текст или покажите QR-код. Если нужна новая личность, сгенерируйте конфиг ещё раз.",
            ],
            "import_h": "Как импортировать готовый конфиг",
            "import": [
                "AmneziaWG и Amnezia VPN: импортируйте .conf или отсканируйте QR-код и подключитесь.",
                "WireGuard и WireSock: импортируйте warp-wg.conf. Не вставляйте поля junk-пакетов AmneziaWG в обычный клиент WireGuard.",
                "Clash Verge или Mihomo: импортируйте warp-clash.yaml в «Профили» и включите режим Rule.",
                "Sing-box или NekoBox: импортируйте warp-singbox.json и разрешите VPN / tun.",
                "После подключения обновите проверку IP на странице генератора. Статус WARP: вкл и адрес Cloudflare значат, что туннель поднялся.",
            ],
            "issues_h": "Частые проблемы и что делать",
            "issues": [
                ("Официальное приложение WARP не подключается", "Сгенерируйте профиль AmneziaWG и импортируйте его в AmneziaWG. Если рукопожатие не проходит, смените порт endpoint с 2408 на 1701 или 4500."),
                ("Скачали публичный конфиг warpv1", "Перестаньте им пользоваться. Сгенерируйте личный файл. Общие ключи медленнее и могут быть отозваны без предупреждения."),
                ("Туннель есть, но сайты открываются частично", "Оставьте MTU 1280. Если страницы грузятся кусками, попробуйте 1200."),
                ("Нужны правила маршрутизации, а не системный VPN", "Берите формат Clash или Sing-box. Эти файлы собраны для клиентов с правилами, а не для приложения WireGuard."),
            ],
            "faq": [
                ("WarpGen — официальный генератор конфигов Cloudflare WARP?", "Нет. WarpGen — неофициальный инструмент и не связан с Cloudflare, Inc. Он только создаёт профили WARP для совместимых клиентов."),
                ("Ключи будут моими?", "Да. Каждая генерация регистрирует новое устройство WARP. WarpGen не раздаёт общие файлы warpv1_xx.conf."),
                ("Какой формат скачать первым?", "Если провайдер режет WireGuard, начните с AmneziaWG. Если вы уже работаете в Clash или Sing-box, скачайте профиль этого клиента, а не конвертируйте .conf вручную."),
                ("Генератор хранит трафик или ключи?", "Аккаунт не нужен. Профили остаются в браузере. После импорта трафик идёт с вашего устройства в Cloudflare, а не через этот сайт."),
                ("Какой официальный адрес WarpGen?", "Генератор работает на warpgenerator.vercel.app. Русская версия — на главной, английская — на /en."),
            ],
            "cta": "Открыть генератор конфигов WARP",
            "cta_note": "Сам инструмент остаётся на главной странице генератора. Эта страница объясняет, когда он нужен и какой файл скачивать.",
            "nav_guides": "Инструкции",
            "nav_tool": "Генератор",
            "nav_home": "Главная",
            "related_h": "Другие инструкции по WARP",
            "faq_h": "Вопросы о генераторе конфигов WARP",
            "steps_label": "Шаг",
            "clients_label": "Поддерживаемые клиенты",
            "disclaimer": "WarpGen — неофициальный инструмент. Он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею. Cloudflare и Cloudflare WARP — товарные знаки Cloudflare, Inc.",
        },
    },
    {
        "slug": "amneziawg-config-generator",
        "format": "amneziawg",
        "en": {
            "title": "AmneziaWG Config Generator — WARP Config with DPI Obfuscation | WarpGen",
            "description": "AmneziaWG config generator for Cloudflare WARP. Download a WARP-safe .conf with Jc, Jmin and Jmax junk packets, S1/S2 = 0 and H1–H4 = 1–4.",
            "keywords": "amneziawg config generator, amneziawg warp, amneziawg config, amnezia vpn warp, warp amneziawg",
            "h1": "AmneziaWG Config Generator",
            "lead": "Generate a Cloudflare WARP profile that the AmneziaWG and Amnezia VPN clients can import, with junk packets that stay compatible with Cloudflare’s WireGuard servers.",
            "problem_h": "What problem an AmneziaWG config generator solves",
            "problem": [
                "AmneziaWG users usually already know that plain WireGuard is easy to fingerprint. The hard part is getting a WARP config that still completes the handshake with Cloudflare. A generic AmneziaWG server profile often sets S1, S2 and H1–H4 to non-standard values. Cloudflare WARP rejects that handshake, so the tunnel never comes up even though the same parameters would work against a private AmneziaWG server.",
                "An AmneziaWG config generator for WARP has a narrower job than a general WARP generator: it must register a real WARP device and then write only the obfuscation Cloudflare will accept. On WarpGen that means client-side junk packets (Jc, Jmin, Jmax) while S1 = S2 = 0 and H1–H4 stay 1, 2, 3, 4.",
            ],
            "why_h": "Why AmneziaWG needs different WARP settings than a private server",
            "why": [
                "AmneziaWG is a WireGuard fork. Cloudflare WARP still speaks standard WireGuard on the server side. Extra headers and rewritten handshake types change the packets Cloudflare expects, so they must stay at the WireGuard defaults. Disguise comes from junk packets sent before the handshake, not from rewriting S1/S2/H.",
                "This is also why a Clash or Sing-box WARP file is the wrong download for an AmneziaWG user. Those exports are plain WireGuard. If DPI is the problem, the AmneziaWG .conf is the file that belongs in the AmneziaWG or Amnezia VPN app.",
            ],
            "clients_h": "Clients that import an AmneziaWG WARP config",
            "clients_intro": "Use an AmneziaWG-capable app. A stock WireGuard client will not apply Jc, Jmin or Jmax.",
            "clients": [
                ("AmneziaWG", "Windows, macOS, Android and iOS. Import warp-amneziawg.conf or scan the QR code."),
                ("Amnezia VPN", "The Amnezia app that runs the AmneziaWG protocol. The same .conf and QR code import cleanly."),
                ("Not WireSock / official WireGuard", "Those clients need the plain WireGuard format. Junk-packet fields are ignored or rejected."),
                ("Not Clash / Sing-box YAML or JSON", "WarpGen’s Clash and Sing-box profiles do not carry AmneziaWG obfuscation. Use this .conf when you need junk packets."),
            ],
            "generate_h": "How to generate an AmneziaWG WARP config",
            "generate": [
                "Open the generator and select the AmneziaWG tab. This is the default format.",
                "Leave Advanced settings on the Balanced preset unless you have a reason to change junk packets. S1/S2 should stay 0 and H1–H4 should stay 1–4.",
                "Click Generate config. WarpGen registers a WARP device and writes Jc, Jmin, Jmax, MTU 1280 and the endpoint into warp-amneziawg.conf.",
                "If the first endpoint fails, pick another port such as 1701 or 4500 and generate again. Change junk packets only after the port change.",
            ],
            "import_h": "How to import the AmneziaWG config",
            "import": [
                "Install AmneziaWG or Amnezia VPN from the official app distribution for your platform.",
                "On a phone, tap + and import from file or QR code. On desktop, import warp-amneziawg.conf.",
                "Connect, then check that the exit IP moved to a Cloudflare range.",
                "If you use Amnezia VPN’s other protocols as well, keep this WARP profile as its own connection rather than mixing keys by hand.",
            ],
            "issues_h": "AmneziaWG WARP problems and fixes",
            "issues": [
                ("Handshake fails immediately", "Confirm S1 = S2 = 0 and H1–H4 = 1, 2, 3, 4. Non-standard values are the usual reason Cloudflare WARP drops the packet."),
                ("Works on Wi-Fi, fails on mobile data", "Keep MTU 1280 and try endpoint ports 1701, 4500 or 854. Mobile networks often block 2408 first."),
                ("Connected, but the app shows no obfuscation", "You imported warp-wg.conf or a Clash/Sing-box file. Generate the AmneziaWG format instead."),
                ("Need stronger disguise", "Raise Jc within 3–8 or use the Strict DPI preset. Do not “fix” WARP by editing S1/S2."),
            ],
            "faq": [
                ("Can I use default AmneziaWG junk settings from a self-hosted server?", "Not blindly. Private AmneziaWG servers often use custom S1/S2/H values. Cloudflare WARP needs the WARP-safe defaults WarpGen writes."),
                ("Does Amnezia VPN accept this config?", "Yes. warp-amneziawg.conf and the QR code import into AmneziaWG and Amnezia VPN."),
                ("What do Jc, Jmin and Jmax change?", "They add junk packets before the handshake. More packets can hide the start of the session better and can also add latency."),
                ("Should I raise S1 to look less like WireGuard?", "No. For Cloudflare WARP, S1 and S2 must stay 0. The server replies as plain WireGuard."),
                ("Is AmneziaWG required if WireGuard already connects?", "No. If plain WireGuard works on your network, the WireGuard, Clash or Sing-box formats are enough."),
            ],
            "cta": "Generate an AmneziaWG WARP config",
            "cta_note": "The button opens the generator with the AmneziaWG format already selected.",
            "nav_guides": "Guides",
            "nav_tool": "Generator",
            "nav_home": "Home",
            "related_h": "Other WARP tool guides",
            "faq_h": "AmneziaWG config generator FAQ",
            "steps_label": "Step",
            "clients_label": "Supported clients",
            "disclaimer": "WarpGen is an unofficial tool. It is not affiliated with, endorsed or sponsored by Cloudflare, Inc. Cloudflare and Cloudflare WARP are trademarks of Cloudflare, Inc.",
        },
        "ru": {
            "title": "Генератор конфигов AmneziaWG — WARP с обфускацией DPI | WarpGen",
            "description": "Генератор конфигов AmneziaWG для Cloudflare WARP: безопасный .conf с junk-пакетами Jc, Jmin, Jmax, S1/S2 = 0 и H1–H4 = 1–4.",
            "keywords": "генератор amneziawg, конфиг amneziawg, amneziawg warp, amnezia vpn warp, скачать конфиг amneziawg",
            "h1": "Генератор конфигов AmneziaWG",
            "lead": "Соберите профиль Cloudflare WARP, который импортируют клиенты AmneziaWG и Amnezia VPN, с junk-пакетами, совместимыми с серверами WireGuard Cloudflare.",
            "problem_h": "Какую задачу закрывает генератор конфигов AmneziaWG",
            "problem": [
                "Пользователи AmneziaWG обычно уже знают, что обычный WireGuard легко узнать по отпечатку. Сложность в другом: конфиг WARP должен пройти рукопожатие с Cloudflare. Профиль от частного сервера AmneziaWG часто ставит нестандартные S1, S2 и H1–H4. Cloudflare WARP такое рукопожатие отвергает, и туннель не поднимается, хотя те же параметры работали бы с вашим сервером AmneziaWG.",
                "Генератор конфигов AmneziaWG для WARP делает более узкую работу, чем общий варп-генератор: регистрирует настоящее устройство WARP и записывает только ту обфускацию, которую Cloudflare примет. В WarpGen это клиентские junk-пакеты (Jc, Jmin, Jmax), при этом S1 = S2 = 0, а H1–H4 остаются 1, 2, 3, 4.",
            ],
            "why_h": "Почему для WARP у AmneziaWG другие настройки, чем у своего сервера",
            "why": [
                "AmneziaWG — форк WireGuard. Сервер Cloudflare WARP по-прежнему говорит на стандартном WireGuard. Лишние заголовки и подмена типов рукопожатия меняют пакеты, которые ждёт Cloudflare, поэтому их оставляют как в обычном WireGuard. Маскировку дают junk-пакеты перед рукопожатием, а не правка S1/S2/H.",
                "Поэтому же пользователю AmneziaWG не подходит YAML Clash или JSON Sing-box. Эти выгрузки — обычный WireGuard. Если проблема в DPI, в приложение AmneziaWG или Amnezia VPN нужен именно .conf формата AmneziaWG.",
            ],
            "clients_h": "Какие клиенты импортируют конфиг AmneziaWG для WARP",
            "clients_intro": "Нужно приложение с поддержкой AmneziaWG. Обычный клиент WireGuard не применит Jc, Jmin и Jmax.",
            "clients": [
                ("AmneziaWG", "Windows, macOS, Android и iOS. Импорт warp-amneziawg.conf или QR-кода."),
                ("Amnezia VPN", "Приложение Amnezia, внутри которого работает протокол AmneziaWG. Тот же .conf и QR-код импортируются без правок."),
                ("Не WireSock и не обычный WireGuard", "Этим клиентам нужен формат WireGuard. Поля junk-пакетов они игнорируют или отвергают."),
                ("Не YAML Clash и не JSON Sing-box", "Профили Clash и Sing-box в WarpGen не несут обфускацию AmneziaWG. Если нужны junk-пакеты, скачивайте этот .conf."),
            ],
            "generate_h": "Как сгенерировать конфиг AmneziaWG для WARP",
            "generate": [
                "Откройте генератор и выберите вкладку AmneziaWG. Это формат по умолчанию.",
                "В расширенных настройках оставьте пресет «Сбалансированный», если нет причины менять junk-пакеты. S1/S2 должны остаться 0, H1–H4 — 1–4.",
                "Нажмите «Сгенерировать конфиг». WarpGen регистрирует устройство WARP и записывает Jc, Jmin, Jmax, MTU 1280 и endpoint в warp-amneziawg.conf.",
                "Если первый endpoint не отвечает, выберите порт 1701 или 4500 и сгенерируйте снова. Junk-пакеты меняйте уже после смены порта.",
            ],
            "import_h": "Как импортировать конфиг AmneziaWG",
            "import": [
                "Установите AmneziaWG или Amnezia VPN из официальной раздачи приложения для вашей системы.",
                "На телефоне нажмите «+» и импортируйте файл или QR-код. На компьютере импортируйте warp-amneziawg.conf.",
                "Подключитесь и проверьте, что выходной IP сменился на диапазон Cloudflare.",
                "Если в Amnezia VPN есть и другие протоколы, держите этот профиль WARP отдельным подключением и не смешивайте ключи вручную.",
            ],
            "issues_h": "Проблемы AmneziaWG с WARP и что делать",
            "issues": [
                ("Рукопожатие сразу обрывается", "Проверьте, что S1 = S2 = 0 и H1–H4 = 1, 2, 3, 4. Нестандартные значения — обычная причина, по которой Cloudflare WARP отбрасывает пакет."),
                ("На Wi-Fi работает, на мобильной сети нет", "Оставьте MTU 1280 и попробуйте порты 1701, 4500 или 854. Мобильные сети часто сначала режут 2408."),
                ("Подключение есть, но обфускации нет", "Импортирован warp-wg.conf или файл Clash/Sing-box. Сгенерируйте формат AmneziaWG."),
                ("Нужна более сильная маскировка", "Поднимите Jc в пределах 3–8 или возьмите пресет «Строгий DPI». Не пытайтесь «починить» WARP правкой S1/S2."),
            ],
            "faq": [
                ("Можно ли взять стандартные junk-настройки своего сервера AmneziaWG?", "Не вслепую. Частные серверы AmneziaWG часто используют свои S1/S2/H. Для Cloudflare WARP нужны безопасные значения, которые пишет WarpGen."),
                ("Примет ли этот конфиг Amnezia VPN?", "Да. warp-amneziawg.conf и QR-код импортируются в AmneziaWG и в Amnezia VPN."),
                ("Что меняют Jc, Jmin и Jmax?", "Они добавляют junk-пакеты перед рукопожатием. Больше пакетов может лучше скрыть начало сессии и добавить задержку."),
                ("Стоит ли поднять S1, чтобы меньше походить на WireGuard?", "Нет. Для Cloudflare WARP S1 и S2 должны остаться 0. Сервер отвечает обычным WireGuard."),
                ("Нужен ли AmneziaWG, если обычный WireGuard уже подключается?", "Нет. Если WireGuard в вашей сети работает, достаточно форматов WireGuard, Clash или Sing-box."),
            ],
            "cta": "Сгенерировать конфиг AmneziaWG для WARP",
            "cta_note": "Кнопка открывает генератор с уже выбранным форматом AmneziaWG.",
            "nav_guides": "Инструкции",
            "nav_tool": "Генератор",
            "nav_home": "Главная",
            "related_h": "Другие инструкции по WARP",
            "faq_h": "Вопросы о генераторе AmneziaWG",
            "steps_label": "Шаг",
            "clients_label": "Поддерживаемые клиенты",
            "disclaimer": "WarpGen — неофициальный инструмент. Он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею. Cloudflare и Cloudflare WARP — товарные знаки Cloudflare, Inc.",
        },
    },
    {
        "slug": "wireguard-warp-generator",
        "format": "wireguard",
        "en": {
            "title": "Cloudflare WARP WireGuard Config Generator | WarpGen",
            "description": "Generate a Cloudflare WARP WireGuard config: a standard warp-wg.conf for WireGuard apps and WireSock, with WARP keys, reserved values and MTU 1280.",
            "keywords": "cloudflare warp wireguard config, wireguard warp generator, warp wireguard config, wiresock warp, warp-wg.conf",
            "h1": "Cloudflare WARP WireGuard Config Generator",
            "lead": "Download a standard WireGuard .conf that connects to Cloudflare WARP. This format is for the official WireGuard apps and WireSock, not for AmneziaWG obfuscation.",
            "problem_h": "What problem a WARP WireGuard config generator solves",
            "problem": [
                "The WireGuard apps expect a plain [Interface] / [Peer] file. They do not register a Cloudflare WARP device for you, and they do not know WARP’s reserved client id. People who already trust the WireGuard client, or who use WireSock on Windows, need those WARP keys written into an ordinary warp-wg.conf — without AmneziaWG junk-packet fields the app may reject.",
                "A WARP WireGuard generator is also the right tool when you want to inspect or reuse the profile with wg-quick, a router, or another standard WireGuard stack. The file stays a normal WireGuard config. Cloudflare-specific values such as the assigned address and reserved bytes are already filled in.",
            ],
            "why_h": "Why download WireGuard format instead of AmneziaWG",
            "why": [
                "Use this format when plain WireGuard already works on your network, when the device only has a standard WireGuard client, or when you are on Windows with WireSock. The official WireGuard apps speak the protocol Cloudflare WARP uses on the server, so a correct .conf is enough.",
                "Do not choose WireGuard format if your provider blocks WireGuard fingerprints. In that case the AmneziaWG generator is the better page: same WARP service, but with junk packets a standard WireGuard client cannot send.",
            ],
            "clients_h": "Clients that accept a WARP WireGuard config",
            "clients_intro": "Any client that imports a standard WireGuard .conf can use warp-wg.conf, as long as it can reach the WARP endpoint.",
            "clients": [
                ("Official WireGuard apps", "Windows, macOS, Linux, Android and iOS. Import the file or scan the QR code."),
                ("WireSock on Windows", "WireSock uses standard WireGuard. Import warp-wg.conf; a QR code is optional."),
                ("wg-quick and similar tools", "The same file works anywhere a normal WireGuard config is accepted, including many routers."),
                ("Not AmneziaWG obfuscation", "If you need Jc/Jmin/Jmax, download the AmneziaWG format. Those fields are not part of warp-wg.conf."),
            ],
            "generate_h": "How to generate a Cloudflare WARP WireGuard config",
            "generate": [
                "Open the generator and select the WireGuard tab.",
                "Keep DNS at 1.1.1.1 / 1.0.0.1 and MTU at 1280 unless you have a measured reason to change them.",
                "Click Generate config. WarpGen registers a WARP device and writes the private key, addresses, reserved values, peer public key and endpoint into warp-wg.conf.",
                "Download the file. If the tunnel fails, change the endpoint port and generate again rather than rewriting keys by hand.",
            ],
            "import_h": "How to import the WireGuard WARP config",
            "import": [
                "WireGuard desktop: Import tunnel(s) from file and select warp-wg.conf, then Activate.",
                "WireGuard mobile: add a tunnel from file or QR code.",
                "WireSock: open profile import, choose the .conf, then turn the tunnel on.",
                "Confirm the result with the IP check on the generator. A Cloudflare address and WARP: on mean the handshake succeeded.",
            ],
            "issues_h": "WireGuard WARP problems and fixes",
            "issues": [
                ("The WireGuard app rejects the file", "You may have downloaded warp-amneziawg.conf. Standard clients want warp-wg.conf without Jc or H fields."),
                ("Tunnel activates, no internet", "Try another endpoint port. 2408 is common; 1701, 4500 and 854 are the usual fallbacks."),
                ("Need DPI obfuscation", "Stop troubleshooting WireGuard parameters. Switch to AmneziaWG and an AmneziaWG client."),
                ("WireSock connects, but you expected junk packets", "WireSock does not apply AmneziaWG obfuscation. That is expected for this format."),
            ],
            "faq": [
                ("Is a Cloudflare WARP WireGuard config the same as a normal WireGuard VPN config?", "It is a normal WireGuard file, but the peer is Cloudflare WARP, not a VPS you rented. The keys come from WARP device registration."),
                ("Does warp-wg.conf include AmneziaWG parameters?", "No. It is plain WireGuard. Use the AmneziaWG generator when you need junk packets."),
                ("Can I use this file with WireSock?", "Yes. Select the WireGuard format, download warp-wg.conf and import it into WireSock."),
                ("Why does the config contain reserved values?", "Cloudflare WARP clients send a reserved field derived from the device registration. WarpGen writes those values into the profile."),
                ("Will this hide WireGuard from DPI?", "No. This format is standard WireGuard. Use AmneziaWG if your network blocks that fingerprint."),
            ],
            "cta": "Generate a WARP WireGuard config",
            "cta_note": "The button opens the generator with the WireGuard format already selected.",
            "nav_guides": "Guides",
            "nav_tool": "Generator",
            "nav_home": "Home",
            "related_h": "Other WARP tool guides",
            "faq_h": "WARP WireGuard config FAQ",
            "steps_label": "Step",
            "clients_label": "Supported clients",
            "disclaimer": "WarpGen is an unofficial tool. It is not affiliated with, endorsed or sponsored by Cloudflare, Inc. Cloudflare and Cloudflare WARP are trademarks of Cloudflare, Inc.",
        },
        "ru": {
            "title": "Генератор WireGuard-конфига Cloudflare WARP | WarpGen",
            "description": "Сгенерируйте WireGuard-конфиг Cloudflare WARP: обычный warp-wg.conf для приложений WireGuard и WireSock, с ключами WARP, reserved и MTU 1280.",
            "keywords": "wireguard warp конфиг, cloudflare warp wireguard, генератор wireguard warp, wiresock warp, warp-wg.conf",
            "h1": "Генератор WireGuard-конфига Cloudflare WARP",
            "lead": "Скачайте стандартный WireGuard .conf для подключения к Cloudflare WARP. Этот формат — для официальных приложений WireGuard и WireSock, без обфускации AmneziaWG.",
            "problem_h": "Какую задачу закрывает генератор WireGuard-конфига WARP",
            "problem": [
                "Приложения WireGuard ждут обычный файл с блоками [Interface] и [Peer]. Они сами не регистрируют устройство Cloudflare WARP и не знают reserved-идентификатор клиента WARP. Тем, кто уже пользуется клиентом WireGuard или WireSock на Windows, нужны ключи WARP в обычном warp-wg.conf — без полей junk-пакетов AmneziaWG, которые приложение может отвергнуть.",
                "Генератор WireGuard для WARP нужен и тогда, когда профиль будут смотреть или поднимать через wg-quick, роутер или другой стандартный стек WireGuard. Файл остаётся обычным конфигом WireGuard. Значения Cloudflare — выданный адрес и reserved — уже заполнены.",
            ],
            "why_h": "Зачем скачивать формат WireGuard, а не AmneziaWG",
            "why": [
                "Этот формат подходит, если обычный WireGuard в вашей сети уже работает, если на устройстве есть только стандартный клиент WireGuard, или если вы на Windows с WireSock. Официальные приложения WireGuard говорят на том же протоколе, что и сервер Cloudflare WARP, поэтому корректного .conf достаточно.",
                "Не выбирайте WireGuard, если провайдер режет отпечаток WireGuard. Тогда лучше страница генератора AmneziaWG: тот же сервис WARP, но с junk-пакетами, которые стандартный клиент WireGuard отправить не умеет.",
            ],
            "clients_h": "Какие клиенты принимают WireGuard-конфиг WARP",
            "clients_intro": "Любой клиент, который импортирует стандартный WireGuard .conf, может использовать warp-wg.conf, если endpoint WARP ему доступен.",
            "clients": [
                ("Официальные приложения WireGuard", "Windows, macOS, Linux, Android и iOS. Импорт файла или QR-кода."),
                ("WireSock на Windows", "WireSock работает со стандартным WireGuard. Импортируйте warp-wg.conf; QR-код не обязателен."),
                ("wg-quick и похожие утилиты", "Тот же файл подходит везде, где принимают обычный конфиг WireGuard, включая многие роутеры."),
                ("Не обфускация AmneziaWG", "Если нужны Jc/Jmin/Jmax, скачайте формат AmneziaWG. Этих полей нет в warp-wg.conf."),
            ],
            "generate_h": "Как сгенерировать WireGuard-конфиг Cloudflare WARP",
            "generate": [
                "Откройте генератор и выберите вкладку WireGuard.",
                "DNS оставьте 1.1.1.1 / 1.0.0.1, MTU — 1280, если нет измеренной причины менять эти поля.",
                "Нажмите «Сгенерировать конфиг». WarpGen регистрирует устройство WARP и записывает закрытый ключ, адреса, reserved, публичный ключ пира и endpoint в warp-wg.conf.",
                "Скачайте файл. Если туннель не поднимается, смените порт endpoint и сгенерируйте снова, а не правьте ключи вручную.",
            ],
            "import_h": "Как импортировать WireGuard-конфиг WARP",
            "import": [
                "WireGuard на компьютере: «Импорт туннелей из файла», выберите warp-wg.conf и включите туннель.",
                "WireGuard на телефоне: добавьте туннель из файла или QR-кода.",
                "WireSock: откройте импорт профиля, укажите .conf и включите туннель.",
                "Проверьте результат через проверку IP на генераторе. Адрес Cloudflare и статус WARP: вкл значат, что рукопожатие прошло.",
            ],
            "issues_h": "Проблемы WireGuard с WARP и что делать",
            "issues": [
                ("Приложение WireGuard не принимает файл", "Возможно, скачан warp-amneziawg.conf. Стандартным клиентам нужен warp-wg.conf без полей Jc и H."),
                ("Туннель включён, интернета нет", "Попробуйте другой порт endpoint. Часто работает 2408; запасные варианты — 1701, 4500 и 854."),
                ("Нужен обход DPI", "Не тратьте время на параметры обычного WireGuard. Перейдите на AmneziaWG и клиент AmneziaWG."),
                ("WireSock подключился, но junk-пакетов нет", "WireSock не применяет обфускацию AmneziaWG. Для этого формата так и должно быть."),
            ],
            "faq": [
                ("WireGuard-конфиг Cloudflare WARP — это обычный VPN-конфиг WireGuard?", "Файл обычный, но пир — Cloudflare WARP, а не арендованный VPS. Ключи появляются после регистрации устройства WARP."),
                ("Есть ли в warp-wg.conf параметры AmneziaWG?", "Нет. Это обычный WireGuard. Если нужны junk-пакеты, используйте генератор AmneziaWG."),
                ("Подойдёт ли этот файл для WireSock?", "Да. Выберите формат WireGuard, скачайте warp-wg.conf и импортируйте его в WireSock."),
                ("Зачем в конфиге значения reserved?", "Клиенты Cloudflare WARP передают поле reserved, полученное при регистрации устройства. WarpGen записывает эти значения в профиль."),
                ("Скроет ли этот формат WireGuard от DPI?", "Нет. Это стандартный WireGuard. Если сеть режет такой отпечаток, используйте AmneziaWG."),
            ],
            "cta": "Сгенерировать WireGuard-конфиг WARP",
            "cta_note": "Кнопка открывает генератор с уже выбранным форматом WireGuard.",
            "nav_guides": "Инструкции",
            "nav_tool": "Генератор",
            "nav_home": "Главная",
            "related_h": "Другие инструкции по WARP",
            "faq_h": "Вопросы о WireGuard-конфиге WARP",
            "steps_label": "Шаг",
            "clients_label": "Поддерживаемые клиенты",
            "disclaimer": "WarpGen — неофициальный инструмент. Он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею. Cloudflare и Cloudflare WARP — товарные знаки Cloudflare, Inc.",
        },
    },
    {
        "slug": "clash-warp-config",
        "format": "clash",
        "en": {
            "title": "Clash WARP Config — YAML for Clash Verge and Mihomo | WarpGen",
            "description": "Generate a Clash WARP config: warp-clash.yaml with a WireGuard proxy, PROXY group, rules and DNS for Clash Verge and Mihomo.",
            "keywords": "clash warp config, clash verge warp, mihomo warp yaml, clash warp generator, warp-clash.yaml",
            "h1": "Clash WARP Config",
            "lead": "Download a ready Clash / Mihomo YAML that sends traffic through Cloudflare WARP. The file already contains proxies, a PROXY group, rules and DNS, so you do not have to convert a WireGuard .conf by hand.",
            "problem_h": "What problem a Clash WARP config solves",
            "problem": [
                "Clash users do not import WireGuard .conf files the way the WireGuard app does. They need a YAML profile: a proxy entry, a group to switch PROXY and DIRECT, and rules that decide what goes through WARP. Copying keys out of warp-wg.conf into Clash by hand is where reserved values and DNS settings usually get lost.",
                "A Clash WARP config is also a routing tool, not only a tunnel. People use it when some traffic should stay direct and the rest should exit through Cloudflare, or when WARP is one hop in a longer chain. The generator writes that profile as warp-clash.yaml instead of leaving you with a bare peer file.",
            ],
            "why_h": "Why Clash needs YAML rather than a WARP .conf",
            "why": [
                "Clash Verge and Mihomo load profiles. A complete YAML can be imported, activated and switched to Rule mode without editing. That is the job of this page: produce the Clash-shaped WARP config, not another AmneziaWG tutorial.",
                "Know the limitation before you download. WarpGen’s Clash export is plain WireGuard with a reserved field. It does not embed AmneziaWG junk packets. If your provider blocks WireGuard, generate the AmneziaWG .conf for an AmneziaWG client, or keep Clash for networks where WireGuard still connects.",
            ],
            "clients_h": "Clients that import a Clash WARP config",
            "clients_intro": "Use a current Mihomo-based client. Older Clash cores often fail on WireGuard or reserved.",
            "clients": [
                ("Clash Verge", "Import warp-clash.yaml under Profiles, activate it, then use Rule mode."),
                ("Mihomo / Clash Meta", "The same YAML works with Mihomo cores that support type: wireguard and reserved."),
                ("Clash for Windows", "Older builds may reject reserved. Prefer Mihomo or Clash Verge if the profile will not load."),
                ("Not a substitute for AmneziaWG", "If you need DPI obfuscation, this YAML is the wrong file. Download warp-amneziawg.conf instead."),
            ],
            "generate_h": "How to generate a Clash WARP config",
            "generate": [
                "Open the generator and select the Clash / Mihomo tab.",
                "Click Generate config. WarpGen registers a WARP device and builds YAML with the WireGuard proxy, PROXY group, MATCH rule and Cloudflare DNS.",
                "Download warp-clash.yaml. Do not rename it to .conf — Clash expects YAML.",
                "If the core fails to start, confirm the client is Mihomo-based and that WireGuard proxies are supported.",
            ],
            "import_h": "How to import the Clash WARP profile",
            "import": [
                "Open Clash Verge or another Mihomo client and go to Profiles.",
                "Import warp-clash.yaml as a local profile and activate it.",
                "Switch the outbound mode to Rule so the MATCH rule can send traffic through WARP.",
                "Check the IP widget on the generator. If the address did not move to Cloudflare, the profile is not actually selected or the WireGuard handshake failed.",
            ],
            "issues_h": "Clash WARP problems and fixes",
            "issues": [
                ("YAML imports, but traffic stays direct", "The client is still in Direct or Global with the wrong group. Activate the profile and use Rule mode with the PROXY group."),
                ("Core error about reserved or wireguard", "Update to Clash Verge or Mihomo. Old Clash for Windows builds often lack reserved support."),
                ("Need obfuscation against DPI", "This YAML cannot add Jc/Jmin/Jmax. Use the AmneziaWG config in an AmneziaWG app."),
                ("Want WARP as one hop in a chain", "Import the YAML, then extend proxy-groups yourself. The generated file is a complete starting profile, not a locked subscription."),
            ],
            "faq": [
                ("Can I paste a WireGuard WARP .conf into Clash?", "Some cores can parse a WireGuard file, but reserved and DNS are easy to miss. warp-clash.yaml already includes the proxy, group, rules and DNS."),
                ("Does the Clash WARP config use AmneziaWG?", "No. It exposes WARP as type: wireguard with reserved. AmneziaWG parameters are not written into the YAML."),
                ("Which Clash client should I use?", "Clash Verge or another current Mihomo client. Older Clash for Windows builds may reject the reserved field."),
                ("What is inside warp-clash.yaml?", "A WireGuard proxy for WARP, PROXY / DIRECT groups, a default MATCH rule, and Cloudflare DNS with leak protection."),
                ("Can Clash Verge use WARP and my own VPS together?", "Yes. After import you can add the WARP proxy to a larger profile and split traffic with rules."),
            ],
            "cta": "Generate a Clash WARP config",
            "cta_note": "The button opens the generator with the Clash / Mihomo format already selected.",
            "nav_guides": "Guides",
            "nav_tool": "Generator",
            "nav_home": "Home",
            "related_h": "Other WARP tool guides",
            "faq_h": "Clash WARP config FAQ",
            "steps_label": "Step",
            "clients_label": "Supported clients",
            "disclaimer": "WarpGen is an unofficial tool. It is not affiliated with, endorsed or sponsored by Cloudflare, Inc. Cloudflare and Cloudflare WARP are trademarks of Cloudflare, Inc.",
        },
        "ru": {
            "title": "Конфиг Clash WARP — YAML для Clash Verge и Mihomo | WarpGen",
            "description": "Сгенерируйте конфиг Clash WARP: warp-clash.yaml с WireGuard-прокси, группой PROXY, rules и DNS для Clash Verge и Mihomo.",
            "keywords": "clash warp конфиг, clash verge warp, mihomo warp yaml, генератор clash warp, warp-clash.yaml",
            "h1": "Конфиг Clash WARP",
            "lead": "Скачайте готовый YAML Clash / Mihomo, который пускает трафик через Cloudflare WARP. В файле уже есть proxies, группа PROXY, rules и DNS — не нужно вручную переносить WireGuard .conf.",
            "problem_h": "Какую задачу закрывает конфиг Clash WARP",
            "problem": [
                "Пользователи Clash не импортируют WireGuard .conf так, как приложение WireGuard. Им нужен YAML-профиль: запись прокси, группа для переключения PROXY и DIRECT и правила, которые решают, что идёт через WARP. Когда ключи вручную копируют из warp-wg.conf в Clash, чаще всего теряются reserved и DNS.",
                "Конфиг Clash WARP — ещё и инструмент маршрутизации, а не только туннель. Его берут, когда часть трафика должна остаться прямой, а остальное выходить через Cloudflare, или когда WARP — одно звено более длинной цепочки. Генератор записывает такой профиль как warp-clash.yaml, а не отдаёт голый файл пира.",
            ],
            "why_h": "Почему Clash нужен YAML, а не .conf от WARP",
            "why": [
                "Clash Verge и Mihomo загружают профили. Полный YAML можно импортировать, активировать и переключить в режим Rule без правок. Задача этой страницы — выдать конфиг WARP в форме Clash, а не повторить инструкцию AmneziaWG.",
                "Ограничение лучше знать до скачивания. Выгрузка Clash в WarpGen — обычный WireGuard с полем reserved. Junk-пакеты AmneziaWG в неё не входят. Если провайдер режет WireGuard, генерируйте .conf AmneziaWG для клиента AmneziaWG или оставляйте Clash для сетей, где WireGuard ещё проходит.",
            ],
            "clients_h": "Какие клиенты импортируют конфиг Clash WARP",
            "clients_intro": "Нужен актуальный клиент на ядре Mihomo. Старые ядра Clash часто падают на WireGuard или reserved.",
            "clients": [
                ("Clash Verge", "Импортируйте warp-clash.yaml в «Профили», активируйте и включите режим Rule."),
                ("Mihomo / Clash Meta", "Тот же YAML подходит ядрам Mihomo с поддержкой type: wireguard и reserved."),
                ("Clash for Windows", "Старые сборки могут отвергнуть reserved. Если профиль не грузится, лучше Mihomo или Clash Verge."),
                ("Не замена AmneziaWG", "Если нужен обход DPI, этот YAML — не тот файл. Скачайте warp-amneziawg.conf."),
            ],
            "generate_h": "Как сгенерировать конфиг Clash WARP",
            "generate": [
                "Откройте генератор и выберите вкладку Clash / Mihomo.",
                "Нажмите «Сгенерировать конфиг». WarpGen регистрирует устройство WARP и собирает YAML с WireGuard-прокси, группой PROXY, правилом MATCH и DNS Cloudflare.",
                "Скачайте warp-clash.yaml. Не переименовывайте его в .conf — Clash ждёт YAML.",
                "Если ядро не стартует, проверьте, что клиент на Mihomo и что WireGuard-прокси поддерживаются.",
            ],
            "import_h": "Как импортировать профиль Clash WARP",
            "import": [
                "Откройте Clash Verge или другой клиент Mihomo и перейдите в «Профили».",
                "Импортируйте warp-clash.yaml как локальный профиль и активируйте его.",
                "Переключите режим исходящих на Rule, чтобы правило MATCH могло пустить трафик через WARP.",
                "Проверьте виджет IP на генераторе. Если адрес не сменился на Cloudflare, профиль не выбран или рукопожатие WireGuard не прошло.",
            ],
            "issues_h": "Проблемы Clash с WARP и что делать",
            "issues": [
                ("YAML импортирован, но трафик идёт напрямую", "Клиент всё ещё в Direct или Global с другой группой. Активируйте профиль и включите Rule с группой PROXY."),
                ("Ошибка ядра про reserved или wireguard", "Обновитесь до Clash Verge или Mihomo. Старые сборки Clash for Windows часто не поддерживают reserved."),
                ("Нужна обфускация против DPI", "Этот YAML не умеет добавлять Jc/Jmin/Jmax. Используйте конфиг AmneziaWG в приложении AmneziaWG."),
                ("WARP нужен как одно звено цепочки", "Импортируйте YAML и дальше расширьте proxy-groups сами. Сгенерированный файл — полный стартовый профиль, а не закрытая подписка."),
            ],
            "faq": [
                ("Можно ли вставить WireGuard .conf от WARP в Clash?", "Некоторые ядра умеют разобрать файл WireGuard, но reserved и DNS легко потерять. В warp-clash.yaml уже есть прокси, группа, rules и DNS."),
                ("Конфиг Clash WARP использует AmneziaWG?", "Нет. WARP отдаётся как type: wireguard с reserved. Параметры AmneziaWG в YAML не записываются."),
                ("Какой клиент Clash выбрать?", "Clash Verge или другой актуальный клиент Mihomo. Старые сборки Clash for Windows могут отвергнуть поле reserved."),
                ("Что внутри warp-clash.yaml?", "WireGuard-прокси WARP, группы PROXY / DIRECT, правило MATCH по умолчанию и DNS Cloudflare с защитой от утечек."),
                ("Можно ли в Clash Verge совместить WARP и свой VPS?", "Да. После импорта прокси WARP можно добавить в более крупный профиль и развести трафик правилами."),
            ],
            "cta": "Сгенерировать конфиг Clash WARP",
            "cta_note": "Кнопка открывает генератор с уже выбранным форматом Clash / Mihomo.",
            "nav_guides": "Инструкции",
            "nav_tool": "Генератор",
            "nav_home": "Главная",
            "related_h": "Другие инструкции по WARP",
            "faq_h": "Вопросы о конфиге Clash WARP",
            "steps_label": "Шаг",
            "clients_label": "Поддерживаемые клиенты",
            "disclaimer": "WarpGen — неофициальный инструмент. Он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею. Cloudflare и Cloudflare WARP — товарные знаки Cloudflare, Inc.",
        },
    },
    {
        "slug": "sing-box-warp-config",
        "format": "singbox",
        "en": {
            "title": "Sing-box WARP Config — JSON with Tun and WireGuard | WarpGen",
            "description": "Generate a Sing-box WARP config: warp-singbox.json with a tun inbound, WireGuard outbound, reserved field and Cloudflare DNS.",
            "keywords": "sing-box warp config, sing-box warp json, nekobox warp, sing-box wireguard warp, warp-singbox.json",
            "h1": "Sing-box WARP Config",
            "lead": "Download a complete Sing-box JSON profile that brings up a tun interface and sends traffic through Cloudflare WARP. The outbound is plain WireGuard with reserved, ready for sing-box and NekoBox.",
            "problem_h": "What problem a Sing-box WARP config solves",
            "problem": [
                "Sing-box does not load a WireGuard .conf as a full client profile. It needs JSON: inbounds, outbounds, DNS and route. Building that by hand from WARP keys means writing a tun inbound, a wireguard outbound, the reserved field and a default route without dropping a comma. A Sing-box WARP config generator exists to emit that JSON as one file.",
                "The second use is chaining. Many Sing-box setups already have a VLESS or other outbound. WARP can sit beside it as another outbound, with route rules deciding which traffic exits through Cloudflare. Starting from warp-singbox.json is faster than reconstructing the WireGuard outbound from a .conf every time.",
            ],
            "why_h": "Why Sing-box needs JSON rather than a WARP .conf",
            "why": [
                "The WireGuard app wants [Interface] and [Peer]. Sing-box wants a document with inbounds: tun and type: wireguard. Those are different jobs. This page is for people who already run sing-box, NekoBox or a similar GUI and need a WARP profile the core will accept.",
                "Official sing-box accepts this outbound. You do not need an AmneziaWG fork such as sing-box-lx for the generated file, because the JSON is plain WireGuard. If you specifically need junk packets, use the AmneziaWG config and an AmneziaWG client instead of forcing those fields into Sing-box.",
            ],
            "clients_h": "Clients that import a Sing-box WARP config",
            "clients_intro": "Any GUI or core that runs official Sing-box JSON can use this profile after you allow the tun interface.",
            "clients": [
                ("sing-box", "Run or import warp-singbox.json. The profile includes tun, DNS and a default route through WARP."),
                ("NekoBox and similar GUIs", "Import the JSON, grant VPN permission, and connect."),
                ("Existing Sing-box chains", "Reuse the WireGuard outbound in a larger config if WARP is only one exit among several."),
                ("Not an AmneziaWG profile", "jc, jmin, jmax, s1, s2 and h1 are not written into the JSON. Use AmneziaWG when obfuscation is required."),
            ],
            "generate_h": "How to generate a Sing-box WARP config",
            "generate": [
                "Open the generator and select the Sing-box tab.",
                "Click Generate config. WarpGen registers a WARP device and writes JSON with tun, a WireGuard outbound, reserved values and DNS over https://1.1.1.1/dns-query.",
                "Download warp-singbox.json.",
                "If you only need the outbound for a chain, generate the same file and copy the WireGuard outbound into your existing config.",
            ],
            "import_h": "How to import the Sing-box WARP JSON",
            "import": [
                "In NekoBox or another GUI, import warp-singbox.json as a profile or local config.",
                "Allow the VPN / tun permission when the system asks.",
                "Start the profile and confirm traffic leaves through Cloudflare.",
                "On desktop sing-box, point the core at the JSON file and run it with permission to create the tun interface.",
            ],
            "issues_h": "Sing-box WARP problems and fixes",
            "issues": [
                ("Core starts, but there is no tunnel", "The tun inbound needs OS permission. Grant VPN access and start the profile again."),
                ("JSON rejected", "Confirm you imported warp-singbox.json, not a Clash YAML or a WireGuard .conf. Sing-box expects JSON."),
                ("Need junk packets", "Official Sing-box WARP JSON from WarpGen is plain WireGuard. Switch to AmneziaWG for obfuscation."),
                ("Handshake fails", "Change the WARP endpoint port and generate again. The same 2408 / 1701 / 4500 advice applies as for other formats."),
            ],
            "faq": [
                ("Does the Sing-box WARP config include a tun inbound?", "Yes. warp-singbox.json is a full profile with tun, a WireGuard outbound, DNS and a default route through WARP."),
                ("Do I need sing-box-lx or another AmneziaWG fork?", "Not for this file. Official sing-box accepts the plain WireGuard outbound WarpGen writes."),
                ("Can NekoBox import this JSON?", "Yes. Import warp-singbox.json, allow the VPN, and connect."),
                ("Is reserved included?", "Yes. The WireGuard outbound carries the reserved values from WARP device registration."),
                ("Can I use WARP as a second Sing-box outbound?", "Yes. Generate the JSON, then place the WireGuard outbound into your existing config and split traffic with route rules."),
            ],
            "cta": "Generate a Sing-box WARP config",
            "cta_note": "The button opens the generator with the Sing-box format already selected.",
            "nav_guides": "Guides",
            "nav_tool": "Generator",
            "nav_home": "Home",
            "related_h": "Other WARP tool guides",
            "faq_h": "Sing-box WARP config FAQ",
            "steps_label": "Step",
            "clients_label": "Supported clients",
            "disclaimer": "WarpGen is an unofficial tool. It is not affiliated with, endorsed or sponsored by Cloudflare, Inc. Cloudflare and Cloudflare WARP are trademarks of Cloudflare, Inc.",
        },
        "ru": {
            "title": "Конфиг Sing-box WARP — JSON с tun и WireGuard | WarpGen",
            "description": "Сгенерируйте конфиг Sing-box WARP: warp-singbox.json с tun-входом, исходящим WireGuard, полем reserved и DNS Cloudflare.",
            "keywords": "sing-box warp конфиг, sing-box warp json, nekobox warp, sing-box wireguard warp, warp-singbox.json",
            "h1": "Конфиг Sing-box WARP",
            "lead": "Скачайте полный JSON-профиль Sing-box, который поднимает tun и пускает трафик через Cloudflare WARP. Исходящий канал — обычный WireGuard с reserved, готовый для sing-box и NekoBox.",
            "problem_h": "Какую задачу закрывает конфиг Sing-box WARP",
            "problem": [
                "Sing-box не загружает WireGuard .conf как полный клиентский профиль. Ему нужен JSON: inbounds, outbounds, DNS и route. Если собирать это вручную из ключей WARP, придётся описать tun-вход, исходящий wireguard, поле reserved и маршрут по умолчанию и не потерять запятую. Генератор конфига Sing-box WARP как раз отдаёт такой JSON одним файлом.",
                "Вторая задача — цепочка. Во многих схемах Sing-box уже есть VLESS или другой исходящий канал. WARP можно поставить рядом как ещё один outbound, а правилами route решить, какой трафик выходит через Cloudflare. Стартовать с warp-singbox.json быстрее, чем каждый раз собирать WireGuard outbound из .conf.",
            ],
            "why_h": "Почему Sing-box нужен JSON, а не .conf от WARP",
            "why": [
                "Приложению WireGuard нужны блоки [Interface] и [Peer]. Sing-box нужен документ с inbounds: tun и type: wireguard. Это разные задачи. Страница для тех, кто уже использует sing-box, NekoBox или похожий GUI и хочет профиль WARP, который ядро примет.",
                "Официальное ядро sing-box принимает такой outbound. Для этого файла не нужна ветка с AmneziaWG вроде sing-box-lx, потому что JSON — обычный WireGuard. Если нужны именно junk-пакеты, берите конфиг AmneziaWG и клиент AmneziaWG, а не пытайтесь вписать эти поля в Sing-box.",
            ],
            "clients_h": "Какие клиенты импортируют конфиг Sing-box WARP",
            "clients_intro": "Любой GUI или ядро, которое запускает официальный JSON Sing-box, может использовать этот профиль после разрешения tun.",
            "clients": [
                ("sing-box", "Запустите или импортируйте warp-singbox.json. В профиле есть tun, DNS и маршрут по умолчанию через WARP."),
                ("NekoBox и похожие GUI", "Импортируйте JSON, выдайте разрешение VPN и подключитесь."),
                ("Уже собранные цепочки Sing-box", "Исходящий WireGuard можно перенести в более крупный конфиг, если WARP — лишь один из выходов."),
                ("Не профиль AmneziaWG", "Поля jc, jmin, jmax, s1, s2 и h1 в JSON не записываются. Если нужна обфускация, используйте AmneziaWG."),
            ],
            "generate_h": "Как сгенерировать конфиг Sing-box WARP",
            "generate": [
                "Откройте генератор и выберите вкладку Sing-box.",
                "Нажмите «Сгенерировать конфиг». WarpGen регистрирует устройство WARP и записывает JSON с tun, исходящим WireGuard, reserved и DNS через https://1.1.1.1/dns-query.",
                "Скачайте warp-singbox.json.",
                "Если для цепочки нужен только outbound, сгенерируйте тот же файл и скопируйте WireGuard outbound в существующий конфиг.",
            ],
            "import_h": "Как импортировать JSON Sing-box WARP",
            "import": [
                "В NekoBox или другом GUI импортируйте warp-singbox.json как профиль или локальный конфиг.",
                "Разрешите VPN / tun, когда система спросит.",
                "Запустите профиль и проверьте, что трафик выходит через Cloudflare.",
                "На компьютере укажите ядру sing-box этот JSON и запустите его с правом создать tun-интерфейс.",
            ],
            "issues_h": "Проблемы Sing-box с WARP и что делать",
            "issues": [
                ("Ядро стартует, но туннеля нет", "Tun-входу нужно разрешение ОС. Выдайте доступ VPN и запустите профиль снова."),
                ("JSON не принимается", "Проверьте, что импортирован warp-singbox.json, а не YAML Clash или .conf WireGuard. Sing-box ждёт JSON."),
                ("Нужны junk-пакеты", "JSON Sing-box WARP от WarpGen — обычный WireGuard. Для обфускации перейдите на AmneziaWG."),
                ("Рукопожатие не проходит", "Смените порт endpoint WARP и сгенерируйте снова. Здесь действуют те же запасные порты 2408 / 1701 / 4500."),
            ],
            "faq": [
                ("Есть ли в конфиге Sing-box WARP tun-вход?", "Да. warp-singbox.json — полный профиль с tun, исходящим WireGuard, DNS и маршрутом по умолчанию через WARP."),
                ("Нужен ли sing-box-lx или другая ветка с AmneziaWG?", "Для этого файла нет. Официальный sing-box принимает обычный WireGuard outbound, который пишет WarpGen."),
                ("Импортирует ли NekoBox этот JSON?", "Да. Импортируйте warp-singbox.json, разрешите VPN и подключитесь."),
                ("Поле reserved записано?", "Да. Исходящий WireGuard содержит reserved, полученные при регистрации устройства WARP."),
                ("Можно ли использовать WARP как второй outbound Sing-box?", "Да. Сгенерируйте JSON, перенесите WireGuard outbound в существующий конфиг и разведите трафик правилами route."),
            ],
            "cta": "Сгенерировать конфиг Sing-box WARP",
            "cta_note": "Кнопка открывает генератор с уже выбранным форматом Sing-box.",
            "nav_guides": "Инструкции",
            "nav_tool": "Генератор",
            "nav_home": "Главная",
            "related_h": "Другие инструкции по WARP",
            "faq_h": "Вопросы о конфиге Sing-box WARP",
            "steps_label": "Шаг",
            "clients_label": "Поддерживаемые клиенты",
            "disclaimer": "WarpGen — неофициальный инструмент. Он не связан с Cloudflare, Inc., не одобрен и не спонсируется ею. Cloudflare и Cloudflare WARP — товарные знаки Cloudflare, Inc.",
        },
    },
]


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def page_url(lang: str, slug: str) -> str:
    if lang == "en":
        return f"{SITE}/en/{slug}"
    return f"{SITE}/{slug}"


def tool_url(lang: str, fmt: str | None) -> str:
    base = "/en" if lang == "en" else "/"
    if not fmt:
        return f"{base}#generator" if base != "/" else "/#generator"
    if lang == "en":
        return f"/en?format={fmt}#generator"
    return f"/?format={fmt}#generator"


def render(page: dict, lang: str) -> str:
    copy = page[lang]
    slug = page["slug"]
    other = "ru" if lang == "en" else "en"
    canonical = page_url(lang, slug)
    ru_url = page_url("ru", slug)
    en_url = page_url("en", slug)
    home = "/en" if lang == "en" else "/"
    other_href = ru_url.replace(SITE, "") if lang == "en" else en_url.replace(SITE, "")
    other_label = "Русский" if lang == "en" else "English"
    locale = "en_US" if lang == "en" else "ru_RU"
    html_lang = lang
    cta_href = tool_url(lang, page["format"])

    related = []
    for other_page in PAGES:
        if other_page["slug"] == slug:
            continue
        href = f"/en/{other_page['slug']}" if lang == "en" else f"/{other_page['slug']}"
        related.append(
            f'<li><a class="text-cyan-300 hover:underline" href="{href}">{esc(other_page[lang]["h1"])}</a></li>'
        )

    client_cards = []
    for name, desc in copy["clients"]:
        client_cards.append(
            "<div class=\"rounded-xl border border-zinc-800 bg-zinc-950/60 p-4 space-y-1.5\">"
            f"<h3 class=\"font-semibold text-white text-sm\">{esc(name)}</h3>"
            f"<p class=\"text-xs text-zinc-400 leading-relaxed\">{esc(desc)}</p>"
            "</div>"
        )

    generate_items = []
    for i, step in enumerate(copy["generate"], start=1):
        generate_items.append(
            "<li class=\"flex gap-3\">"
            f"<span class=\"text-cyan-400 font-mono text-[11px] mt-0.5 shrink-0\">{i:02d}</span>"
            f"<span>{esc(step)}</span>"
            "</li>"
        )

    import_items = []
    for item in copy["import"]:
        import_items.append(
            f'<li class="flex gap-2"><span class="text-cyan-400">•</span><span>{esc(item)}</span></li>'
        )

    issue_cards = []
    for title, text in copy["issues"]:
        issue_cards.append(
            "<div class=\"rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 space-y-2\">"
            f"<h3 class=\"font-semibold text-white text-sm\">{esc(title)}</h3>"
            f"<p class=\"text-xs sm:text-sm text-zinc-400 leading-relaxed\">{esc(text)}</p>"
            "</div>"
        )

    faq_html = []
    faq_ld = []
    for q, a in copy["faq"]:
        faq_html.append(
            "<div class=\"rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 space-y-2\">"
            f"<h3 class=\"font-semibold text-white text-sm sm:text-base\">{esc(q)}</h3>"
            f"<p class=\"text-xs sm:text-sm text-zinc-400 leading-relaxed\">{esc(a)}</p>"
            "</div>"
        )
        faq_ld.append(
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
        )

    problem_ps = "".join(
        f'<p class="text-xs sm:text-sm text-zinc-400 leading-relaxed">{esc(p)}</p>'
        for p in copy["problem"]
    )
    why_ps = "".join(
        f'<p class="text-xs sm:text-sm text-zinc-400 leading-relaxed">{esc(p)}</p>'
        for p in copy["why"]
    )

    guide_links = []
    for other_page in PAGES:
        href = f"/en/{other_page['slug']}" if lang == "en" else f"/{other_page['slug']}"
        current = other_page["slug"] == slug
        cls = (
            "inline-flex items-center px-3 py-1.5 rounded-full bg-cyan-500/10 border border-cyan-500/40 text-cyan-300"
            if current
            else "inline-flex items-center px-3 py-1.5 rounded-full bg-zinc-900 border border-zinc-800 text-zinc-300 hover:border-cyan-500/60 hover:text-white transition-colors"
        )
        guide_links.append(f'<li><a href="{href}" class="{cls}">{esc(other_page[lang]["h1"])}</a></li>')

    howto_steps = [
        {"@type": "HowToStep", "position": i, "name": f"{copy['steps_label']} {i}", "text": step}
        for i, step in enumerate(copy["generate"], start=1)
    ]

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": copy["h1"],
                "url": canonical,
                "inLanguage": lang,
                "description": copy["description"],
                "isPartOf": {"@id": SITE + "/#website"},
                "about": {"@id": SITE + "/#software"},
                "dateModified": TODAY,
            },
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "name": "WarpGenerator",
                "url": SITE + "/",
            },
            {
                "@type": "SoftwareApplication",
                "@id": SITE + "/#software",
                "name": "WarpGenerator",
                "url": SITE + "/",
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any",
                "keywords": "Cloudflare WARP, WireGuard, AmneziaWG Config Generator",
                "description": "Free independent Cloudflare WARP config generator for WireGuard and AmneziaWG. Not affiliated with Cloudflare.",
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": copy["nav_home"], "item": SITE + home},
                    {"@type": "ListItem", "position": 2, "name": copy["h1"], "item": canonical},
                ],
            },
            {
                "@type": "HowTo",
                "name": copy["generate_h"],
                "inLanguage": lang,
                "step": howto_steps,
            },
            {"@type": "FAQPage", "mainEntity": faq_ld},
        ],
    }

    return f"""<!DOCTYPE html>
<html lang="{html_lang}" class="dark scroll-smooth">
<head>
  <script>
    (function (w, d, s, l, i) {{
      w[l] = w[l] || [];
      w[l].push({{ 'gtm.start': new Date().getTime(), event: 'gtm.js' }});
      var f = d.getElementsByTagName(s)[0],
        j = d.createElement(s),
        dl = l !== 'dataLayer' ? '&l=' + l : '';
      j.async = true;
      j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
      f.parentNode.insertBefore(j, f);
    }})(window, document, 'script', 'dataLayer', 'GTM-MCGLHBH4');
  </script>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(copy["title"])}</title>
  <meta name="description" content="{esc(copy["description"])}" />
  <meta name="keywords" content="{esc(copy["keywords"])}" />
  <meta name="theme-color" content="#09090b" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%2306b6d4'/%3E%3Cpath d='M13 10V3L4 14h7v7l9-11h-7z' fill='%2309090b'/%3E%3C/svg%3E" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="WarpGen" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:title" content="{esc(copy["title"])}" />
  <meta property="og:description" content="{esc(copy["description"])}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{SITE}/assets/og.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(copy["title"])}" />
  <meta name="twitter:description" content="{esc(copy["description"])}" />
  <meta name="twitter:image" content="{SITE}/assets/og.png" />
  <link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt" />
  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="ru" href="{ru_url}" />
  <link rel="alternate" hreflang="en" href="{en_url}" />
  <link rel="alternate" hreflang="x-default" href="{ru_url}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/assets/tailwind.css" />
  <style>
    body {{ background-color: #09090b; color: #e4e4e7; }}
    ::-webkit-scrollbar {{ width: 8px; height: 8px; }}
    ::-webkit-scrollbar-track {{ background: #18181b; }}
    ::-webkit-scrollbar-thumb {{ background: #3f3f46; border-radius: 4px; }}
  </style>
  <script type="application/ld+json">
  {json.dumps(graph, ensure_ascii=False, indent=2)}
  </script>
</head>
<body class="min-h-screen flex flex-col antialiased selection:bg-cyan-500/30 selection:text-cyan-200">
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MCGLHBH4" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <header class="sticky top-0 z-40 border-b border-zinc-800/80 bg-[#09090b]/85 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex flex-wrap items-center justify-between gap-3">
      <a href="{home}" class="flex items-center gap-2.5 group">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-cyan-500 to-emerald-500 flex items-center justify-center shadow-lg shadow-cyan-500/20">
          <svg aria-hidden="true" class="w-5 h-5 text-zinc-950" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.4">
            <path stroke-linecap="round" stroke-linejoin="round" d="M13 10V3L4 14h7v7l9-11h-7z" />
          </svg>
        </div>
        <div class="flex flex-col">
          <span class="font-bold text-base sm:text-lg tracking-tight text-white leading-none">Warp<span class="text-cyan-400">Gen</span></span>
          <span class="text-[10px] font-mono uppercase tracking-wider text-zinc-400 mt-0.5">{esc(copy["h1"])}</span>
        </div>
      </a>
      <div class="flex flex-wrap items-center gap-2 text-xs">
        <a href="{home}" class="inline-flex items-center px-3 py-1.5 rounded-full bg-zinc-900 border border-zinc-800 text-zinc-300 hover:border-cyan-500/60 hover:text-white transition-colors">{esc(copy["nav_home"])}</a>
        <a href="{cta_href}" class="inline-flex items-center px-3 py-1.5 rounded-full bg-cyan-500/10 border border-cyan-500/40 text-cyan-300 hover:bg-cyan-500/20 hover:text-white transition-colors">{esc(copy["nav_tool"])}</a>
        <a href="{other_href}" hreflang="{other}" lang="{other}" class="inline-flex items-center px-3 py-1.5 rounded-full bg-zinc-900 border border-zinc-800 text-zinc-300 hover:border-cyan-500/60 hover:text-white transition-colors">{other_label}</a>
      </div>
    </div>
  </header>

  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-5 sm:py-10 space-y-8 sm:space-y-10">
    <nav aria-label="{esc(copy["nav_guides"])}">
      <ul class="flex flex-wrap gap-2 text-xs">
        {''.join(guide_links)}
      </ul>
    </nav>

    <section class="space-y-3">
      <p class="text-xs text-zinc-500"><a href="{home}" class="hover:text-zinc-300">{esc(copy["nav_home"])}</a> / {esc(copy["h1"])}</p>
      <h1 class="text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight text-white">{esc(copy["h1"])}</h1>
      <p class="text-sm sm:text-base text-zinc-400 max-w-3xl leading-relaxed">{esc(copy["lead"])}</p>
      <div class="flex flex-wrap gap-2 pt-1">
        <a href="{cta_href}" class="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-500/30 text-sm font-medium text-cyan-300 transition-all">{esc(copy["cta"])}</a>
      </div>
      <p class="text-xs text-zinc-500">{esc(copy["cta_note"])}</p>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["problem_h"])}</h2>
      <div class="rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 sm:p-6 space-y-3">{problem_ps}</div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["why_h"])}</h2>
      <div class="rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 sm:p-6 space-y-3">{why_ps}</div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["clients_h"])}</h2>
      <p class="text-sm text-zinc-400">{esc(copy["clients_intro"])}</p>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{''.join(client_cards)}</div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["generate_h"])}</h2>
      <ol class="rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 sm:p-6 space-y-3 text-xs sm:text-sm text-zinc-400 leading-relaxed">{''.join(generate_items)}</ol>
      <a href="{cta_href}" class="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-500/30 text-sm font-medium text-cyan-300 transition-all">{esc(copy["cta"])}</a>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["import_h"])}</h2>
      <ul class="rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 sm:p-6 space-y-2 text-xs sm:text-sm text-zinc-400 leading-relaxed">{''.join(import_items)}</ul>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["issues_h"])}</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{''.join(issue_cards)}</div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["faq_h"])}</h2>
      <div class="space-y-3">{''.join(faq_html)}</div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl sm:text-2xl font-bold text-white">{esc(copy["related_h"])}</h2>
      <ul class="rounded-2xl border border-zinc-800 bg-zinc-900/50 p-5 space-y-2 text-sm">{''.join(related)}</ul>
    </section>

    <section class="rounded-2xl border border-cyan-500/25 bg-zinc-900/70 p-5 sm:p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
      <div class="space-y-1">
        <p class="text-base font-semibold text-white">{esc(copy["cta"])}</p>
        <p class="text-xs text-zinc-400">{esc(copy["cta_note"])}</p>
      </div>
      <a href="{cta_href}" class="inline-flex items-center justify-center px-5 py-3 rounded-xl bg-white hover:bg-zinc-200 text-zinc-950 font-semibold text-sm transition-all">{esc(copy["nav_tool"])}</a>
    </section>
  </main>

  <footer class="border-t border-zinc-800/80 bg-[#070709] mt-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-3 text-xs text-zinc-500">
      <p>WarpGen · <a href="{home}" class="text-cyan-400 hover:underline">{SITE.replace("https://", "")}</a> · <a href="/about" class="text-cyan-400 hover:underline">About</a> · <a href="https://github.com/ginginli/wrap" class="text-cyan-400 hover:underline">GitHub</a></p>
      <p class="text-[11px] leading-relaxed text-zinc-600 max-w-4xl">{esc(copy["disclaimer"])}</p>
    </div>
  </footer>
  <script src="/assets/analytics.js"></script>
  <script src="/assets/ads.js" defer></script>
</body>
</html>
"""


def write_pages() -> list[Path]:
    written = []
    for page in PAGES:
        ru_path = ROOT / page["slug"] / "index.html"
        en_path = ROOT / "en" / page["slug"] / "index.html"
        ru_path.parent.mkdir(parents=True, exist_ok=True)
        en_path.parent.mkdir(parents=True, exist_ok=True)
        ru_path.write_text(render(page, "ru"), encoding="utf-8")
        en_path.write_text(render(page, "en"), encoding="utf-8")
        written.extend([ru_path, en_path])
    return written


if __name__ == "__main__":
    for path in write_pages():
        print(path.relative_to(ROOT))
