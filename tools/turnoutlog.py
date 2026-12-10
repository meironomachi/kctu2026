#!/usr/bin/env python3
"""민주노총 선관위 투표율 현황을 일정 간격으로 받아 CSV 한 장에 쌓는다.

선관위 API(list.kctu.org)는 '지금 이 순간' 값만 주고 지나간 값은 돌려주지 않는다.
그래서 받는 족족 적어 두지 않으면 추이가 영영 사라진다. baseTime 이 같으면
같은 집계이므로 건너뛰고, 바뀐 것만 붙인다.
"""
import csv, json, os, sys, time, urllib.request

URL = "https://list.kctu.org/api/home/polls-ratio-result"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "turnout-log.csv")
HEAD = ["base_time", "fetched_at", "scope", "name", "voted", "voters", "total_ratio"]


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
                            d.get("totalRatio")])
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


if __name__ == "__main__":
    every = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    until = float(sys.argv[2]) if len(sys.argv) > 2 else time.time() + 3600
    while time.time() < until:
        try:
            got = once()
            if got:
                print(f"{got[0]}  {got[1]}  ({got[2]}줄)", flush=True)
        except Exception as e:                      # 한 번 실패해도 멈추지 않는다
            print(f"건너뜀: {e}", flush=True)
        time.sleep(every)
