#!/usr/bin/env python3
"""NWS point forecast for the Hawaii trip. Usage:
  python3 tools/nws.py <lat> <lon> [hours=36] [--surf]
Prints a table in HST: sky cover %, RH %, PoP %, temp C, wind/gust mph.
--surf adds the latest NWS Surf Zone Forecast (SRFHFO) sections for Big Island + Maui.
Units: grid wind comes in km/h -> converted to mph. Temps shown in C (summit temps in grid run warm)."""
import sys, json, urllib.request, datetime as dt
UA = {"User-Agent": "trip-weather-tool"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
def series(p, k):
    out = []
    for v in p[k]["values"]:
        start, dur = v["validTime"].split("/")
        t = dt.datetime.fromisoformat(start)
        h = int(dur.split("T")[1].rstrip("H")) if "T" in dur and dur.endswith("H") else 1
        d = int(dur[1:dur.index("D")]) if "D" in dur else 0
        for i in range(d * 24 + h):
            out.append((t + dt.timedelta(hours=i), v["value"]))
    return dict(out)
def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    lat, lon = float(a[0]), float(a[1]); hours = int(a[2]) if len(a) > 2 else 36
    pt = get(f"https://api.weather.gov/points/{lat},{lon}")["properties"]
    g = get(pt["forecastGridData"])["properties"]
    print(f"Grid elev {g['elevation']['value']:.0f} m | updated {g['updateTime']} (UTC)")
    S = {k: series(g, k) for k in ["skyCover","relativeHumidity","probabilityOfPrecipitation","temperature","windSpeed","windGust","windDirection"]}
    now = dt.datetime.now(dt.timezone.utc).replace(minute=0, second=0, microsecond=0)
    print("HST            Sky RH  PoP  T°C  Wind  Gust Dir")
    for i in range(hours):
        t = now + dt.timedelta(hours=i)
        f = lambda k: S[k].get(t)
        ws, wg = f("windSpeed"), f("windGust")
        n = lambda x, w, fmt="0f", div=1: f"{x/div:>{w}.{fmt}}" if x is not None else " " * (w - 1) + "-"
        print(f"{(t-dt.timedelta(hours=10)).strftime('%a %d %H:00')}  {n(f('skyCover'),3)} {n(f('relativeHumidity'),3)} {n(f('probabilityOfPrecipitation'),3)} {n(f('temperature'),5,'1f')} {n(ws,5,'0f',1.609)} {n(wg,5,'0f',1.609)} {n(f('windDirection'),4)}")
    if "--surf" in sys.argv:
        pid = get("https://api.weather.gov/products/types/SRF/locations/HFO")["@graph"][0]["@id"]
        txt = get(pid)["productText"]
        for key in ["\nMaui-", "\nBig Island Leeward-", "\nBig Island Windward"]:
            i = txt.find(key)
            if i >= 0: print("\n" + txt[i:i+1100].split("$$")[0])
if __name__ == "__main__":
    main()
