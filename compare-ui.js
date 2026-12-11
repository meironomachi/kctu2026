/* 1차·결선 산별 비교 — data/union-compare.json 과 같은 자료. 숫자는 손으로 적지 않고
   선관위 공고를 옮긴 뒤 계산한 것이다. 쪽(compare.html)의 그림과 표를 모두 이걸로 그린다. */
const CMP = {"first":{"date":"2026-11-28","eligible":975279,"voted":629822,"valid":597682,"invalid":32140,"votes":{"1":199449,"2":227901,"3":90573,"4":79759}},"runoff":{"date":"2026-12-10","eligible":972109,"voted":505514,"valid":491696,"invalid":13818,"votes":{"1":232931,"2":258765}},"estimate":{"method":"산별 23곳 최소제곱 (조직별 복귀율로 1차 득표를 할인한 뒤 적합)","transfer_to_1":{"from_3":0.379,"from_4":0.726},"breakeven_uniform":0.627,"actual_uniform":0.533,"turnout_skew_effect_pp":-1.43,"live_note":"live2 = 12월 10일 18시 29분 선관위 실시간 집계의 마지막 값. v2(최종 공고)와의 차이는 마감 뒤 합산된 현장투표분이다.","uncertainty":{"method":"조직 단위 부트스트랩 10,000회 + 복귀율 가정 민감도","ci90_from_3":[0.148,0.562],"ci90_from_4":[0.515,0.891],"corr_c3_c4":0.775,"p_from4_gt_from3":0.999,"sensitivity_rho":{"0.95":[0.398,0.827],"1.00":[0.379,0.726],"1.05":[0.36,0.625]},"caveat":"산별 덩어리 수치로 낸 생태학적 추정이다. 조직 평균이 그 안의 사업장·개인을 말해 주지 않는다. 4번이 강했던 사업장에서 2번이 이긴 사례가 현장에서 전해지며, 그런 경우가 흔했다면 4번 이전율은 여기 적은 값보다 훨씬 낮다. 합계 흡수율 53.3%와 문턱 62.7%는 쪼개는 방식과 무관해 흔들리지 않는다."}},"unions":[{"name":"공공운수노조","e1":219685,"v1":141410,"val1":134941,"inv1":6469,"c1":62064,"c2":36823,"c3":12252,"c4":23802,"e2":219009,"v2":122620,"val2":119132,"inv2":3488,"r1":72869,"r2":46263,"live2":115870},{"name":"금속노조","e1":181797,"v1":114251,"val1":109488,"inv1":4763,"c1":35137,"c2":38696,"c3":17079,"c4":18576,"e2":181735,"v2":96820,"val2":93988,"inv2":2832,"r1":47551,"r2":46437,"live2":81640},{"name":"공무원노조","e1":113864,"v1":76526,"val1":72552,"inv1":3974,"c1":26398,"c2":28036,"c3":13289,"c4":4829,"e2":113649,"v2":48263,"val2":46629,"inv2":1634,"r1":19799,"r2":26830,"live2":46885},{"name":"서비스연맹","e1":88371,"v1":69619,"val1":68210,"inv1":1409,"c1":10209,"c2":42967,"c3":12660,"c4":2374,"e2":87741,"v2":66148,"val2":65467,"inv2":681,"r1":16434,"r2":49033,"live2":65753},{"name":"보건의료노조","e1":86084,"v1":54170,"val1":49191,"inv1":4979,"c1":13710,"c2":17020,"c3":7956,"c4":10505,"e2":85825,"v2":43859,"val2":42189,"inv2":1670,"r1":18053,"r2":24136,"live2":42511},{"name":"건설산업연맹","e1":67099,"v1":40643,"val1":39330,"inv1":1313,"c1":13257,"c2":16110,"c3":5765,"c4":4198,"e2":66791,"v2":33914,"val2":33113,"inv2":801,"r1":15479,"r2":17634,"live2":33596},{"name":"사무금융노조","e1":58131,"v1":33747,"val1":31433,"inv1":2314,"c1":10355,"c2":15239,"c3":3189,"c4":2650,"e2":57982,"v2":24972,"val2":24179,"inv2":793,"r1":10004,"r2":14175,"live2":24258},{"name":"화섬식품노조","e1":49474,"v1":25704,"val1":22952,"inv1":2752,"c1":7526,"c2":5973,"c3":3734,"c4":5719,"e2":48897,"v2":16997,"val2":16338,"inv2":659,"r1":9206,"r2":7132,"live2":16084},{"name":"민주일반연맹","e1":39141,"v1":29602,"val1":28923,"inv1":679,"c1":7187,"c2":12018,"c3":7162,"c4":2556,"e2":38972,"v2":24433,"val2":24041,"inv2":392,"r1":11132,"r2":12909,"live2":24150},{"name":"전교조","e1":38014,"v1":27325,"val1":25505,"inv1":1820,"c1":8620,"c2":9854,"c3":4895,"c4":2136,"e2":37904,"v2":15094,"val2":14629,"inv2":465,"r1":6568,"r2":8061,"live2":14745},{"name":"언론노조","e1":14612,"v1":5945,"val1":5018,"inv1":927,"c1":1525,"c2":1688,"c3":994,"c4":811,"e2":14612,"v2":3316,"val2":3184,"inv2":132,"r1":1616,"r2":1568,"live2":3198},{"name":"대학노조","e1":6755,"v1":4262,"val1":4025,"inv1":237,"c1":1375,"c2":1656,"c3":573,"c4":421,"e2":6743,"v2":4152,"val2":4057,"inv2":95,"r1":1818,"r2":2239,"live2":4085},{"name":"정보경제연맹","e1":3541,"v1":2334,"val1":2185,"inv1":149,"c1":541,"c2":975,"c3":202,"c4":467,"e2":3541,"v2":1766,"val2":1720,"inv2":46,"r1":597,"r2":1123,"live2":1732},{"name":"민주여성노조","e1":2070,"v1":1111,"val1":1014,"inv1":97,"c1":571,"c2":154,"c3":80,"c4":209,"e2":2070,"v2":911,"val2":852,"inv2":59,"r1":577,"r2":275,"live2":876},{"name":"전남본부직가입","e1":2058,"v1":832,"val1":725,"inv1":107,"c1":188,"c2":207,"c3":238,"c4":92,"e2":2057,"v2":571,"val2":531,"inv2":40,"r1":254,"r2":277},{"name":"비정규교수노조","e1":1721,"v1":879,"val1":799,"inv1":80,"c1":283,"c2":177,"c3":226,"c4":113,"e2":1720,"v2":641,"val2":628,"inv2":13,"r1":301,"r2":327,"live2":631},{"name":"교수노조","e1":1192,"v1":615,"val1":587,"inv1":28,"c1":300,"c2":148,"c3":80,"c4":59,"e2":1191,"v2":507,"val2":499,"inv2":8,"r1":352,"r2":147,"live2":502},{"name":"서울본부직가입","e1":768,"v1":343,"val1":328,"inv1":15,"c1":75,"c2":46,"c3":23,"c4":184,"e2":768,"v2":164,"val2":161,"inv2":3,"r1":114,"r2":47},{"name":"광주본부직가입","e1":719,"v1":430,"val1":407,"inv1":23,"c1":98,"c2":90,"c3":174,"c4":45,"e2":719,"v2":315,"val2":308,"inv2":7,"r1":171,"r2":137},{"name":"대구본부직가입","e1":64,"v1":17,"val1":17,"inv1":0,"c1":8,"c2":2,"c3":2,"c4":5,"e2":64,"v2":13,"val2":13,"inv2":0,"r1":11,"r2":2},{"name":"강원본부직가입","e1":63,"v1":28,"val1":25,"inv1":3,"c1":7,"c2":18,"c3":0,"c4":0,"e2":63,"v2":8,"val2":8,"inv2":0,"r1":2,"r2":6},{"name":"세종충남본부직가입","e1":31,"v1":21,"val1":21,"inv1":0,"c1":14,"c2":3,"c3":0,"c4":4,"e2":31,"v2":22,"val2":22,"inv2":0,"r1":17,"r2":5},{"name":"제주본부직가입","e1":25,"v1":8,"val1":6,"inv1":2,"c1":1,"c2":1,"c3":0,"c4":4,"e2":25,"v2":8,"val2":8,"inv2":0,"r1":6,"r2":2}]};

