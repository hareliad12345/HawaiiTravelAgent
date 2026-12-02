---
name: weather-drill
description: Weather check for any trip recommendation or summit/beach/hike day in Hawaii (NWS hourly grid + surf, summit inversion reading, screenshot requests for MKWC/webcams). Use before recommending any outdoor stop for today/tomorrow, and for Haleakalā / Mauna Kea / ridge hikes.
---

# Weather drill (Hawaii trip)

Answer in Hebrew. Short. Table first, then a 2–3 line interpretation, then options for the user to decide (not a decision for them).

## 1. Pull data yourself (NWS – accessible)
`python3 tools/nws.py <lat> <lon> [hours] [--surf]` → HST table: sky %, RH %, PoP %, temp °C, wind/gust mph + Surf Zone Forecast (Maui / Big Island).

Saved points:
| Place | lat, lon |
|---|---|
| Haleakalā summit | 20.709, -156.253 |
| Haleakalā mid-slope (~1,070 m, cloud band) | 20.76, -156.32 |
| Waiheʻe Ridge trailhead / ridge | 20.953, -156.531 / 20.94, -156.545 |
| Wailea / Kihei | 20.69, -156.44 / 20.75, -156.45 |
| Hāna / Kīpahulu | 20.76, -155.99 / 20.66, -156.04 |
| Kapalua / Napili | 21.0, -156.66 |
| Mauna Kea summit | 19.82, -155.47 |

## 2. Summit reading (Haleakalā 3,055 m / Mauna Kea 4,200 m)
- Summit RH < ~20% + dewpoint below 0 → summit above the inversion → fog at summit unlikely. RH > ~70% at summit → fog/cloud at summit = main risk.
- Mid-slope RH 85–100% → cloud band below → "sea of clouds" likely.
- Sky cover % does NOT say where clouds are (high thin = good colors; thick bank on west horizon = sun lost early). Say so; don't guess.
- NWS grid summit temps run warm. Tell them to plan 5–10°C at Haleakalā sunset, ~0–5°C at Mauna Kea, plus wind chill.
- Forecasts 3+ days out: flag lower confidence.

## 3. Ask the user for screenshots (no direct access)
- MKWC: mkwc.ifa.hawaii.edu (blocked for agent). Mauna Kea forecast + Maui WRF maps / inversion height. Check the issue time in the header.
- Live summit webcams: search "Haleakala webcams" (IfA) / "Mauna Kea webcams" – best "right now" signal.
- NWS graph link (copy-ready): https://forecast.weather.gov/MapClick.php?lat=20.7097&lon=-156.2533&FcstType=graphical (change lat/lon for other places).

## 4. Always include
Cloud + inversion, showers, wind/gusts, surf for the relevant shore (NWS SRF), sunset time, moon if stars matter, light direction if relevant, Plan B. Back-sensitive notes (mud, steep wet sections).
