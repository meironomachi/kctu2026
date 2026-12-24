# -*- coding: utf-8 -*-
"""부위원장 선거 집계록 -> vice.html 막대 HTML.

집계록 숫자를 손으로 HTML 에 옮겨 적다 틀리는 일을 막으려고 둔다.
집계록에 적힌 득표율을 투표자 수로 다시 계산해 맞는지 먼저 확인하고,
맞을 때만 HTML 을 내놓는다. 어긋나면 어느 줄인지 알리고 멈춘다.

쓰는 법 — 아래 ROUNDS 에 그날 집계록을 적고:
    python3 -I tools/vicetally.py 2          # 2차 검산만 (차수를 안 적으면 마지막 차수)
    python3 -I tools/vicetally.py 2 --html   # 검산 통과하면 HTML 까지
    python3 -I tools/vicetally.py 1          # 1차 기록도 그대로 다시 볼 수 있다

1차(12.23)와 2차(12.24)는 투표 방식이 다르다.
  1차: 여럿 가운데 고르는 투표.   MODE = "pick"
  2차: 후보마다 찬성·반대를 묻는 투표. MODE = "yesno" 로 두고 득표 자리에 찬성표를 적는다.
둘 다 당선선은 '그날 투표자 수의 과반' 이라 셈은 같다.
"""
import sys

# 차수 -> {mode, jeok 재적 선거인수, tu 총 투표자 수, slates}
# slates: (명부 이름, 뽑을 자리, [(이름, 득표(2차면 찬성표), 집계록 득표율, 기호, 소속)])
# 기호는 12월 24일 중앙선관위 '투표 결과 공고' 에 적힌 번호. 줄 차례는 득표가 많은 순이다
ROUNDS = {}

ROUNDS[1] = dict(mode="pick", jeok=1865, tu=1589, slates=[
    ("여성할당명부", 3, [
        ("엄미야", 818, 51.48, 3, "금속노조 경기지부"),
        ("전경현", 781, 49.15, 5, "사무금융노조 KB손보CNS지부"),
        ("안명자", 776, 48.84, 4, "공공운수노조 전국교육공무직본부"),
        ("이미선", 757, 47.64, 2, "서비스연맹 전국학교비정규직노동조합"),
        ("김은형", 741, 46.63, 1, "금속노조 경남지부"),
    ]),
    ("일반명부", 5, [
        ("박정훈", 977, 61.49, 2, "공공운수노조 라이더유니온지부"),
        ("진기영", 891, 56.07, 5, "공공운수노조 전국건설엔지니어링지부"),
        ("김호정", 799, 50.28, 3, "사무금융노조"),
        ("이양수", 791, 49.78, 4, "금속노조 기아자동차지부 화성지회"),
        ("전호일", 790, 49.72, 1, "공무원노조 법원본부 수원지부"),
        ("김태훈", 710, 44.68, 6, "공공운수노조 국민연금지부"),
    ]),
])

# 2차는 1차에서 안 찬 자리만 다시 묻는 찬반투표
ROUNDS[2] = dict(mode="yesno", jeok=1865, tu=1538, slates=[
    ("여성할당명부", 2, [
        ("안명자", 990, 64.37, 4, "공공운수노조 전국교육공무직본부"),
        ("전경현", 975, 63.39, 5, "사무금융노조 KB손보CNS지부"),
    ]),
    ("일반명부", 2, [
        ("전호일", 903, 58.71, 1, "공무원노조 법원본부 수원지부"),
        ("이양수", 913, 59.36, 4, "금속노조 기아자동차지부 화성지회"),
    ]),
])

esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def check(r):
    """집계록의 득표율이 투표자 수와 맞는지 본다. 어긋난 줄을 돌려준다."""
    bad = []
    for _, _, cands in r["slates"]:
        for name, v, pct, _, _ in cands:
            calc = v / r["tu"] * 100
            if abs(calc - pct) >= 0.005:
                bad.append(f"{name}: 집계록 {pct:.2f}% / 계산 {calc:.2f}% ({v}/{r['tu']})")
    return bad


def report(r, line):
    jeok, tu = r["jeok"], r["tu"]
    quorum = jeok // 2 + 1
    print(f"투표 {tu:,}/{jeok:,} = {tu/jeok*100:.2f}%   재적 과반 {quorum:,}명 → "
          f"{'충족' if tu >= quorum else '★미달 — 당선자 없음★'}")
    print(f"당선선(투표자 과반) = {line:,}표\n")
    for title, seats, cands in r["slates"]:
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