const num = (n) => n.toLocaleString("ko-KR");
const pc = (n, d = 2) => n.toFixed(d) + "%";
const el = (h) => document.createRange().createContextualFragment(h);
const F = CMP.first, R = CMP.runoff, E = CMP.estimate;

/* ── 발견 1: 100% 띠 세 줄 ── */
(() => {
  const box = document.getElementById("band");
  if (!box) return;
  const f = F.votes, two = f["1"] + f["2"];
  const row = (label, parts, foot) => `<div class="band-row"><span>${label}</span>
    <div class="band-bar">${parts.map(([n, v, lab]) =>
      `<i data-n="${n}" style="flex:${v}">${lab}</i>`).join("")}</div>
    <p class="band-foot">${foot}</p></div>`;
  box.append(el(
    row("1차 투표 — 네 후보조", [
      ["1", f["1"], pc(f["1"] / F.valid * 100)],
      ["2", f["2"], pc(f["2"] / F.valid * 100)],
      ["3", f["3"], pc(f["3"] / F.valid * 100)],
      ["4", f["4"], pc(f["4"] / F.valid * 100)],
    ], `유효표 ${num(F.valid)}표 · 왼쪽부터 기호 1·2·3·4번`) +
    row("1차에서 1·2번만 떼어 100으로", [
      ["1", f["1"], pc(f["1"] / two * 100)],
      ["2", f["2"], pc(f["2"] / two * 100)],
    ], `3·4번을 지운 가상의 양자 대결`) +
    row("결선 투표 — 실제 결과", [
      ["1", R.votes["1"], pc(R.votes["1"] / R.valid * 100)],
      ["2", R.votes["2"], pc(R.votes["2"] / R.valid * 100)],
    ], `유효표 ${num(R.valid)}표 · 가상의 양자 대결과 <b>${
      (R.votes["1"] / R.valid * 100 - f["1"] / two * 100).toFixed(2)}%p</b> 차이`)
  ));
})();

