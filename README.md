# The World in One Picture — 4 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261204-blue)](https://make.fun/bounty/news-image-20261204)
[![image](https://img.shields.io/badge/image-1024%C3%971024%20PNG-brightgreen)](entry.png)
[![size](https://img.shields.io/badge/size-108%20KB-brightgreen)](entry.png)

**Bounty:** [news-image-20261204 — "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204) · $100 USDC · entries close 2026-12-06T00:00:00Z

## What the image shows

A front-page-style image, **"The World in One Picture"**, with four panels for Friday 4 December 2026, plus a markets ticker:

| Panel | Story |
|---|---|
| **1 · Venezuela** | Exiled opposition leader Edmundo González returns home after two years in Spanish exile, greeted by crowds chanting "elections now", as Venezuela turns a page after Maduro's removal. |
| **2 · Climate** | The strongest El Niño since records began in 1950 will persist well into 2027, the WMO says — raising the risk of extreme heat, floods and droughts worldwide. |
| **3 · Tech & AI** | Nvidia chief Jensen Huang is grilled in the US Senate over China chip claims, as OpenAI, Google, Apple, Anthropic, Microsoft and Cloudflare warn AI could break today's encryption. |
| **4 · Europe** | Germany summons Russia's envoy and pledges more IRIS-T air-defence missiles to Ukraine after a drone strike damaged its embassy in Kyiv. |

**Ticker:** Brent crude $92.94 (▼2.5%), WTI $84.36 (▼3%), gold $3,756 (▲2.6%).

Sources: BBC, Euronews, WMO, US Senate, Reuters via press roundups, 4 December 2026.

## How it works

- `entry.png` — the rendered 1024×1024 PNG (108,695 bytes, under the 1 MiB limit).
- `main.py` — **pure Python standard library** (no Pillow, no network). It validates that `entry.png` is a whole PNG within the 1024×1024 / 1 MiB limits, then copies it to `/output/entry.png`. Running it twice produces byte-identical output.
- `compose.py` — the build tool that drew `entry.png` with Pillow. The grader never runs it; it is kept here so the image is reproducible.

## Verify

```sh
python3 compose.py        # re-render entry.png (needs Pillow, local only)
python3 main.py           # writes /output/entry.png
python3 main.py           # run again — same sha256
sha256sum /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
