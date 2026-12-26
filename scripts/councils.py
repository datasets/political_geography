"""Build data/uk-council-areas.csv from the Office for National Statistics lookup for May 2026.

Run from the repository root: python scripts/councils.py
"""
import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SERVICE = ("https://services1.arcgis.com/ESMARspQHYMw9BZ9/ArcGIS/rest/services/"
           "WD26_LAD26_CTYUA26_RGN26_CTRY26_UK_LU/FeatureServer/0/query")
OUT = Path(__file__).resolve().parent.parent / "data" / "uk-council-areas.csv"
KINDS = {
    "E06": "unitary authority", "E07": "district", "E08": "metropolitan borough", "E09": "London borough",
    "S12": "council area", "W06": "principal area", "N09": "district",
}


def main():
    query = urlencode({
        "where": "1=1", "outFields": "LAD26CD,LAD26NM,CTYUA26NM,RGN26NM,CTRY26NM",
        "returnDistinctValues": "true", "returnGeometry": "false", "f": "json",
    })
    request = Request(f"{SERVICE}?{query}", headers={"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"})
    with urlopen(request, timeout=60) as response:
        reply = json.load(response)
    if reply.get("exceededTransferLimit"):
        raise SystemExit("ONS returned only part of the list")
    rows = []
    for feature in reply["features"]:
        a = feature["attributes"]
        code, name, parent = a["LAD26CD"], a["LAD26NM"], a["CTYUA26NM"]
        kind = "City of London" if code == "E09000001" else KINDS[code[:3]]
        county = parent if code.startswith("E07") else ""
        rows.append([code, name, kind, county, a["RGN26NM"] or a["CTRY26NM"], a["CTRY26NM"]])
    if len(rows) != 361 or len({r[0] for r in rows}) != 361:
        raise SystemExit(f"Expected 361 council areas, got {len(rows)}")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["code", "name", "type", "county", "region", "nation"])
        writer.writerows(sorted(rows))


if __name__ == "__main__":
    main()
