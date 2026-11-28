"""지역본부 포스터에서 후보조 상징색을 뽑아 region-colors.js 를 만든다.

포스터(img/region/*.jpg)는 모두 760x1071 로 잘라 둔 같은 판형이다.
맨 위 제목 띠와 맨 아래 선관위 띠를 떼고 남은 칸이 후보조 자리인데,
후보조가 둘이면 위가 기호 1번, 아래가 기호 2번이다.

색은 '가장 넓게 깔린 진한 색'을 고른다. 살구색(얼굴)과 흰 바탕을
빼고 색상(hue)별로 묶어 가장 많은 묶음을 고른 뒤, 화면에서 막대로
썼을 때 밝은 쪽·어두운 쪽 어디서나 보이도록 밝기를 손본다.

    pip install pillow
    python3 tools/postercolor.py            # region-colors.js 새로 씀
    python3 tools/postercolor.py --sheet    # 눈으로 확인할 대조표도 같이
"""
import colorsys, json, os, sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
POSTERS = os.path.join(ROOT, "img", "region")

TOP, BOTTOM = 112, 1006   # 제목 띠 아래 ~ 선관위 띠 위
SEAM = 24                 # 두 칸이 맞닿는 자리는 서로 섞이니 조금씩 물린다

# 얼굴·손 색. 포스터마다 사람이 크게 들어가 이걸 빼지 않으면 다 살구색이 된다
SKIN_H = (0.02, 0.13)
SKIN_S = (0.15, 0.62)

# 자동으로 뽑은 색이 그 조의 상징색과 다른 곳은 손으로 집는다.
# 집은 값도 밝기·채도는 아래 fit() 으로 똑같이 맞춘다.
# 칸 번호는 기호 순 (0 = 기호 1번)
MANUAL = {
    # 기호 2번은 바탕이 희고 큰 '2' 와 제목이 연두색이다
    "incheon": {1: "#7ebe22"},
    # 기호 1번은 연두 바탕보다 큰 '1' 의 빨강이 그 조의 색.
    # 기호 2번은 아래 띠의 주황 (자동으로 뽑히는 값과 같아 손대지 않는다)
    "ulsan": {0: "#c40d21"},
    # 위쪽 큰 제목판의 남색. 자동으로는 아래 띠의 빨강이 뽑히는데
    # 빨강 쓰는 지역(대구·세종충남·강원)과 섞인다
    "busan": {0: "#162343"},
}


def panels(im, n):
    """후보조 수에 맞춰 포스터를 칸으로 나눈다. 둘이면 위가 기호 1번."""
    w = im.size[0]
    if n <= 1:
        return [im.crop((0, TOP, w, BOTTOM))]
    mid = (TOP + BOTTOM) // 2
    return [im.crop((0, TOP, w, mid - SEAM)), im.crop((0, mid + SEAM, w, BOTTOM))]


