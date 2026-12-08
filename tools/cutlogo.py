"""공보물에서 로고 글자만 떼어 흰 글씨 PNG 로 만든다.
흰 바탕이면 어두운 쪽을, 색 바탕이면 흰 쪽을 글자로 본다."""
import sys
import numpy as np
from PIL import Image

def cut(src, dst, box, dark_on_light, soft=70):
    im = Image.open(src).convert("RGB")
    W, H = im.size
    x0, y0, x1, y1 = (int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H))
    a = np.asarray(im.crop((x0, y0, x1, y1))).astype(float)
    lum = a @ [0.2126, 0.7152, 0.0722]
    if dark_on_light:                      # 흰 바탕 위 색 글씨
        bg = np.percentile(lum, 97)
        alpha = np.clip((bg - lum) / soft, 0, 1)
    else:                                  # 색 바탕 위 흰 글씨
        sat = a.max(2) - a.min(2)
        alpha = np.clip((lum - (np.percentile(lum, 40) + soft)) / soft, 0, 1)
        alpha *= np.clip(1 - sat / 90, 0, 1)
    ys, xs = np.nonzero(alpha > 0.35)
    alpha = alpha[ys.min():ys.max()+1, xs.min():xs.max()+1]
    out = np.zeros(alpha.shape + (4,), np.uint8)
    out[..., :3] = 255
    out[..., 3] = (alpha * 255).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(dst)
    print(dst, alpha.shape[1], "x", alpha.shape[0])

if __name__ == "__main__":
    s, d, *rest = sys.argv[1:]
    box = tuple(float(v) for v in rest[:4])
    cut(s, d, box, rest[4] == "dark")
