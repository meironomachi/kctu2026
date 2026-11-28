"""남한 시도 경계로 지도 데이터(map-paths.js)를 만든다.

바탕 자료는 **통계청(KOSTAT) 2018 행정구역 경계**를
southkorea/southkorea-maps 저장소의 kostat/ 쪽에서 받아 쓴다.
그 저장소가 밝힌 조건은 "KOSTAT: Free to share or remix" 이다.
  https://github.com/southkorea/southkorea-maps

Natural Earth 를 쓰다가 갈아탔다. 거긴 시도 경계가 30년쯤 묵어서
대구 달성군·부산 기장군이 아직 경북·경남에 들어가 있고
울진군이 강원도로 가 있었다.

민주노총 지역본부는 16곳이라 시도 17개와 하나가 다르다.
세종특별자치시는 세종충남지역본부에 들어가므로 충청남도와 합친다.
군위군은 2023년에 경북에서 대구로 넘어갔는데 2018년 자료라
아직 경북에 있다. 시군구 자료에서 떼어다 대구에 붙인다.

    pip install shapely
    base=https://raw.githubusercontent.com/southkorea/southkorea-maps/master/kostat/2018/json
    curl -LO $base/skorea-provinces-2018-geo.json
    curl -LO $base/skorea-municipalities-2018-geo.json
    python3 tools/makemap.py <그 두 파일이 있는 폴더>
"""
import json, math, os, sys

from shapely.geometry import Polygon, shape
from shapely.ops import unary_union

# 우리 지역본부 id ← 통계청 시도 이름
TO_REGION = {
    "서울특별시": "seoul", "인천광역시": "incheon", "경기도": "gyeonggi", "강원도": "gangwon",
    "충청남도": "sejongchungnam", "세종특별자치시": "sejongchungnam",
    "충청북도": "chungbuk", "대전광역시": "daejeon",
    "경상북도": "gyeongbuk", "대구광역시": "daegu",
    "전라북도": "jeonbuk", "전라남도": "jeonnam", "광주광역시": "gwangju",
    "경상남도": "gyeongnam", "부산광역시": "busan", "울산광역시": "ulsan",
    "제주특별자치도": "jeju",
}

# 2018년 뒤에 소속이 바뀐 곳. 시군구 이름 → 가야 할 지역본부
MOVED = {"군위군": "daegu"}

SIMPLIFY = 0.008      # 도(degree) 단위. 화면에서 400px 쯤으로 보이므로 이 정도면 충분
MIN_AREA = 0.02       # 이보다 작은 섬은 뺀다. 울릉도·가거도 같은 먼 섬까지 넣으면
                      # 바다가 그림의 절반을 먹어 본토가 작아진다
MIN_HOLE = 0.004      # 이보다 작은 구멍은 메운다. 세종을 충남에 합칠 때 두 경계가
                      # 딱 안 맞아 머리카락 같은 틈이 123개 생기는데, 그대로 두면
                      # 고른 지역의 굵은 테두리가 그 틈까지 따라 그려져 지저분하다.
                      # 광주(전남 안·0.049)나 시화호(경기 해안·0.006) 같은 진짜
                      # 구멍은 이보다 훨씬 커서 남는다
W = 1000              # 내보내는 그림의 가로 (세로는 비례해서 정함)
PAD = 14              # 테두리 선이 잘리지 않게 사방에 두는 여백 (px)

