/* 쪽 사이 이동 — 열한 쪽이 함께 쓴다. 쪽이 늘면 여기 한 군데만 고치면 된다.
   자바스크립트가 막혀도 각 쪽 머리의 '← 선거 특보로' 가 남으므로 길이 끊기지 않는다. */
(() => {
  const MAIN = [
    ["./", "특보 첫 쪽"],
    ["winner.html", "당선자 결정 공고"],
    ["compare.html", "1차·결선 비교 분석"],
    ["turnout.html", "투표율 추이"],
    ["regions.html", "지역본부 결과"],
    ["vice.html", "부위원장 선거"],
  ];
  const DOCS = [
    ["statement-3.html", "기호 3번 입장문"],
    ["statement-4.html", "기호 4번 입장문"],
    ["ec-statement.html", "선관위 입장문"],
    ["ec-apology.html", "선관위 사과문"],
    ["seoul-injunction.html", "서울본부 가처분"],
  ];
  const wrap = document.querySelector(".wrap");
  if (!wrap || document.querySelector(".nav")) return;

  // 파일 이름만 견준다. 첫 쪽은 "" 또는 "index.html" 둘 다로 열릴 수 있다
  const file = location.pathname.split("/").pop();
  const now = file === "" || file === "index.html" ? "./" : file;
  const item = ([href, label]) => href === now
    ? `<li><span class="here" aria-current="page">${label}</span></li>`
    : `<li><a href="${href}">${label}</a></li>`;

  const nav = document.createElement("nav");
  nav.className = "nav";
  nav.setAttribute("aria-label", "다른 쪽으로");
  nav.innerHTML = `<p class="nav-h">다른 쪽</p><ul>${MAIN.map(item).join("")}</ul>` +
    `<details class="nav-more"${DOCS.some(([h]) => h === now) ? " open" : ""}>
       <summary>선거 과정에서 나온 문서 ${DOCS.length}건</summary>
       <ul>${DOCS.map(item).join("")}</ul>
     </details>`;
  wrap.append(nav);
})();
