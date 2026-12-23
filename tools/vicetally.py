# -*- coding: utf-8 -*-
"""부위원장 선거 집계록 -> vice.html 막대 HTML.

집계록 숫자를 손으로 HTML 에 옮겨 적다 틀리는 일을 막으려고 둔다.
집계록에 적힌 득표율을 투표자 수로 다시 계산해 맞는지 먼저 확인하고,
맞을 때만 HTML 을 내놓는다. 어긋나면 어느 줄인지 알리고 멈춘다.

쓰는 법 — 아래 JEOK/TU/SLATES 를 그날 집계록대로 고치고:
    python3 -I tools/vicetally.py            # 검산만
    python3 -I tools/vicetally.py --html     # 검산 통과하면 HTML 까지

1차(12.23)와 2차(12.24)는 투표 방식이 다르다.
  1차: 여럿 가운데 고르는 투표.   MODE = "pick"
  2차: 후보마다 찬성·반대를 묻는 투표. MODE = "yesno" 로 두고 득표 자리에 찬성표를 적는다.
둘 다 당선선은 '그날 투표자 수의 과반' 이라 셈은 같다.
"""
import sys

MODE = "pick"          # "pick"(1차) 또는 "yesno"(2차)
JEOK = 1865            # 재적 선거인수
TU   = 1589            # 총 투표자 수
# (이름, 득표(2차면 찬성표), 집계록에 적힌 득표율, 집계록 순위, 소속)
SLATES = [
    ("여성할당명부", 3, [
        ("엄미야", 818, 51.48, 1, "금속노조 경기지부"),
        ("전경현", 781, 49.15, 2, "사무금융노조 KB손보CNS지부"),
        ("안명자", 776, 48.84, 3, "공공운수노조 전국교육공무직본부"),
        ("이미선", 757, 47.64, 4, "서비스연맹 전국학교비정규직노동조합"),
        ("김은형", 741, 46.63, 5, "금속노조 경남지부"),
    ]),
    ("일반명부", 5, [
        ("박정훈", 977, 61.49, 1, "공공운수노조 라이더유니온지부"),
        ("진기영", 891, 56.07, 2, "공공운수노조 전국건설엔지니어링지부"),
        ("김호정", 799, 50.28, 3, "사무금융노조"),
        ("이양수", 791, 49.78, 4, "금속노조 기아자동차지부 화성지회"),
        ("전호일", 790, 49.72, 5, "공무원노조 법원본부 수원지부"),
        ("김태훈", 710, 44.68, 6, "공공운수노조 국민연금지부"),
    ]),
]

esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def check(line):
    """집계록의 득표율이 투표자 수와 맞는지 본다. 어긋난 줄을 돌려준다."""
    bad = []
    for _, _, cands in SLATES:
        for name, v, pct, _, _ in cands:
            calc = v / TU * 100
            if abs(calc - pct) >= 0.005:
                bad.append(f"{name}: 집계록 {pct:.2f}% / 계산 {calc:.2f}% ({v}/{TU})")
    return bad


def report(line):
    quorum = JEOK // 2 + 1
    print(f"투표 {TU:,}/{JEOK:,} = {TU/JEOK*100:.2f}%   재적 과반 {quorum:,}명 → "
          f"{'충족' if TU >= quorum else '★미달 — 당선자 없음★'}")
    print(f"당선선(투표자 과반) = {line:,}표\n")
    for title, seats, cands in SLATES:
        won = [c for c in cands if c[1] >= line]
        rest = sorted((c for c in cands if c[1] < line), key=lambda c: -c[1])
        left = seats - len(won)
        for name, v, pct, rk, _ in cands:
            gap = v - line
            print(f"  {title[:4]:5} {rk} {name:4} {v:5,}표 {pct:6.2f}%  "
                  f"당선선 {gap:+5d}표 {'당선' if gap >= 0 else ''}")
        print(f"  → {seats}명 선출 · 당선 {len(won)}명 · 남은 자리 {left}"
              + (f" · 득표순 다음: {', '.join(c[0] for c in rest[:left])}" if left > 0 else "")
              + "\n")


def html(line):
    out = []
    word = "찬성" if MODE == "yesno" else "표"
    for title, seats, cands in SLATES:
        won = [c for c in cands if c[1] >= line]
        left = seats - len(won)
        nxt = {c[0] for c in sorted((c for c in cands if c[1] < line), key=lambda c: -c[1])[:left]}
        out.append(f'''  <div class="rs">
    <div class="rs-h"><h3>{title}</h3>
      <span><em>{seats}명</em> 선출 · 확정 <em>{len(won)}명</em> · 남은 자리 <em>{left}</em></span></div>
    <ol class="rbars">''')
        for name, v, pct, rk, org in cands:
            win = v >= line
            tag = ('<span class="rtag w">당선</span>' if win
                   else '<span class="rtag n">2차 대상</span>' if name in nxt else "")
            out.append(f'''      <li class="{'win' if win else ''}">
        <div class="rtop"><span class="rk">{rk}</span><span class="rnm">{esc(name)}</span>
          <span class="rorg">{esc(org)}</span>{tag}</div>
        <div class="rbar" role="img" aria-label="{esc(name)} {v}{word}, 투표자의 {pct:.2f}퍼센트. 당선선은 50퍼센트인 {line}표."><i style="--w:{pct:.2f}"></i></div>
        <div class="rfoot"><b>{v:,}{word}</b> <span>{pct:.2f}%</span> <span class="gap {'up' if win else 'dn'}">당선선 {v-line:+d}표</span></div>
      </li>''')
        out.append('    </ol>\n  </div>')
    return "\n".join(out)


if __name__ == "__main__":
    line = TU // 2 + 1
    bad = check(line)
    if bad:
        print("★ 집계록과 어긋납니다. 숫자를 다시 보세요:", file=sys.stderr)
        for b in bad:
            print("   " + b, file=sys.stderr)
        sys.exit(1)
    print(f"검산: 집계록 득표율 {sum(len(c) for _,_,c in SLATES)}개 모두 투표자 {TU:,}명 기준과 일치\n")
    report(line)
    if "--html" in sys.argv:
        print("--- vice.html 의 .rbars 자리에 넣을 것 ---")
        print(html(line))