/* ── 발견 2: 이전율 두 칸 + 역전 문턱 ── */
(() => {
  const box = document.getElementById("flow");
  if (!box) return;
  const t = E.transfer_to_1;
  const item = (n, name, votes, rate) => {
    const a = Math.round(rate * 100), b = 100 - a;
    return `<div class="flow-item">
      <p class="flow-head"><b>기호 ${n}번 ${name}</b><span>1차 ${num(votes)}표 · 유효표의 ${
        pc(votes / F.valid * 100)}</span></p>
      <div class="flow-bar"><i class="to1" style="flex:${a}">1번으로 ${a}%</i><i class="to2" style="flex:${b}">2번으로 ${b}%</i></div>
      <p class="flow-note">${num(Math.round(votes * rate))}표가 1번, ${
        num(Math.round(votes * (1 - rate)))}표가 2번으로 간 셈입니다.</p></div>`;
  };
  box.append(el(
    item(4, "최준식", F.votes["4"], t.from_4) +
    item(3, "김민영", F.votes["3"], t.from_3)
  ));
})();

(() => {
  const box = document.getElementById("gauge");
  if (!box) return;
  const a = E.actual_uniform * 100, b = E.breakeven_uniform * 100;
  box.append(el(`
    <div class="gauge-track"><i style="width:${a}%"></i>
      <span class="gauge-mark" style="left:${b}%"></span></div>
    <p class="gauge-legend">
      <span><s class="a"></s>1번이 실제로 가져간 3·4번 표 <b>${pc(a, 1)}</b></span>
      <span><s class="b"></s>동률이 되려면 필요했던 몫 <b>${pc(b, 1)}</b></span>
    </p>
    <p class="flow-note">3·4번 표 ${num(F.votes["3"] + F.votes["4"])}표 가운데 1번이 <b>${
      pc(b, 1)}</b> 넘게 가져왔어야 뒤집혔습니다. 4번 표만으로는 넘겼지만(${
      pc(E.transfer_to_1.from_4 * 100, 1)}), 더 많았던 3번 표에서 ${
      pc(E.transfer_to_1.from_3 * 100, 1)}에 그쳐 문턱 아래로 내려왔습니다.</p>`));
})();

