"""인물 사진의 흰 배경을 단색으로 바꾼다.

흰 옷까지 같이 지워지지 않도록, 흰색은 전부 지우는 게 아니라
가장자리에서 흘려 넣어(flood fill) 바깥과 이어진 흰 부분만 배경으로 본다.
머리카락 가장자리는 흰색에서 먼 정도로 반투명하게 두어 테두리가 튀지 않게 한다.

    python3 tools/bgcolor.py img/team1.jpg '#e3001b' [내보낼 파일]
"""
import sys
import numpy as np
from PIL import Image

NEAR = 100     # 이 거리 안이면 '흰 바탕 후보'
LO, HI = 25, 95   # 반투명 구간: 흰색에서 이만큼 멀어지면 완전히 인물


def fill_from_edges(mask, edges="tlr"):
    """가장자리에서 시작해 mask 안으로만 번져 나간다."""
    seed = np.zeros_like(mask)
    if "t" in edges: seed[0] = mask[0]
    if "b" in edges: seed[-1] = mask[-1]
    if "l" in edges: seed[:, 0] = mask[:, 0]
    if "r" in edges: seed[:, -1] = mask[:, -1]
    while True:
        grown = seed.copy()
        grown[1:] |= seed[:-1]; grown[:-1] |= seed[1:]
        grown[:, 1:] |= seed[:, :-1]; grown[:, :-1] |= seed[:, 1:]
        grown &= mask
        if grown.sum() == seed.sum():
            return seed
        seed = grown


def main(src, color, dst=None):
    dst = dst or src
    rgb = tuple(int(color.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(float)
    d = np.sqrt(((a - 255.0) ** 2).sum(2))
    bg = fill_from_edges(d < NEAR)
    alpha = np.where(bg, np.clip((d - LO) / (HI - LO), 0, 1), 1.0)[..., None]
    out = a * alpha + np.array(rgb, float) * (1 - alpha)
    Image.fromarray(out.round().astype(np.uint8)).save(dst, quality=92, subsampling=0)
    print(f"{dst}  배경으로 본 넓이 {bg.mean()*100:.0f}%  색 {color}")


if __name__ == "__main__":
    main(*sys.argv[1:])
