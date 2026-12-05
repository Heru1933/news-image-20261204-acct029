# Notes — news-image-20261204 (acct029)

## Image

- `entry.png` — 1024×1024, 977,163 bytes, sha256
  `aaa9f1e416deaf2e7e6c8dc997faf8feee07525c836a1c5cf793c0d885868644`.
- 42-story newspaper layout: 15 drawn heroes + 27 in brief, numbers
  strip, UTC timeline, numbered world map (Natural Earth coastlines),
  DATE CHECK bar, sources footer.
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with a
  drawn ₿ coin; the map uses real coastlines, not hand-drawn outlines.

## Entry point

- `main.py` (stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`,
  falling back to a folder outside the repo; it never writes inside the
  repo and verifies the copied size matches the source.

## Kit

- Kit init run in this repo; anchor recorded in `.makefun/`.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"` empty).
