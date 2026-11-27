// 2026 민주노총 지역본부 임원선거 결과.
// 각 지역본부 선거관리위원회가 낸 '당선자 결정 공고'·'투표 결과 공고' 그대로.
//
// pos 는 지도 타일의 칸 자리 [열, 행]. 실제 지도를 본뜬 자리지 축척 지도는 아니다.
// slates: [기호, 이름 셋, 득표, 득표율]. 단독 후보조는 기호를 "단독"으로 둔다.
// incumbent: 그 조의 본부장 후보가 현직 본부장인 기호. 포스터 경력란으로 확인했다.
// state: "won"(당선) | "runoff"(결선)

export const REGIONS = [
  {
    id: "seoul", name: "서울", pos: [2, 2], date: "11월 26일", state: "runoff",
    eligible: 187297, voted: 109899, invalid: 8815, valid: 101084,
    turnout: null,                       // 공고에 투표율이 적혀 있지 않음
    slates: [
      [1, ["서광순", "김혜정", "연승훈"], 49897, 45.40],
      [2, ["한정아", "강우철", "이영춘"], 51187, 46.58],
    ],
    note: "1위가 과반에 못 미쳐 기호 2번 후보조의 결선 투표를 실시합니다.",
  },
  {
    id: "incheon", name: "인천", pos: [1, 2], date: "11월 26일", state: "runoff",
    incumbent: 1,                        // 김광호 — 현 인천지역본부 본부장
    eligible: 44579, voted: 32556, invalid: 1497, valid: 31059, turnout: 73.03,
    slates: [
      [1, ["김광호", "신창균", "이미영"], 14841, 45.59],
      [2, ["나은주", "이인화", "최명숙"], 16218, 49.82],
    ],
    note: "1위가 과반에 못 미쳐 기호 2번 후보조의 결선 찬반 투표를 실시합니다. 결선 투표는 12월 6일부터 10일까지입니다.",
  },
  {
    id: "gyeonggi", name: "경기", pos: [2, 1], date: "11월 26일", state: "won",
    incumbent: 2,                        // 김진희 — 현 경기도본부 본부장
    eligible: 161516, voted: 99436, invalid: 6645, valid: 92791, turnout: 61.56,
    slates: [
      [1, ["김형삼", "윤강옥", "유정민"], 52282, 53.58],
      [2, ["김진희", "이상언", "백순옥"], 39509, 39.73],
    ],
  },
  {
    id: "gangwon", name: "강원", pos: [3, 1], date: "11월 25일", state: "won",
    eligible: 35740, voted: 25574, invalid: 1904, valid: 23670, turnout: 71.57,
    slates: [
      [1, ["박재경", "박성모", "김소영"], 13290, 51.97],
      [2, ["김수미", "김주현", "김진훈"], 10380, 40.59],
    ],
  },
  {
    id: "sejongchungnam", name: "세종충남", pos: [1, 3], date: "11월 25일", state: "won",
    eligible: 59584, voted: 38497, invalid: 2415, valid: null, turnout: 64.61,
    slates: [
      [1, ["하동현", "정연정", "김재훈"], 20711, 53.80],
      [2, ["전말봉", "이진우", "고차원"], 15371, 39.93],
    ],
  },
  {
    id: "chungbuk", name: "충북", pos: [2, 3], date: "11월 25일", state: "won",
    eligible: 37968, voted: 25286, invalid: 1144, valid: 24142, turnout: 66.6,
    slates: [["단독", ["윤남용", "이수미", "김기연"], 22483, 88.91]],
  },
  {
    id: "daejeon", name: "대전", pos: [1, 4], date: "11월 25일", state: "won",
    eligible: 29765, voted: 21096, invalid: 1228, valid: 19868, turnout: 70.88,
    slates: [["단독", ["김호경", "신문수", "강민영"], 18666, 88.48]],
  },
  {
    id: "gyeongbuk", name: "경북", pos: [3, 3], date: "11월 25일", state: "won",
    eligible: 32945, voted: 21890, invalid: 868, valid: 21022, turnout: 66.44,
    slates: [["단독", ["송무근", "최해술", "신동연"], 19099, 87.25]],
  },
  {
    id: "daegu", name: "대구", pos: [3, 4], date: "11월 25일", state: "won",
    eligible: 33868, voted: 21479, invalid: 1075, valid: 20404, turnout: 63.42,
    slates: [["단독", ["이정아", "김진경", "김기완"], 18330, 85.34]],
  },
  {
    id: "jeonbuk", name: "전북", pos: [1, 5], date: "11월 25일", state: "won",
    incumbent: "단독",                    // 이민경 — 현 전북본부장
    eligible: 41988, voted: 28126, invalid: 1427, valid: 26699, turnout: 66.99,
    slates: [["단독", ["이민경", "임영웅", "박인수"], 25069, 89.13]],
  },
  {
    id: "ulsan", name: "울산", pos: [4, 4], date: "11월 25일", state: "won",
    eligible: 67588, voted: 43005, invalid: 2151, valid: 40854, turnout: 63.63,
    slates: [
      [1, ["이장우", "박상호", "박정미"], 18262, 42.46],
      [2, ["윤장혁", "현정희", "주은희"], 22592, 52.53],
    ],
  },
  {
    id: "gyeongnam", name: "경남", pos: [3, 5], date: "11월 25일", state: "won",
    eligible: 67303, voted: 44965, invalid: 1963, valid: 43002, turnout: 66.81,
    slates: [["단독", ["안석태", "김상민", "김영미"], 39573, 88.01]],
    fix: "공고 원문에는 득표수가 '39.573'으로 적혀 있어요. 득표율(88.01%)로 보면 39,573표예요.",
  },
  {
    id: "busan", name: "부산", pos: [4, 5], date: "11월 26일", state: "won",
    eligible: 63193, voted: 41400, invalid: 2019, valid: 39381, turnout: 65.51,
    slates: [["단독", ["최승환", "정지영", "김병준"], 36529, 88.23]],
  },
  {
    id: "gwangju", name: "광주", pos: [1, 6], date: "11월 25일", state: "won",
    eligible: 42864, voted: 31396, invalid: 1065, valid: null, turnout: 73.24,
    slates: [["단독", ["김혜경", "김영권", "서유미"], 28611, 91.13]],
  },
  {
    id: "jeonnam", name: "전남", pos: [2, 6], date: "11월 25일", state: "won",
    eligible: 55132, voted: 36153, invalid: 1904, valid: 34249, turnout: 65.58,
    slates: [
      [1, ["이행섭", "정영미", "손상용"], 15387, 42.56],
      [2, ["이경근", "황호순", "임기주"], 18862, 52.17],
    ],
  },
  {
    id: "jeju", name: "제주", pos: [1, 7], date: "11월 25일", state: "won",
    eligible: 13949, voted: 9211, invalid: 405, valid: 8806, turnout: 66.03,
    slates: [["단독", ["임기환", "조정우", "김경희"], 8140, 88.37]],
  },
];

export const ROLE3 = ["본부장", "수석부본부장", "사무처장"];

/** 투표율. 공고에 없으면 총투표 ÷ 재적 으로 셈한다 (서울) */
export const turnoutOf = (r) =>
  r.turnout ?? Math.round((r.voted / r.eligible) * 10000) / 100;

/** 당선(또는 결선 진출)한 후보조 */
export const topOf = (r) => [...r.slates].sort((a, b) => b[2] - a[2])[0];