/* ── 발견 3: 복귀율 막대 (선거인 3천 명 이상 조직) ── */
(() => {
  const box = document.getElementById("ret");
  if (!box) return;
  const rows = CMP.unions.filter((u) => u.e2 >= 3000)
    .map((u) => ({ ...u, ret: u.v2 / u.v1 * 100 }))
    .sort((a, b) => b.ret - a.ret);
  const max = 100;
  const short = (s) => s.replace(/(노조|연맹)$/, "");
  box.append(el(rows.map((u) => `<div class="ret-row">
      <b title="${u.name}">${short(u.name)}</b>
      <div class="ret-bar"><i style="width:${u.ret / max * 100}%"></i></div>
      <span><b>${pc(u.ret, 1)}</b> 돌아옴</span>
    </div>`).join("") + `<div class="ret-row">
      <b>전국</b>
      <div class="ret-bar"><i style="width:${R.voted / F.voted * 100}%;opacity:.45"></i></div>
      <span><b>${pc(R.voted / F.voted * 100, 1)}</b> 돌아옴</span>
    </div>`));
})();

/* ── 발견 5: 산별 전체 표 ── */
(() => {
  const box = document.getElementById("tbl");
  if (!box) return;
  const sg = (n) => `<span class="${n > 0 ? "up" : n < 0 ? "dn" : ""}">${
    n > 0 ? "+" : ""}${num(n)}</span>`;
  const rows = CMP.unions.slice().sort((a, b) => b.e2 - a.e2);
  const cell = (u) => {
    const two = u.c1 + u.c2;
    return `<tr><td>${u.name}</td>
      <td>${pc(u.v2 / u.v1 * 100, 1)}</td>
      <td>${num(u.c1)}</td><td>${num(u.r1)}</td><td>${sg(u.r1 - u.c1)}</td>
      <td>${num(u.c2)}</td><td>${num(u.r2)}</td><td>${sg(u.r2 - u.c2)}</td>
      <td>${pc(u.c1 / two * 100, 1)}</td><td>${pc(u.r1 / u.val2 * 100, 1)}</td></tr>`;
  };
  const S = (k) => rows.reduce((a, u) => a + u[k], 0);
  const twoT = S("c1") + S("c2");
  box.append(el(`<table class="u">
    <thead><tr><th>조직</th><th>복귀</th>
      <th>1차 1번</th><th>결선 1번</th><th>Δ1</th>
      <th>1차 2번</th><th>결선 2번</th><th>Δ2</th>
      <th>1차 점유<br>(1·2번만)</th><th>결선 점유</th></tr></thead>
    <tbody>${rows.map(cell).join("")}</tbody>
    <tfoot><tr><td>합계</td><td>${pc(S("v2") / S("v1") * 100, 1)}</td>
      <td>${num(S("c1"))}</td><td>${num(S("r1"))}</td><td>${sg(S("r1") - S("c1"))}</td>
      <td>${num(S("c2"))}</td><td>${num(S("r2"))}</td><td>${sg(S("r2") - S("c2"))}</td>
      <td>${pc(S("c1") / twoT * 100, 1)}</td><td>${pc(S("r1") / S("val2") * 100, 1)}</td>
    </tr></tfoot></table>`));
})();

