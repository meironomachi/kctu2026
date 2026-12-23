// 지역본부 선거 결과: 타일 지도를 누르면 그 지역 결과가 아래에 펼쳐진다.
import { REGIONS, ROLE3, turnoutOf, topOf } from "./regions.js?v=9";
import { VIEWBOX, PATHS, LABELS } from "./map-paths.js?v=3";
import { SLATE_COLORS } from "./region-colors.js?v=4";

const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const num = (n) => Number(n).toLocaleString("ko-KR");
/* 결선까지 치러 당선이 확정된 곳 (1차 state 는 "runoff" 인 채로 둔다) */
const settled = (r) => r.state === "won" || !!r.runoff;
const pct = (n) => `${Number(n).toFixed(2)}%`;

const byId = (id) => REGIONS.find((r) => r.id === id);

// 칩과 지도에 적는 한 줄짜리 숫자.
// 후보조가 둘이면 1위 득표율이 바로 읽히지만, 단독 후보조 지역은
// 늘 85~91% 라 견줄 거리가 못 된다. 그런 곳은 투표율을 적는다
// 그 지역에서 1등한 후보조의 상징색. 지도에서 고른 곳의 테두리에 쓴다
const topColor = (r) => (SLATE_COLORS[r.id] ?? [])[
  topOf(r)[0] === "단독" ? 0 : Number(topOf(r)[0]) - 1];

const chipPct = (r) => (r.slates.length === 1
  ? { v: pct(turnoutOf(r)), what: "투표율" }
  : { v: pct(topOf(r)[3]), what: "1위 득표율" });

// 받침이 있으면 '은', 없으면 '는'. (인천은 / 서울은, 제주는)
const eun = (w) => {
  const c = w.codePointAt(w.length - 1);
  const has = c >= 0xac00 && c <= 0xd7a3 && (c - 0xac00) % 28 !== 0;
  return w + (has ? "은" : "는");
};
let current = "seoul";

// 광역시 이름을 점 옆 어디에 놓을지 [오른쪽으로, 아래로, 기준]
const METRO_LABEL = {
  seoul: [-18, -18, "end"], incheon: [-16, 24, "end"],
  daejeon: [26, 12, "start"], daegu: [28, -6, "start"],
  gwangju: [-24, 10, "end"], ulsan: [26, -8, "start"], busan: [24, 20, "start"],
};

/* ---------- 지도 ---------- */
// 남한 시도 경계 그대로. 세종은 세종충남지역본부라 충남과 합쳐져 있다.
function drawMap() {
  return `<div class="rg-mapwrap">
    <svg class="rg-svg" viewBox="${VIEWBOX}" role="group" aria-label="지역 고르기"
         xmlns="http://www.w3.org/2000/svg">
      <g class="rg-areas">${REGIONS.map((r) => `<path class="rg-area" d="${PATHS[r.id]}" data-rg="${r.id}"
          data-state="${r.runoff ? "won" : r.state}" tabindex="0" role="button" aria-pressed="false"
          style="--rc:${topColor(r) ?? "var(--ink)"}"
          aria-label="${esc(r.name)} ${r.runoff ? `결선 찬성 ${pct(r.runoff.rate)}`
            : r.state === "runoff" ? "결선 투표"
            : `${chipPct(r).what} ${chipPct(r).v}`}">
          <title>${esc(r.name)}</title></path>`).join("")}</g>
      <g class="rg-labs">${REGIONS.map((r) => {
        const L = LABELS[r.id];
        if (!L) return "";
        if (L.big) return `<text class="rg-lab" x="${L.x}" y="${L.y}" data-rg="${r.id}">${esc(r.name)}</text>`;
        // 광역시는 이름이 안 들어가서 점을 찍고 이름을 옆에 붙인다. 서로 겹치지 않게 방향을 정해 둠
        const [dx, dy, anchor] = METRO_LABEL[r.id] ?? [34, 10, "start"];
        return `<g data-rg="${r.id}" style="--rc:${topColor(r) ?? "var(--ink)"}">
          <circle class="rg-dot" cx="${L.x}" cy="${L.y}" r="10"/>
          <text class="rg-lab sm" x="${L.x + dx}" y="${L.y + dy}" text-anchor="${anchor}">${esc(r.name)}</text></g>`;
      }).join("")}</g>
    </svg>
    <div class="rg-chips">${REGIONS.map((r) =>
      `<button type="button" class="rg-chip" data-rg="${r.id}" data-state="${r.runoff ? "won" : r.state}"
         aria-pressed="false" aria-label="${esc(r.name)} ${r.runoff ? `결선 찬성 ${pct(r.runoff.rate)}`
           : r.state === "runoff" ? "결선 투표"
           : `${chipPct(r).what} ${chipPct(r).v}`}"><b>${esc(r.name)}</b><small>${
           r.runoff ? pct(r.runoff.rate) : r.state === "runoff" ? "결선" : chipPct(r).v}</small></button>`).join("")}</div>
  </div>`;
}

