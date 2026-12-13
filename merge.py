import base64
import urllib.request

URLS = [
    "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-NL.txt",
    "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-FR.txt",
    "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-IT.txt",
    "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-AE.txt",
    "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-DE.txt",
]

links = []
seen = set()

for url in URLS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        raw = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore").strip()
        if not raw:
            continue
        padded = raw + "=" * (-len(raw) % 4)
        decoded = base64.b64decode(padded, validate=False).decode("utf-8", errors="ignore")
        for line in decoded.splitlines():
            line = line.strip()
            if line and line not in seen:
                seen.add(line)
                links.append(line)
    except Exception as exc:
        print(f"Skipping {url}: {exc}")

merged_text = "\n".join(links)
merged_b64 = base64.b64encode(merged_text.encode("utf-8")).decode("ascii")

with open("merged-sub.txt", "w", encoding="utf-8") as f:
    f.write(merged_b64)

print(f"Wrote {len(links)} unique links to merged-sub.txt")