/* ── 발견 6: 마감 뒤 합산된 현장투표분 ── */
(() => {
  const box = document.getElementById("late");
  if (!box) return;
  const rows = CMP.unions.filter((u) => u.live2 != null && u.v2 > u.live2)
    .sort((a, b) => (b.v2 - b.live2) - (a.v2 - a.live2));
  const S = (f) => rows.reduce((a, u) => a + f(u), 0);
  box.append(el(`<table class="u" style="min-width:420px">
    <thead><tr><th>조직</th><th>실시간 마지막</th><th>최종 공고</th><th>뒤늦게 더해진 표</th><th>비중</th></tr></thead>
    <tbody>${rows.map((u) => `<tr><td>${u.name}</td><td>${num(u.live2)}</td><td>${num(u.v2)}</td>
      <td class="up">+${num(u.v2 - u.live2)}</td><td>${pc((u.v2 - u.live2) / u.v2 * 100, 1)}</td></tr>`).join("")}</tbody>
    <tfoot><tr><td>산별 합계</td><td>${num(S((u) => u.live2))}</td><td>${num(S((u) => u.v2))}</td>
      <td class="up">+${num(S((u) => u.v2 - u.live2))}</td>
      <td>${pc(S((u) => u.v2 - u.live2) / S((u) => u.v2) * 100, 1)}</td></tr></tfoot></table>`));
})();

/* ── 발견 2: 조직마다 누가 이겼나 ──
   막대 길이는 격차 '표수'다. 득표율 격차로 그리면 선거인이 수십 명뿐인
   지역본부 직가입이 눈금을 다 차지해, 실제로 판을 가른 큰 조직이 작아 보인다. */
(() => {
  const box = document.getElementById("win");
  if (!box) return;
  const rows = CMP.unions.slice().sort((a, b) => b.e2 - a.e2).map((u) => {
    const w = u.r1 > u.r2 ? 1 : u.r1 < u.r2 ? 2 : 0;
    const lead = u.c1 > u.c2 ? 1 : u.c1 < u.c2 ? 2 : 0;
    return { ...u, w, gap: Math.abs(u.r1 - u.r2),
      gapPp: Math.abs(u.r1 - u.r2) / u.val2 * 100, flip: lead && w && lead !== w };
  });
  const max = Math.max(...rows.map((r) => r.gap));
  const short = (s) => s.replace(/(노조|연맹)$/, "").replace(/본부직가입$/, " 직가입");
  box.append(el(rows.map((r) => {
    const side = r.w === 1 ? "a" : "b";
    return `<div class="win-row${r.flip ? " flip" : ""}">
      <b title="${r.name}${r.flip ? " — 1차 우위와 결선 승자가 뒤바뀐 곳" : ""}">${short(r.name)}</b>
      <div class="win-bar"><i class="${side}" style="width:${r.gap / max * 50}%"></i></div>
      <span><b class="${side}">${r.w}번</b> +${num(r.gap)}<em>${r.gapPp.toFixed(1)}%p</em></span>
    </div>`;
  }).join("") + `<p class="win-key">
    <span><s class="a"></s>기호 1번 엄길용 후보조 승 ${rows.filter((r) => r.w === 1).length}곳</span>
    <span><s class="b"></s>기호 2번 양경수 후보조 승 ${rows.filter((r) => r.w === 2).length}곳</span>
    <span>↺ 1차 우위가 뒤바뀐 곳 ${rows.filter((r) => r.flip).length}곳</span>
    <span>막대 길이 = 격차 표수</span></p>`));
})();