/* ---------- 한 지역 상세 ---------- */
function panel(r) {
  const top = topOf(r);
  const single = r.slates.length === 1;
  const rows = [...r.slates].sort((a, b) => b[2] - a[2]);
  const max = Math.max(...rows.map((s) => s[3]));
  // 막대 색은 그 지역 포스터에서 뽑은 후보조 상징색. 기호 순으로 담겨 있다
  const colorOf = (no) => (SLATE_COLORS[r.id] ?? [])[no === "단독" ? 0 : Number(no) - 1];

  return `<div class="rg-panel" id="rg-panel">
    <div class="rg-head">
      <div>
        <h3>${esc(r.name)}지역본부</h3>
        <p class="rg-sub">${esc(r.date)} 공고 · ${single ? "단독 후보조 찬반투표" : `${r.slates.length}개 후보조`}</p>
      </div>
      <span class="rg-badge ${r.runoff ? "won" : r.state}">${
        r.runoff ? "결선 당선 확정" : r.state === "runoff" ? "결선 투표" : "당선 확정"}</span>
    </div>

    <dl class="rg-stats">
      <div><dt>재적</dt><dd>${num(r.eligible)}명</dd></div>
      <div><dt>총투표</dt><dd>${num(r.voted)}명</dd></div>
      <div><dt>투표율</dt><dd>${pct(turnoutOf(r))}${r.turnout == null ? '<small title="공고에 없어 재적 대비로 셈한 값">*</small>' : ""}</dd></div>
      <div><dt>무효</dt><dd>${num(r.invalid)}표</dd></div>
      <div><dt>유효</dt><dd>${r.valid == null ? "—" : `${num(r.valid)}표`}</dd></div>
    </dl>

    <ul class="rg-slates">
      ${rows.map((s, i) => {
        const [no, people, votes, rate] = s;
        const win = (r.state === "won" && i === 0);
        const c = colorOf(no);
        return `<li class="rg-slate${win ? " win" : ""}${r.state === "runoff" && i === 0 ? " to-runoff" : ""}"${c ? ` style="--sc:${c}"` : ""}>
          <div class="rg-no">${no === "단독" ? "단독" : `기호 ${no}`}</div>
          <div class="rg-body">
            <div class="rg-people">${people.map((p, k) =>
              `<span><small>${ROLE3[k]}</small><b>${esc(p)}${
                k === 0 && r.incumbent === no ? '<i class="rg-inc">현직</i>' : ""}</b></span>`).join("")}</div>
            <div class="rg-bar"><span style="width:${(rate / Math.max(max, 50)) * 100}%"></span></div>
            <div class="rg-nums"><b>${pct(rate)}</b><span>${num(votes)}표</span>
              ${win ? '<em>당선</em>' : r.state === "runoff" && i === 0 ? '<em class="rf">결선행</em>' : ""}</div>
          </div>
        </li>`;
      }).join("")}
    </ul>

    ${r.runoff ? (() => {
      const f = r.runoff, c = colorOf(f.no);
      return `<div class="rg-rf">
        <h4>결선 찬반 투표<span>${esc(f.date)} 공고</span></h4>
        <dl class="rg-stats">
          <div><dt>재적</dt><dd>${num(f.eligible)}명</dd></div>
          <div><dt>총투표</dt><dd>${num(f.voted)}명</dd></div>
          <div><dt>투표율</dt><dd>${pct(f.turnout)}</dd></div>
          <div><dt>무효</dt><dd>${num(f.invalid)}표</dd></div>
          <div><dt>유효</dt><dd>${num(f.valid)}표</dd></div>
        </dl>
        <ul class="rg-slates">
          <li class="rg-slate win"${c ? ` style="--sc:${c}"` : ""}>
            <div class="rg-no">기호 ${f.no}</div>
            <div class="rg-body">
              <div class="rg-people">${f.people.map((x, k) =>
                `<span><small>${ROLE3[k]}</small><b>${esc(x)}</b></span>`).join("")}</div>
              <div class="rg-bar"><span style="width:${f.rate}%"></span></div>
              <div class="rg-nums"><b>${pct(f.rate)}</b>
                <span>찬성 ${num(f.yes)} · 반대 ${num(f.nay)}표</span><em>당선</em></div>
            </div>
          </li>
        </ul>
        <p class="rg-rf-note">찬성률은 <b>유효 투표수 ${num(f.valid)}표 대비</b>입니다.</p>
        ${f.img ? `<details class="rg-rf-orig"><summary>원본 공고 보기</summary>
          <img src="${f.img}?v=1" alt="${esc(r.name)}지역본부 임원선거 당선자 결정 공고. 위 숫자와 같은 내용입니다." loading="lazy"></details>` : ""}
      </div>`;
    })() : ""}
    ${r.note ? `<p class="rg-note${settled(r) ? " settled" : ""}">${esc(r.note)}</p>` : ""}
    ${r.fix ? `<p class="rg-fix">공고 표기 참고 — ${esc(r.fix)}</p>` : ""}

    <details class="rg-poster">
      <summary>후보 포스터 보기</summary>
      <img src="img/region/${r.id}.jpg" alt="${esc(r.name)}지역본부 임원선거 후보 포스터" loading="lazy">
    </details>
  </div>`;
}

