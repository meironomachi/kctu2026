"""줄로 쌓인 로고(SVG path 하나)를 줄 단위로 갈라 가로로 다시 놓는다.
글씨가 기울어 있어 y 만으로는 줄이 안 갈린다. 글자 중심에 직선을 맞춰
기울기를 뺀 뒤(y' = y - m·x) 그 값으로 줄을 가른다."""
import re, sys, os

NUM = re.compile(r"-?\d*\.?\d+")

def subpaths(d):
    out, i = [], 0
    while True:
        j = d.find("M", i + 1)
        out.append(d[i:j] if j > 0 else d[i:])
        if j < 0: return [p for p in out if p.strip()]
        i = j

def bbox(sp):
    v = [float(x) for x in NUM.findall(sp)]
    xs, ys = v[0::2], v[1::2]
    return min(xs), min(ys), max(xs), max(ys)

def split_lines(sps, nlines):
    bs = [bbox(s) for s in sps]
    cx = [(b[0] + b[2]) / 2 for b in bs]
    cy = [(b[1] + b[3]) / 2 for b in bs]
    n = len(sps)
    mx, my = sum(cx) / n, sum(cy) / n
    den = sum((x - mx) ** 2 for x in cx) or 1
    m = sum((cx[i] - mx) * (cy[i] - my) for i in range(n)) / den   # 글씨 기울기
    key = [cy[i] - m * cx[i] for i in range(n)]
    order = sorted(range(n), key=lambda i: key[i])
    gaps = sorted(((key[order[i + 1]] - key[order[i]], i) for i in range(n - 1)), reverse=True)
    cuts = sorted(i for _, i in gaps[:nlines - 1])
    groups, start = [], 0
    for c in cuts + [n - 1]:
        groups.append(order[start:c + 1]); start = c + 1
    # 가장 큰 틈으로 가른 뒤, 조각마다 가까운 줄로 다시 붙인다.
    # 획이 떨어져 나온 글자(ㅊ 같은)가 엉뚱한 줄에 들어가는 걸 막는다
    for _ in range(6):
        cen = [sum(key[i] for i in g) / len(g) for g in groups if g]
        groups = [[] for _ in cen]
        for i in range(n):
            groups[min(range(len(cen)), key=lambda k: abs(key[i] - cen[k]))].append(i)
    lines = []
    for idx in groups:
        if not idx: continue
        xs = [bs[i][0] for i in idx] + [bs[i][2] for i in idx]
        ys = [bs[i][1] for i in idx] + [bs[i][3] for i in idx]
        lines.append({"x0": min(xs), "x1": max(xs), "y0": min(ys), "y1": max(ys),
                      "sp": [sps[i] for i in idx], "k": sum(key[i] for i in idx) / len(idx)})
    return sorted(lines, key=lambda l: l["k"])

def main(src, dst, nlines, gapf=0.06, baseline=0.5):
    svg = open(src, encoding="utf-8").read()
    d = re.search(r'\sd="([^"]+)"', svg).group(1)
    ls = split_lines(subpaths(d), nlines)
    H = max(l["y1"] - l["y0"] for l in ls)
    gap = H * gapf
    x, parts = 0.0, []
    for l in ls:
        dy = (H - (l["y1"] - l["y0"])) * baseline - l["y0"]
        parts.append(f'<g transform="translate({x - l["x0"]:.1f},{dy:.1f})">'
                     f'<path fill="#fff" fill-rule="evenodd" d="{"".join(l["sp"])}"/></g>')
        x += (l["x1"] - l["x0"]) + gap
    W = x - gap
    open(dst, "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}">'
        + "".join(parts) + "</svg>\n")
    print(f"{os.path.basename(dst)}  줄 {len(ls)} → {W:.0f}x{H:.0f}",
          [f'{l["x1"]-l["x0"]:.0f}x{l["y1"]-l["y0"]:.0f}' for l in ls])

if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], int(a[2]), float(a[3]) if len(a) > 3 else 0.06)
