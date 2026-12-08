"""공보물에서 로고만 떼어 낸다. 지울 자리를 직접 찍어 장식·사람을 뺀다."""
import numpy as np
from PIL import Image

def grab(src, dst, box, erase=(), mode="light_bg", lo=40, hi=95, lo2=212):
    im = Image.open(src).convert("RGB"); W, H = im.size
    a = np.asarray(im).astype(float)
    x0, y0, x1, y1 = [int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)]
    if mode == "light_bg":                       # 흰 바탕 위 색 글씨 → 흰 글씨로
        lum = a @ [.2126, .7152, .0722]
        al = np.clip((lo2 - lum) / 42, 0, 1)
        col = np.full_like(a, 255.0)
    else:                                        # 색 바탕 위 글씨 → 색 그대로
        bg = np.array([np.percentile(a[y0:y1, x0:x1, k], 60) for k in range(3)])
        dist = np.sqrt(((a - bg) ** 2).sum(2))
        al = np.clip((dist - lo) / (hi - lo), 0, 1)
        col = a
    for ex0, ey0, ex1, ey1 in erase:             # 지울 자리 (가로/세로 비율)
        al[int(ey0*H):int(ey1*H), int(ex0*W):int(ex1*W)] = 0
    keep = np.zeros(al.shape, bool); keep[y0:y1, x0:x1] = True
    al = np.where(keep, al, 0)
    ys, xs = np.nonzero(al > .45)
    sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1))
    al, col = al[sl], col[sl]
    o = np.zeros(al.shape + (4,), np.uint8)
    o[..., :3] = col.round().astype(np.uint8); o[..., 3] = (al*255).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(dst)
    print(dst, al.shape[1], "x", al.shape[0])