function select(id, { focus = false } = {}) {
  const r = byId(id);
  if (!r) return;
  current = id;
  document.querySelectorAll("[data-rg]").forEach((b) => {
    const on = b.dataset.rg === id;
    if (b.hasAttribute("aria-pressed")) b.setAttribute("aria-pressed", String(on));
    b.classList.toggle("on", on);
    // 굵은 테두리가 옆 도형에 가리지 않도록 고른 도형을 맨 뒤로 보낸다
    if (on && b.classList.contains("rg-area")) b.parentNode.appendChild(b);
  });
  const box = $("#rg-detail");
  box.innerHTML = panel(r);
  if (focus) box.querySelector("h3")?.focus?.();
}

export function drawRegions() {
  const host = $("#regions-body");
  if (!host) return;
  const done = REGIONS.filter(settled).length;
  const runoff = REGIONS.filter((r) => r.state === "runoff" && !r.runoff);

  host.innerHTML = `
    <p class="rg-lead">16개 지역본부 가운데 <b>${done}곳</b>이 당선을 확정했습니다.${
      runoff.length ? ` <b>${esc(runoff.map((r) => r.name).join("·"))}</b>${
        esc(eun(runoff[runoff.length - 1].name).slice(-1))} 1위가 과반에 못 미쳐 결선 투표가 남았습니다.` : ""}
      지도에서 지역을 눌러 보십시오.</p>
    <p class="rg-hint">아래 숫자는 <b>1위 후보조 득표율</b>입니다.
      단독 후보조만 나온 곳은 득표율이 늘 비슷해서 <b>투표율</b>을 적었습니다.</p>
    ${drawMap()}
    <div id="rg-detail"></div>`;

  host.querySelectorAll("[data-rg]").forEach((b) => {
    b.addEventListener("click", () => select(b.dataset.rg, { focus: true }));
    if (b.tagName === "path") b.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(b.dataset.rg, { focus: true }); }
    });
  });
  select(current);
}