def dominant(img):
    img = img.convert("RGB")
    img.thumbnail((200, 200))
    bins = {}
    for r, g, b in img.getdata():
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s < 0.33 or v < 0.18 or v > 0.97:
            continue
        if SKIN_H[0] <= h <= SKIN_H[1] and SKIN_S[0] <= s <= SKIN_S[1]:
            continue
        bins.setdefault(int(h * 24) % 24, []).append((h, s, v))
    if not bins:
        return "#6b6f7a"   # 진한 색이 없으면 회색
    px = max(bins.values(), key=len)
    px.sort(key=lambda t: t[1])            # 채도순
    h = sorted(t[0] for t in px)[len(px) // 2]
    s = px[int(len(px) * 0.7)][1]
    v = sorted(t[2] for t in px)[len(px) // 2]
    return fit(h, s, v)


def from_hex(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return fit(*colorsys.rgb_to_hsv(r, g, b))


def fit(h, s, v):
    """막대로 썼을 때 밝은 배경에서도 어두운 배경에서도 보이게 밝기를 맞춘다."""
    s = min(max(s, 0.45), 0.92)
    # 노랑·연두는 원래 밝은 색이라 다른 색과 같은 천장을 씌우면 국방색이 된다.
    # 그 띠만 천장을 크게 올리고, 대신 막대에 가는 테두리를 둘러 밝은
    # 바탕에서도 가장자리가 보이게 한다 (regions.html 의 .rg-bar span)
    hi = 0.78 if 0.10 <= h <= 0.25 else 0.52
    for _ in range(40):
        r, g, b = colorsys.hsv_to_rgb(h, s, v)
        y = 0.2126 * r + 0.7152 * g + 0.0722 * b   # 눈에 보이는 밝기
        if y < 0.20:
            v = min(1.0, v + 0.02)
        elif y > hi:
            v = max(0.05, v - 0.02)
        else:
            break
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def main():
    sys.path.insert(0, HERE)
    counts = slate_counts()
    out = {}
    for rid, n in counts.items():
        path = os.path.join(POSTERS, rid + ".jpg")
        if not os.path.exists(path):
            print(f"  포스터 없음: {rid}")
            continue
        im = Image.open(path)
        hand = MANUAL.get(rid, {})
        out[rid] = [from_hex(hand[k]) if k in hand else dominant(p)
                    for k, p in enumerate(panels(im, n))]
        print(f"  {rid:<16} {n}조  {' '.join(out[rid])}")

    path = os.path.join(ROOT, "region-colors.js")
    open(path, "w", encoding="utf-8").write(
        "// 지역본부 포스터에서 뽑은 후보조 상징색.\n"
        "// tools/postercolor.py 가 만든 것이라 손으로 고치지 않는다.\n"
        "// 값은 득표율 순이 아니라 기호 순 (단독 후보조는 하나)\n"
        f"export const SLATE_COLORS = {json.dumps(out, ensure_ascii=False, indent=1)};\n")
    print(f"region-colors.js 에 {len(out)}곳 저장")

    if "--sheet" in sys.argv:
        sheet(counts, out)
    return 0


def slate_counts():
    """regions.js 에서 지역별 후보조 수를 읽는다. 대괄호를 세어 맞춘다."""
    import re
    src = open(os.path.join(ROOT, "regions.js"), encoding="utf-8").read()
    counts = {}
    for m in re.finditer(r'id:\s*"([a-z]+)"', src):
        k = src.find("slates:", m.end())
        if k < 0:
            continue
        i, depth, n = src.index("[", k), 0, 0
        for j in range(i, len(src)):
            c = src[j]
            if c == "[":
                depth += 1
                if depth == 2:
                    n += 1
            elif c == "]":
                depth -= 1
                if depth == 0:
                    break
        counts[m.group(1)] = n
    return counts


def sheet(counts, colors):
    """포스터 조각과 뽑은 색을 나란히 붙인 대조표. 눈으로 확인하는 용도."""
    from PIL import ImageDraw
    CW, CH, PAD, BAR = 200, 190, 12, 34
    cols = 5
    cells = [(rid, k, c) for rid, cs in colors.items() for k, c in enumerate(cs)]
    rows = -(-len(cells) // cols)
    out = Image.new("RGB", (cols * (CW + PAD) + PAD, rows * (CH + PAD) + PAD), "#ffffff")
    d = ImageDraw.Draw(out)
    for i, (rid, k, c) in enumerate(cells):
        im = Image.open(os.path.join(POSTERS, rid + ".jpg"))
        p = panels(im, counts[rid])[k]
        p = p.copy(); p.thumbnail((CW, CH - BAR))
        x = PAD + (i % cols) * (CW + PAD)
        y = PAD + (i // cols) * (CH + PAD)
        out.paste(Image.new("RGB", (CW, CH), c), (x, y))          # 뽑은 색을 통째로 바탕에
        out.paste(p, (x + (CW - p.size[0]) // 2, y + BAR))
        label = f"{rid} #{k + 1}  {c}"
        d.text((x + 6, y + 10), label, fill="#ffffff")
        d.text((x + 7, y + 11), label, fill="#000000")
    path = os.path.join(HERE, "..", "poster-colors-sheet.png")
    out.save(path)
    print("대조표:", os.path.abspath(path))


if __name__ == "__main__":
    sys.exit(main())
