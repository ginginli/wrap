#!/bin/bash
# Submit WarpGen sitemap URLs to IndexNow (Bing, Yandex and other partners).
# Run after the key file is live: ./submit-indexnow.sh
set -euo pipefail

HOST="warpgenerator.vercel.app"
KEY="2e60c87bef3eb72c2bf24f095b44b68f"
SITE_URL="https://${HOST}"
KEY_LOCATION="${SITE_URL}/${KEY}.txt"
SITEMAP_URL="${SITE_URL}/sitemap.xml"
ENDPOINT="https://api.indexnow.org/indexnow"

echo "Checking IndexNow key file: ${KEY_LOCATION}"
KEY_BODY="$(curl -sSL --max-time 20 "${KEY_LOCATION}" | tr -d '\r\n' || true)"
if [ "${KEY_BODY}" != "${KEY}" ]; then
  echo "Key file is missing or does not match. Deploy ${KEY}.txt first."
  exit 1
fi

echo "Reading sitemap: ${SITEMAP_URL}"
PAYLOAD="$(python3 - "${HOST}" "${KEY}" "${KEY_LOCATION}" "${SITEMAP_URL}" <<'PY'
import json, sys, urllib.request, xml.etree.ElementTree as ET

host, key, key_location, sitemap_url = sys.argv[1:]
req = urllib.request.Request(sitemap_url, headers={"User-Agent": "warpgen-indexnow/1.0"})
with urllib.request.urlopen(req, timeout=20) as resp:
    xml = resp.read()

root = ET.fromstring(xml)
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = []
for loc in root.findall(".//sm:loc", ns):
    url = (loc.text or "").strip()
    if url:
        urls.append(url)

if not urls:
    raise SystemExit("sitemap contained no URLs")

print(json.dumps({
    "host": host,
    "key": key,
    "keyLocation": key_location,
    "urlList": urls,
}, ensure_ascii=False))
PY
)"

echo "Submitting URLs to IndexNow..."
HTTP_CODE="$(curl -sS -o /tmp/warpgen-indexnow-response.txt -w "%{http_code}" \
  -X POST "${ENDPOINT}" \
  -H "Content-Type: application/json; charset=utf-8" \
  --data "${PAYLOAD}")"

echo "HTTP ${HTTP_CODE}"
if [ -s /tmp/warpgen-indexnow-response.txt ]; then
  cat /tmp/warpgen-indexnow-response.txt
  echo
fi

if [ "${HTTP_CODE}" = "200" ] || [ "${HTTP_CODE}" = "202" ]; then
  echo "IndexNow accepted the submission."
  exit 0
fi

echo "IndexNow submission failed."
exit 1
