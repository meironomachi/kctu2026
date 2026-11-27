// 지역본부 선거 결과: 타일 지도를 누르면 그 지역 결과가 아래에 펼쳐진다.
import { REGIONS, ROLE3, turnoutOf, topOf } from "./regions.js?v=1";

const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const num = (n) => Number(n).toLocaleString("ko-KR");
const pct = (n) => `${Number(n).toFixed(2)}%`;

const byId = (id) => REGIONS.find((r) => r.id === id);

// 받침이 있으면 '은', 없으면 '는'. (인천은 / 서울은, 제주는)
const eun = (w) => {
  const c = w.codePointAt(w.length - 1);
  const has = c >= 0xac00 && c <= 0xd7a3 && (c - 0xac00) % 28 !== 0;
  return w + (has ? "은" : "는");
};
let current = "seoul";

/* ---------- 타일 지도 ---------- */
function drawMap() {
  const cols = Math.max(...REGIONS.map((r) => r.pos[0]));
  const rows = Math.max(...REGIONS.map((r) => r.pos[1]));
  return `<div class="rg-map" role="group" aria-label="지역 고르기"
      style="grid-template-columns:repeat(${cols},1fr);grid-template-rows:repeat(${rows},1fr)">
    ${REGIONS.map((r) => {
      const t = topOf(r);
      return `<button type="button" class="rg-tile" data-rg="${r.id}"
        style="grid-column:${r.pos[0]};grid-row:${r.pos[1]}"
        aria-pressed="false" data-state="${r.state}">
        <b>${esc(r.name)}</b>
        <small>${r.state === "runoff" ? "결선" : pct(t[3])}</small>
      </button>`;
    }).join("")}
  </div>`;
}

/* ---------- 한 지역 상세 ---------- */
function panel(r) {
  const top = topOf(r);
  const single = r.slates.length === 1;
  const rows = [...r.slates].sort((a, b) => b[2] - a[2]);
  const max = Math.max(...rows.map((s) => s[3]));

  return `<div class="rg-panel" id="rg-panel">
    <div class="rg-head">
      <div>
        <h3>${esc(r.name)}지역본부</h3>
        <p class="rg-sub">${esc(r.date)} 공고 · ${single ? "단독 후보조 찬반투표" : `${r.slates.length}개 후보조`}</p>
      </div>
      <span class="rg-badge ${r.state}">${r.state === "runoff" ? "결선 투표" : "당선 확정"}</span>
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
        return `<li class="rg-slate${win ? " win" : ""}${r.state === "runoff" && i === 0 ? " to-runoff" : ""}">
          <div class="rg-no">${no === "단독" ? "단독" : `기호 ${no}`}</div>
          <div class="rg-body">
            <div class="rg-people">${people.map((p, k) =>
              `<span><small>${ROLE3[k]}</small><b>${esc(p)}</b></span>`).join("")}</div>
            <div class="rg-bar"><span style="width:${(rate / Math.max(max, 50)) * 100}%"></span></div>
            <div class="rg-nums"><b>${pct(rate)}</b><span>${num(votes)}표</span>
              ${win ? '<em>당선</em>' : r.state === "runoff" && i === 0 ? '<em class="rf">결선행</em>' : ""}</div>
          </div>
        </li>`;
      }).join("")}
    </ul>

    ${r.note ? `<p class="rg-note">${esc(r.note)}</p>` : ""}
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
  document.querySelectorAll(".rg-tile").forEach((b) => {
    const on = b.dataset.rg === id;
    b.setAttribute("aria-pressed", String(on));
    b.classList.toggle("on", on);
  });
  const box = $("#rg-detail");
  box.innerHTML = panel(r);
  if (focus) box.querySelector("h3")?.focus?.();
}

export function drawRegions() {
  const host = $("#regions-body");
  if (!host) return;
  const done = REGIONS.filter((r) => r.state === "won").length;
  const runoff = REGIONS.filter((r) => r.state === "runoff");

  host.innerHTML = `
    <p class="rg-lead">16개 지역본부 가운데 <b>${done}곳</b>이 당선을 확정했고,
      <b>${esc(runoff.map((r) => r.name).join("·"))}</b>${esc(eun(runoff[runoff.length - 1].name).slice(-1))} 1위가 과반에 못 미쳐 결선 투표로 갑니다.
      지도에서 지역을 눌러 보세요.</p>
    ${drawMap()}
    <div id="rg-detail"></div>`;

  host.querySelectorAll(".rg-tile").forEach((b) => {
    b.addEventListener("click", () => select(b.dataset.rg, { focus: true }));
  });
  select(current);
}
