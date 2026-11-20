// 민주노총 선관위 투표율 현황(list.kctu.org/ratio)이 쓰는 공개 JSON을 중계함.
// 원서버가 Access-Control-Allow-Origin 헤더를 두 번 보내서 브라우저가 거부하기 때문에,
// 서버에서 대신 받아 정리한 뒤 올바른 CORS 헤더를 붙여 돌려줌. 비밀값은 쓰지 않음.

const UPSTREAM = "https://list.kctu.org/api/home/polls-ratio-result";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};

type Row = { divisionName?: string | null; regionName?: string | null; votedCnt?: number; voterCnt?: number };

const rows = (list: Row[] | undefined) =>
  (list ?? []).map((r) => [r.divisionName ?? r.regionName ?? "", Number(r.votedCnt ?? 0), Number(r.voterCnt ?? 0)]);

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { ...CORS, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "public, max-age=60" },
  });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });

  try {
    const res = await fetch(UPSTREAM, {
      method: "POST",
      headers: { "Content-Type": "application/json; charset=utf-8" },
      body: "{}",
      signal: AbortSignal.timeout(15000),
    });
    if (!res.ok) return json({ error: `상위 서버 응답 ${res.status}` }, 502);

    const x = (await res.json())?.data;
    if (!x?.leftDivisionRatio) return json({ error: "상위 서버가 빈 응답을 보냈어요" }, 502);

    return json({
      baseTime: x.baseTime ?? null,
      totalRatio: x.totalRatio ?? null,
      division: rows(x.leftDivisionRatio).concat(rows(x.rightDivisionRatio)),
      region: rows(x.leftRegionRatio).concat(rows(x.rightRegionRatio)),
      fetchedAt: new Date().toISOString(),
    });
  } catch (e) {
    return json({ error: String((e as Error)?.message ?? e) }, 502);
  }
});
