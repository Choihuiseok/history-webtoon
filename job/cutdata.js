// 서류합격컷/합격점수 데이터 (fix228 구조)
// 공취모·독금사·합격후기·기관 공시에서 수집한 값만 넣는다. 없는 숫자는 만들지 않는다.
// entry: {org, track(NCS 또는 직렬명), year, round, cut, unit, maxScore, sample(표본 수),
//         source(출처 라벨), sourceUrl, note}
// 컷 데이터가 없는 기관·직렬은 화면에서 "컷 데이터 없음"으로 표시하고 부담 등급으로 대체한다.
const CUTDATA={
 asof:"2026-12-23",
 entries:[
  {org:"한국전력공사",track:"전기.전자",year:2020,round:"상반기 대졸 전기직 전국권",cut:115.8,unit:"점",maxScore:null,sample:1,
   source:"합격후기 복원(링커리어 최종합격후기)",sourceUrl:"https://community.linkareer.com/pass-review/730944",
   note:"후기 1건에 적힌 지역별 탈/합 경계값. 전국권 115.23 탈·115.8 합. 표본 1건이라 구간을 넓게 봐야 함"},
  {org:"한국전력공사",track:"전기.전자",year:2020,round:"상반기 대졸 전기직 광주전남",cut:105,unit:"점",maxScore:null,sample:1,
   source:"합격후기 복원(링커리어 최종합격후기)",sourceUrl:"https://community.linkareer.com/pass-review/730944",
   note:"같은 후기의 지역별 경계값"},
  {org:"한국전력공사",track:"경영.회계.사무",year:2026,round:"하반기 사무직 전국권",cut:115,unit:"점",maxScore:120,sample:1,
   source:"합격후기 복원(링커리어 정리 글 인용)",sourceUrl:"https://community.linkareer.com/employment_data/5239380",
   note:"외국어 환산 100점+한국사·국어·IT·외국어 구사 각 5점 구조에서 후기 작성자가 전한 약 115점 선. 개인 후기 기준"},
 ]
};