def html(r, line):
    out = []
    # 2차는 찬반투표라 '990표' 가 아니라 '찬성 990표' 라고 적어야 뜻이 통한다
    votes = (lambda v: f"찬성 {v:,}표") if r["mode"] == "yesno" else (lambda v: f"{v:,}표")
    nextword = "2차 대상" if r["mode"] == "pick" else "부결"
    for title, seats, cands in r["slates"]:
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
                   else f'<span class="rtag n">{nextword}</span>' if name in nxt else "")
            out.append(f'''      <li class="{'win' if win else ''}">
        <div class="rtop"><span class="rk">{rk}</span><span class="rnm">{esc(name)}</span>
          <span class="rorg">{esc(org)}</span>{tag}</div>
        <div class="rbar" role="img" aria-label="{esc(name)} {votes(v)}, 투표자의 {pct:.2f}퍼센트. 당선선은 50퍼센트인 {line}표."><i style="--w:{pct:.2f}"></i></div>
        <div class="rfoot"><b>{votes(v)}</b> <span>{pct:.2f}%</span> <span class="gap {'up' if win else 'dn'}">당선선 {v-line:+d}표</span></div>
      </li>''')
        out.append('    </ol>\n  </div>')
    return "\n".join(out)


def table():
    """1차·2차를 한 표로. 12.24. 중앙선관위 '투표 결과 공고' 와 같은 차례(기호 순)."""
    r1, r2 = ROUNDS[1], ROUNDS[2]
    line1, line2 = r1["tu"] // 2 + 1, r2["tu"] // 2 + 1
    seats = dict((t, n) for t, n, _ in r1["slates"])
    out = [f'''<table class="vt">
  <caption>민주노총 12기 부위원장 선거 투표 결과 — 재적 {r1['jeok']:,}명</caption>
  <thead><tr>
    <th scope="col" class="vt-no">기호</th><th scope="col">이름</th>
    <th scope="col" class="vt-r">1차 투표 <small>{r1['tu']:,}명 · {r1['tu']/r1['jeok']*100:.2f}%</small></th>
    <th scope="col" class="vt-r">2차 투표 <small>{r2['tu']:,}명 · {r2['tu']/r2['jeok']*100:.2f}%</small></th>
  </tr></thead>''']
    for title, _, cands in r1["slates"]:
        two = {c[0]: c for _, _, cs in r2["slates"] for c in cs}
        rows = sorted(cands, key=lambda c: c[3])          # 공고와 같이 기호 순
        out.append(f'''  <tbody>
    <tr class="vt-grp"><th scope="colgroup" colspan="4">{esc(title)}
      <span>{seats[title]}명 선출</span></th></tr>''')
        for name, v1, p1, no, org in rows:
            c2 = two.get(name)
            won = v1 >= line1 or (c2 and c2[1] >= line2)
            where = "1차 당선" if v1 >= line1 else "2차 당선" if won else ""
            cell2 = (f'<b>{c2[1]:,}</b> <span class="vt-p">{c2[2]:.2f}%</span>' if c2
                     else '<span class="vt-x" aria-label="해당 없음">—</span>')
            out.append(f'''    <tr class="{'win' if won else 'out'}">
      <td class="vt-no"><span class="vt-chip c{no}">{no}</span></td>
      <td class="vt-nm"><b>{esc(name)}</b>{f'<span class="vt-won">{where}</span>' if won else ''}
        <span class="vt-org">{esc(org)}</span></td>
      <td class="vt-r"><b>{v1:,}</b> <span class="vt-p">{p1:.2f}%</span></td>
      <td class="vt-r">{cell2}</td>
    </tr>''')
        out.append("  </tbody>")
    out.append(f'''  <tfoot><tr><td colspan="4">1차 당선선 {line1:,}표 · 2차 당선선 {line2:,}표
    (그날 투표한 사람 수의 과반). 2차 칸의 &mdash; 는 그 차수에 투표 대상이 아니었다는 뜻입니다.</td></tr></tfoot>
</table>''')
    return "\n".join(out)


if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:] if a.isdigit()]
    n = nums[0] if nums else max(ROUNDS)
    if n not in ROUNDS:
        sys.exit(f"{n}차 집계록이 아직 없습니다. 있는 차수: {', '.join(map(str, sorted(ROUNDS)))}")
    r = ROUNDS[n]
    line = r["tu"] // 2 + 1
    bad = check(r)
    if bad:
        print(f"★ {n}차 집계록과 어긋납니다. 숫자를 다시 보세요:", file=sys.stderr)
        for b in bad:
            print("   " + b, file=sys.stderr)
        sys.exit(1)
    print(f"[{n}차] 검산: 집계록 득표율 {sum(len(c) for _,_,c in r['slates'])}개 모두 투표자 {r['tu']:,}명 기준과 일치\n")
    report(r, line)
    if "--html" in sys.argv:
        print("--- vice.html 의 .rbars 자리에 넣을 것 ---")
        print(html(r, line))
    if "--table" in sys.argv:
        print("--- 1차·2차 한 표 ---")
        print(table())
