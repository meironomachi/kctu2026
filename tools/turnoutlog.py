#!/usr/bin/env python3
"""민주노총 선관위 투표율 현황을 일정 간격으로 받아 CSV 한 장에 쌓는다.

선관위 API(list.kctu.org)는 '지금 이 순간' 값만 주고 지나간 값은 돌려주지 않는다.
그래서 받는 족족 적어 두지 않으면 추이가 영영 사라진다. baseTime 이 같으면
같은 집계이므로 건너뛰고, 바뀐 것만 붙인다.

src 칸은 어디서 온 값인지 적는다. "api" 는 여기서 받은 것, "shot" 은
화면 갈무리에 적힌 투표율에 선거인수를 곱해 되살린 것, "shot-part" 는
그렇게 되살렸으되 일부 조직만 있는 것이다.
"""
import csv, json, os, subprocess, sys, time, urllib.request

URL = "https://list.kctu.org/api/home/polls-ratio-result"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "turnout-log.csv")
HEAD = ["base_time", "fetched_at", "scope", "name", "voted", "voters", "total_ratio", "src"]


def fetch():
    req = urllib.request.Request(URL, data=b"{}",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]


def flatten(d, at):
    out = []
    for scope, keys in (("division", ("leftDivisionRatio", "rightDivisionRatio")),
                        ("region", ("leftRegionRatio", "rightRegionRatio"))):
        for k in keys:
            for r in d.get(k) or []:
                n = r.get("divisionName") or r.get("regionName")
                if not n:
                    continue
                out.append([d.get("baseTime"), at, scope, n,
                            int(r.get("votedCnt") or 0), int(r.get("voterCnt") or 0),
                            d.get("totalRatio"), "api"])
    return out


def seen():
    if not os.path.exists(OUT):
        return set()
    with open(OUT, encoding="utf-8") as f:
        return {row["base_time"] for row in csv.DictReader(f)}


def append(rows):
    new = not os.path.exists(OUT)
    with open(OUT, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(HEAD)
        w.writerows(rows)


def once(at=None):
    d = fetch()
    bt = d.get("baseTime")
    if bt in seen():
        return None
    rows = flatten(d, at or time.strftime("%Y-%m-%dT%H:%M:%S"))
    append(rows)
    return bt, d.get("totalRatio"), len(rows)


REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def publish(base_time):
    """새 집계만 저장소에 올린다. 올려야 쪽에 추이가 쌓인다."""
    def git(*a):
        return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True)
    who = git("log", "-1", "--format=%an <%ae>").stdout.strip()
    if git("diff", "--quiet", "--", "data/turnout-log.csv").returncode == 0:
        return "바뀐 것 없음"
    git("add", "--", "data/turnout-log.csv")
    r = git("commit", f"--author={who}", "-m", f"투표율 {base_time}")
    if r.returncode:
        return f"커밋 실패: {r.stderr.strip()[:80]}"
    git("pull", "--rebase", "--quiet")              # 내가 따로 커밋했을 수 있다
    r = git("push", "--quiet")
    return "올림" if r.returncode == 0 else f"푸시 실패: {r.stderr.strip()[:80]}"


def next_hour(offset=0):
    """다음 정각(+offset 초)까지 기다릴 시간."""
    now = time.time()
    return (3600 - (now + offset) % 3600) + offset


if __name__ == "__main__":
    # 첫 번째 값이 '0' 이면 정각마다, 그 밖에는 그 초마다.
    every = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    until = float(sys.argv[2]) if len(sys.argv) > 2 else time.time() + 3600
    while True:
        wait = next_hour() if every == 0 else every
        if time.time() + wait > until:
            break
        time.sleep(wait)
        got = None
        # 정각에 아직 안 올라왔을 수 있으니 1분 간격으로 세 번까지 더 본다
        for i in range(3 if every == 0 else 1):
            try:
                got = once()
            except Exception as e:                  # 한 번 실패해도 멈추지 않는다
                print(f"{time.strftime('%H:%M')} 건너뜀: {e}", flush=True)
            if got or i == 2:
                break
            time.sleep(60)
        if got:
            print(f"{time.strftime('%H:%M')}  {got[0]}  {got[1]}  ({got[2]}줄)  {publish(got[0])}", flush=True)
        else:
            print(f"{time.strftime('%H:%M')}  새 집계 없음", flush=True)
