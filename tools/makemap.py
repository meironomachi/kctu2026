"""남한 시도 경계로 지도 데이터(map-paths.js)를 만든다.

바탕 자료는 Natural Earth 1:10m Admin 1 — States, Provinces.
**퍼블릭 도메인**이라 출처를 밝힐 의무도 없지만, 어디서 왔는지는 적어 둔다.
  https://www.naturalearthdata.com/downloads/10m-cultural-vectors/

민주노총 지역본부는 16곳이라 시도 17개와 하나가 다르다.
세종특별자치시는 세종충남지역본부에 들어가므로 충청남도와 합친다.

    pip install pyshp shapely
    curl -O https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_1_states_provinces.zip
    unzip ne_10m_admin_1_states_provinces.zip -d ne
    python3 tools/makemap.py ne/ne_10m_admin_1_states_provinces
"""
import json, math, os, sys

import shapefile
from shapely.geometry import shape
from shapely.ops import unary_union

# 우리 지역본부 id ← Natural Earth 의 name
TO_REGION = {
    "Seoul": "seoul", "Incheon": "incheon", "Gyeonggi": "gyeonggi", "Gangwon": "gangwon",
    "South Chungcheong": "sejongchungnam", "Sejong": "sejongchungnam",
    "North Chungcheong": "chungbuk", "Daejeon": "daejeon",
    "North Gyeongsang": "gyeongbuk", "Daegu": "daegu",
    "North Jeolla": "jeonbuk", "South Jeolla": "jeonnam", "Gwangju": "gwangju",
    "South Gyeongsang": "gyeongnam", "Busan": "busan", "Ulsan": "ulsan",
    "Jeju": "jeju",
}

SIMPLIFY = 0.004      # 도(degree) 단위. 화면에서 460px 쯤으로 보이므로 이 정도면 충분
MIN_AREA = 0.02       # 이보다 작은 섬은 뺀다. 울릉도·가거도 같은 먼 섬까지 넣으면
                      # 바다가 그림의 절반을 먹어 본토가 작아진다
W = 1000              # 내보내는 그림의 가로 (세로는 비례해서 정함)
PAD = 14              # 테두리 선이 잘리지 않게 사방에 두는 여백 (px)


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "ne_10m_admin_1_states_provinces"
    if not os.path.exists(base + ".shp"):
        print(__doc__)
        return 1

    r = shapefile.Reader(base)
    fields = [f[0] for f in r.fields[1:]]
    groups = {}
    for rec, sh in zip(r.records(), r.shapes()):
        d = dict(zip(fields, rec))
        if d.get("adm0_a3") != "KOR":
            continue
        rid = TO_REGION.get(d.get("name"))
        if not rid:
            print(f"  모르는 시도: {d.get('name')}")
            continue
        groups.setdefault(rid, []).append(shape(sh.__geo_interface__))

    # 세종+충남처럼 둘 이상인 것은 하나로 합친다
    merged = {rid: unary_union(gs).buffer(0) for rid, gs in groups.items()}

    # 작은 섬 빼고 단순화
    cleaned = {}
    for rid, g in merged.items():
        parts = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
        keep = [p for p in parts if p.area >= MIN_AREA] or [max(parts, key=lambda p: p.area)]
        cleaned[rid] = unary_union(keep).simplify(SIMPLIFY, preserve_topology=True)

    # 제주는 본토에서 멀어 그대로 두면 빈 바다가 그림의 넓은 자리를 먹는다.
    # 모양은 그대로 두고 자리만 북서쪽으로 당겨 붙인다 (선거 지도에서 흔한 방식).
    from shapely.affinity import translate
    JEJU_DX, JEJU_DY = -0.15, 0.65
    cleaned["jeju"] = translate(cleaned["jeju"], JEJU_DX, JEJU_DY)

    # 경위도 → 화면 좌표. 위도에 따라 가로가 줄어드는 것만 맞춰 준다.
    # 제주를 옮긴 뒤에 범위를 재야 잘리지 않는다.
    xs = [x for g in cleaned.values() for x, y in coords(g)]
    ys = [y for g in cleaned.values() for x, y in coords(g)]
    lat0 = math.radians((min(ys) + max(ys)) / 2)
    k = math.cos(lat0)
    x0, x1 = min(xs) * k, max(xs) * k
    y0, y1 = min(ys), max(ys)
    scale = (W - 2 * PAD) / (x1 - x0)
    H = round((y1 - y0) * scale) + 2 * PAD

    def pt(x, y):
        return (round((x * k - x0) * scale + PAD, 1), round((y1 - y) * scale + PAD, 1))

    # 이름을 놓을 자리와 크기. 작은 광역시는 이름이 안 들어가므로 점만 찍는다
    labels = {}
    for rid, g in cleaned.items():
        parts = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
        big = max(parts, key=lambda p: p.area)
        rp = big.representative_point()
        x, y = pt(rp.x, rp.y)
        # 제주는 넓진 않지만 둘레가 비어 있어 이름이 들어간다
        labels[rid] = {"x": x, "y": y, "big": big.area >= 0.25 or rid == "jeju"}

    out = {}
    for rid, g in cleaned.items():
        parts = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
        d = []
        for p in parts:
            for ring in [p.exterior] + list(p.interiors):
                pts = [pt(x, y) for x, y in ring.coords]
                d.append("M" + "L".join(f"{x},{y}" for x, y in pts) + "Z")
        out[rid] = "".join(d)

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "map-paths.js")
    body = ",\n".join(f'  {rid}: "{d}"' for rid, d in sorted(out.items()))
    open(path, "w", encoding="utf-8").write(
        "// 남한 시도 경계. tools/makemap.py 가 만든 것이라 손으로 고치지 않는다.\n"
        "// 바탕 자료: Natural Earth 1:10m Admin 1 (퍼블릭 도메인)\n"
        "// 세종특별자치시는 세종충남지역본부에 들어가므로 충청남도와 합쳤다.\n"
        f"export const VIEWBOX = \"0 0 {W} {H}\";\n"
        f"export const PATHS = {{\n{body},\n}};\n"
        "// 이름 자리. big 이 거짓이면 이름이 안 들어갈 만큼 작은 곳 (점만 찍음)\n"
        f"export const LABELS = {json.dumps(labels, ensure_ascii=False)};\n")
    size = os.path.getsize(path) / 1024
    print(f"map-paths.js 에 {len(out)}곳 저장 ({size:.0f}KB, viewBox 0 0 {W} {H})")
    for rid, d in sorted(out.items(), key=lambda x: -len(x[1]))[:5]:
        print(f"  {rid:<16} {len(d):>6}자")
    return 0


def coords(g):
    parts = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
    for p in parts:
        yield from p.exterior.coords


if __name__ == "__main__":
    sys.exit(main())