# 제주는 본토에서 멀어 그대로 두면 빈 바다가 그림의 넓은 자리를 먹는다.
# 모양은 그대로 두고 자리만 당겨 붙인다 (선거 지도에서 흔한 방식).
JEJU_DX, JEJU_DY = -0.15, 0.65


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "."
    prov = os.path.join(src, "skorea-provinces-2018-geo.json")
    muni = os.path.join(src, "skorea-municipalities-2018-geo.json")
    if not (os.path.exists(prov) and os.path.exists(muni)):
        print(__doc__)
        return 1

    groups = {}
    for ft in json.load(open(prov, encoding="utf-8"))["features"]:
        name = ft["properties"]["name"]
        rid = TO_REGION.get(name)
        if not rid:
            print(f"  모르는 시도: {name}")
            continue
        groups.setdefault(rid, []).append(shape(ft["geometry"]).buffer(0))

    # 소속이 바뀐 군은 원래 시도에서 떼어 새 시도에 붙인다.
    # 같은 자료에서 뽑으므로 경계가 딱 맞아떨어진다
    for ft in json.load(open(muni, encoding="utf-8"))["features"]:
        rid = MOVED.get(ft["properties"]["name"])
        if not rid:
            continue
        g = shape(ft["geometry"]).buffer(0)
        for other in groups:
            if other != rid:
                groups[other] = [p.difference(g) for p in groups[other]]
        groups[rid].append(g)
        print(f"  {ft['properties']['name']} → {rid}")

    merged = {rid: unary_union(gs).buffer(0) for rid, gs in groups.items()}

    # 작은 섬 빼고 단순화
    cleaned = {}
    for rid, g in merged.items():
        parts = [p for p in explode(g) if p.area > 0]
        keep = [p for p in parts if p.area >= MIN_AREA] or [max(parts, key=lambda p: p.area)]
        cleaned[rid] = fill_slivers(unary_union(keep)).simplify(SIMPLIFY, preserve_topology=True)

    from shapely.affinity import translate
    cleaned["jeju"] = translate(cleaned["jeju"], JEJU_DX, JEJU_DY)

    # 경위도 → 화면 좌표. 위도에 따라 가로가 줄어드는 것만 맞춰 준다.
    # 제주를 옮긴 뒤에 범위를 재야 잘리지 않는다
    xs = [x for g in cleaned.values() for x, y in coords(g)]
    ys = [y for g in cleaned.values() for x, y in coords(g)]
    lat0 = math.radians((min(ys) + max(ys)) / 2)
    k = math.cos(lat0)
    x0, x1 = min(xs) * k, max(xs) * k
    y1 = max(ys)
    scale = (W - 2 * PAD) / (x1 - x0)
    H = round((y1 - min(ys)) * scale) + 2 * PAD

    def pt(x, y):
        return (round((x * k - x0) * scale + PAD, 1), round((y1 - y) * scale + PAD, 1))

    # 이름을 놓을 자리와 크기. 작은 광역시는 이름이 안 들어가므로 점만 찍는다
    labels = {}
    for rid, g in cleaned.items():
        big = max(explode(g), key=lambda p: p.area)
        rp = big.representative_point()
        x, y = pt(rp.x, rp.y)
        # 제주는 넓진 않지만 둘레가 비어 있어 이름이 들어간다
        labels[rid] = {"x": x, "y": y, "big": big.area >= 0.25 or rid == "jeju"}

    out = {}
    for rid, g in cleaned.items():
        d = []
        for p in explode(g):
            for ring in [p.exterior] + list(p.interiors):
                pts = [pt(x, y) for x, y in ring.coords]
                d.append("M" + "L".join(f"{x},{y}" for x, y in pts) + "Z")
        out[rid] = "".join(d)

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "map-paths.js")
    body = ",\n".join(f'  {rid}: "{d}"' for rid, d in sorted(out.items()))
    open(path, "w", encoding="utf-8").write(
        "// 남한 시도 경계. tools/makemap.py 가 만든 것이라 손으로 고치지 않는다.\n"
        "// 바탕 자료: 통계청(KOSTAT) 2018 행정구역 경계 (southkorea/southkorea-maps)\n"
        "// 세종특별자치시는 세종충남지역본부에 들어가므로 충청남도와 합쳤다.\n"
        "// 군위군은 2023년 대구 편입에 맞춰 시군구 자료에서 떼어 옮겼다.\n"
        f"export const VIEWBOX = \"0 0 {W} {H}\";\n"
        f"export const PATHS = {{\n{body},\n}};\n"
        "// 이름 자리. big 이 거짓이면 이름이 안 들어갈 만큼 작은 곳 (점만 찍음)\n"
        f"export const LABELS = {json.dumps(labels, ensure_ascii=False)};\n")
    size = os.path.getsize(path) / 1024
    print(f"map-paths.js 에 {len(out)}곳 저장 ({size:.0f}KB, viewBox 0 0 {W} {H})")
    for rid, d in sorted(out.items(), key=lambda x: -len(x[1]))[:5]:
        print(f"  {rid:<16} {len(d):>6}자")
    return 0


def fill_slivers(g):
    """머리카락처럼 가는 구멍을 메운다. 진짜 구멍(광주·시화호)은 남긴다."""
    return unary_union([
        Polygon(p.exterior, [r for r in p.interiors if Polygon(r).area >= MIN_HOLE])
        for p in explode(g)])


def explode(g):
    return list(g.geoms) if g.geom_type.startswith("Multi") else [g]


def coords(g):
    for p in explode(g):
        yield from p.exterior.coords


if __name__ == "__main__":
    sys.exit(main())
