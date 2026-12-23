// 2026 민주노총 지역본부 임원선거 결과.
// 각 지역본부 선거관리위원회가 낸 '당선자 결정 공고'·'투표 결과 공고' 그대로.
//
// pos 는 지도 타일의 칸 자리 [열, 행]. 실제 지도를 본뜬 자리지 축척 지도는 아니다.
// slates: [기호, 이름 셋, 득표, 득표율]. 단독 후보조는 기호를 "단독"으로 둔다.
// incumbent: 그 조의 본부장 후보가 현직 본부장인 기호. 포스터 경력란으로 확인했다.
// state: "won"(당선) | "runoff"(결선)

export const REGIONS = [
  {
    id: "seoul", name: "서울", pos: [2, 2], date: "12월 1일", state: "runoff",
    eligible: 187297, voted: 109899, invalid: 9497, valid: 101402,
    turnout: null,                       // 공고에 투표율이 적혀 있지 않음
    slates: [
      [1, ["서광순", "김혜정", "연승훈"], 49736, 45.26],
      [2, ["한정아", "강우철", "이영춘"], 50666, 46.10],
    ],
    note: "1위가 과반에 못 미쳐 기호 2번 후보조의 결선 투표를 실시합니다. 다만 12월 7일 서울중앙지법이 결선투표 중지 가처분을 인용했고, 중앙선거관리위원회가 같은 날 결선 찬반투표를 12월 7일 24시부로 중지할 것을 통지했습니다. 서울본부 선거관리위원회는 12월 9일 입장문에서, 본안 결과에 따라 기호 2번 등록이 무효로 확정되면 기호 1번 찬반투표를, 자격이 인정되면 중단된 결선투표를 재개하겠다고 밝혔습니다.",
    fix: "공고의 무효(9,497표) + 유효(101,402표) 가 총투표(109,899명)보다 딱 1,000표 많습니다. 무효가 8,497표면 딱 맞고 득표율도 총투표 대비로 맞아떨어집니다. 숫자는 공고에 적힌 그대로 두었습니다.",
  },
  {
    id: "incheon", name: "인천", pos: [1, 2], date: "12월 1일", state: "runoff",
    incumbent: 1,                        // 김광호 — 현 인천지역본부 본부장
    eligible: 44579, voted: 32556, invalid: 1549, valid: 31007, turnout: 73.03,
    slates: [
      [1, ["김광호", "신창균", "이미영"], 14805, 45.48],
      [2, ["나은주", "이인화", "최명숙"], 16202, 49.77],
    ],
    // 12월 10일 결선 찬반 투표 결과 공고
    runoff: {
      date: "12월 10일", eligible: 44405, voted: 27364, turnout: 61.62,
      invalid: 805, valid: 26559,
      no: 2, people: ["나은주", "이인화", "최명숙"],
      yes: 23775, nay: 2784, rate: 89.52,
      img: "img/region/incheon-runoff.jpg",
    },
    note: "1위가 과반에 못 미쳐 기호 2번 후보조의 결선 찬반 투표를 12월 6일부터 10일까지 치렀고, 찬성 89.52%로 당선이 확정됐습니다.",
  },
  {
    id: "gyeonggi", name: "경기", pos: [2, 1], date: "12월 1일", state: "won",
    incumbent: 2,                        // 김진희 — 현 경기도본부 본부장
    eligible: 161516, voted: 99436, invalid: 6921, valid: 92515, turnout: 61.56,
    slates: [
      [1, ["김형삼", "윤강옥", "유정민"], 53085, 53.39],
      [2, ["김진희", "이상언", "백순옥"], 39430, 39.65],
    ],
  },
  {
    id: "gangwon", name: "강원", pos: [3, 1], date: "12월 1일", state: "won",
    eligible: 35740, voted: 25574, invalid: 1922, valid: 23652, turnout: 71.57,
    slates: [
      [1, ["박재경", "박성모", "김소영"], 13276, 51.91],
      [2, ["김수미", "김주현", "김진훈"], 10376, 40.57],
    ],
  },
  {
    id: "sejongchungnam", name: "세종충남", pos: [1, 3], date: "11월 25일", state: "won",
    eligible: 59584, voted: 38497, invalid: 2447, valid: null, turnout: 64.61,
    slates: [
      [1, ["하동현", "정연정", "김재훈"], 20700, 53.77],
      [2, ["전말봉", "이진우", "고차원"], 15350, 39.87],
    ],
  },
  {
    id: "chungbuk", name: "충북", pos: [2, 3], date: "12월 1일", state: "won",
    eligible: 37968, voted: 25286, invalid: 1161, valid: 24125, turnout: 66.6,
    slates: [["단독", ["윤남용", "이수미", "김기연"], 22467, 88.85]],
  },
  {
    id: "daejeon", name: "대전", pos: [1, 4], date: "11월 30일", state: "won",
    eligible: 29765, voted: 21096, invalid: 1286, valid: 19810, turnout: 70.88,
    slates: [["단독", ["김호경", "신문수", "강민영"], 18609, 88.21]],
  },
  {
    id: "gyeongbuk", name: "경북", pos: [3, 3], date: "12월 1일", state: "won",
    eligible: 32945, voted: 21890, invalid: 915, valid: 20975, turnout: 66.44,
    slates: [["단독", ["송무근", "최해술", "신동연"], 19057, 87.06]],
  },
  {
    id: "daegu", name: "대구", pos: [3, 4], date: "12월 1일", state: "won",
    eligible: 33868, voted: 21479, invalid: 1143, valid: 20336, turnout: 63.42,
    slates: [["단독", ["이정아", "김진경", "김기완"], 18266, 85.04]],
  },
  {
    id: "jeonbuk", name: "전북", pos: [1, 5], date: "12월 1일", state: "won",
    incumbent: "단독",                    // 이민경 — 현 전북본부장
    eligible: 41988, voted: 28126, invalid: 1478, valid: 26648, turnout: 66.99,
    slates: [["단독", ["이민경", "임영웅", "박인수"], 25020, 88.96]],
  },
  {
    id: "ulsan", name: "울산", pos: [4, 4], date: "11월 30일", state: "won",
    eligible: 67588, voted: 43005, invalid: 2192, valid: 40813, turnout: 63.63,
    slates: [
      [1, ["이장우", "박상호", "박정미"], 18253, 42.44],
      [2, ["윤장혁", "현정희", "주은희"], 22560, 52.46],
    ],
  },
  {
    id: "gyeongnam", name: "경남", pos: [3, 5], date: "11월 30일", state: "won",
    eligible: 67303, voted: 44965, invalid: 2045, valid: 42920, turnout: 66.81,
    slates: [["단독", ["안석태", "김상민", "김영미"], 39493, 87.83]],
  },
  {
    id: "busan", name: "부산", pos: [4, 5], date: "12월 1일", state: "won",
    eligible: 63193, voted: 41400, invalid: 2094, valid: 39306, turnout: 65.51,
    slates: [["단독", ["최승환", "정지영", "김병준"], 36457, 88.06]],
  },
  {
    // 광주만 수정 공고를 아직 못 봐서 11월 25일 첫 공고 숫자 그대로다
    id: "gwangju", name: "광주", pos: [1, 6], date: "11월 25일", state: "won",
    eligible: 42864, voted: 31396, invalid: 1065, valid: null, turnout: 73.24,
    slates: [["단독", ["김혜경", "김영권", "서유미"], 28611, 91.13]],
  },
  {
    id: "jeonnam", name: "전남", pos: [2, 6], date: "11월 30일", state: "won",
    eligible: 55132, voted: 36153, invalid: 1959, valid: 34194, turnout: 65.58,
    slates: [
      [1, ["이행섭", "정영미", "손상용"], 15367, 42.51],
      [2, ["이경근", "황호순", "임기주"], 18827, 52.08],
    ],
  },
  {
    id: "jeju", name: "제주", pos: [1, 7], date: "12월 1일", state: "won",
    eligible: 13949, voted: 9211, invalid: 665, valid: 8790, turnout: 66.03,
    slates: [["단독", ["임기환", "조정우", "김경희"], 8125, 88.21]],
    fix: "공고의 무효(665표) + 유효(8,790표) 가 총투표(9,211명)보다 244표 많습니다. 유효 8,790 − 찬성 8,125 = 665 라서 665표는 반대표로 보이고, 그러면 무효는 421표입니다. 숫자는 공고에 적힌 그대로 두었습니다.",
  },
];

export const ROLE3 = ["본부장", "수석부본부장", "사무처장"];

/** 투표율. 공고에 없으면 총투표 ÷ 재적 으로 셈한다 (서울) */
export const turnoutOf = (r) =>
  r.turnout ?? Math.round((r.voted / r.eligible) * 10000) / 100;

/** 당선(또는 결선 진출)한 후보조 */
export const topOf = (r) => [...r.slates].sort((a, b) => b[2] - a[2])[0];
