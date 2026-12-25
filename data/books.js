/* ═══════════════════════════════════════════════════════════════════════
   《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지 — 구매 링크·판매 상태 데이터
   기준일: 2026-12-25 (이 파일 하나만 고치면 페이지 전체가 바로 바뀝니다)

   ■ 세트 구조 (20권 = 5세트 · 세트마다 동화 4권 + 컬러링북 1권)
     · 세트 1 : 1~4권 + 컬러링북 Vol. 1
     · 세트 2 : 5~8권 + 컬러링북 Vol. 2   (8권·Vol. 2 는 아직 published:false → "출간 준비 중" 카드)
     · 세트 3~5 : 9~12권+Vol. 3 / 13~16권+Vol. 4 / 17~20권+Vol. 5  (탭에 "예정"으로 표시)
     · 새 권이 출간되면 books 배열에 항목을 추가하고 published 를 true 로 (또는 줄을 지우면) 바꾸면
       세트 탭·세트 헤더·카드·구매 버튼이 자동으로 만들어집니다.
     · `set` 을 적지 않아도 동화는 번호(no)로 4권씩 자동 배정, 컬러링북은 vol 로 배정됩니다.

   ■ 유페이퍼 판매 승인이 나면 (한 줄 교체)
     kr: { status: "pending", ... }  →  kr: { status: "sale", url: "https://yj6196.upaper.kr/content/도서번호", price: "4,900원" }
     · 지금 "sale" 은 2권 하나뿐입니다 (https://yj6196.upaper.kr/content/1233785).
     · pending 권의 도서번호(참고): 3권 1234469 · 4권 1235060 · 5권 1235316 ·
       6권 1236864 · 7권 1236395 · 컬러링북 Vol. 1 1235699 · 1권 미기록(판매자 페이지에서 확인)
     · 판매 중인 권이 여러 권이 되면 대표 버튼(히어로·하단)은 목록의 첫 "sale" 권으로 연결됩니다.

   ■ 아마존 페이퍼백이 새로 출간되면
     paperback: { status: "soon" } / { status: "preparing" }  →  paperback: { asin: "ASIN", price: "$9.99" }
   ═══════════════════════════════════════════════════════════════════════ */
window.HOYA_DATA = {
  updated: "2026-12-25",
  bookshelf: "https://hoya-kkami-bookshelf.vercel.app/",
  /* 시리즈 구성: 전 20권 · 한 세트 = 동화 4권 + 컬러링북 1권 · 전 5세트 */
  series: { totalBooks: 20, setSize: 4, totalSets: 5 },
  books: [
    {
      id: "01",
      no: "01",
      set: 1,
      ko: "호야와 까미의 첫 만남",
      en: "Hoya Meets Kkami",
      theme: "우정",
      themeEn: "Friendship",
      desc: "호작도의 호랑이 호야가 까치 까미를 처음 만나 친구가 되는 이야기예요. 다름을 알아 가고 받아들이는 시리즈의 첫 권이에요.",
      meta: "8.5×8.5 in · 20쪽",
      cover: "assets/cover_01.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=1&view=1",
      kr: { status: "pending", upaperId: null, price: "4,900원" },
      kindle: { asin: "B0GZK9JPSK", price: "$2.99" },
      paperback: { asin: "B0HWZNW566", price: "$9.99" }
    },
    {
      id: "02",
      no: "02",
      set: 1,
      ko: "호야, 용기를 내다",
      en: "Hoya Finds His Courage",
      theme: "용기",
      themeEn: "Courage",
      desc: "불어난 소나기 물살 속에서 호야가 꼬마 거북이 투리를 구하며 용기를 내는 이야기예요.",
      meta: "8.5×8.5 in · 22쪽",
      cover: "assets/cover_02.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=2&view=1",
      kr: { status: "sale", url: "https://yj6196.upaper.kr/content/1233785", upaperId: "1233785", price: "4,900원" },
      kindle: { asin: "B0HTKCNWB1", price: "$2.99" },
      paperback: { asin: "B0HWZLSNKG", price: "$9.99" }
    },
    {
      id: "03",
      no: "03",
      set: 1,
      ko: "소나무 언덕 너머",
      en: "Beyond the Pine Hill",
      theme: "모험",
      themeEn: "Adventure",
      desc: "소나무 언덕 너머를 향해 호야·까미와 아롱·학이 넷이 구름을 뚫고 길을 찾아가는 모험 이야기예요.",
      meta: "8.5×8.5 in · 22쪽",
      cover: "assets/cover_03.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=3&view=1",
      kr: { status: "pending", upaperId: "1234469", price: "4,900원" },
      kindle: { asin: "B0HVQNCZFY", price: "$2.99" },
      paperback: { asin: "B0HXD5CFLN", price: "$9.99" }
    },
    {
      id: "04",
      no: "04",
      set: 1,
      ko: "호야의 커다란 눈물",
      en: "Hoya's Big Tears",
      theme: "감정",
      themeEn: "Big Feelings",
      desc: "장마철, 언제나 마음과 반대로 말하는 청개구리 청이와 부딪히며 호야가 커다란 눈물을 쏟아 내는 감정 이야기예요.",
      meta: "8.5×8.5 in · 23쪽",
      cover: "assets/cover_04.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=4&view=1",
      kr: { status: "pending", upaperId: "1235060", price: "4,900원" },
      kindle: { asin: "B0HW1LSXJG", price: "$2.99" },
      paperback: { status: "soon", label: "Coming Soon" }
    },
    {
      id: "cb",
      type: "coloring",
      vol: 1,
      set: 1,
      no: "COLORING",
      ko: "호야와 친구들 컬러링북 Vol. 1",
      en: "Hoya & Friends: Coloring Book Vol. 1",
      theme: "컬러링북",
      themeEn: "1~4권 연계",
      desc: "1~4권에 나온 여섯 친구 — 호야·까미·투리·아롱·학이·청이 — 를 직접 색칠해 보세요. 한 장마다 ‘엄마와 함께하는 한 줄 대화’와 민화 부록 3점이 들어 있어요.",
      meta: "도안 16개 · A4 24쪽 풀컬러 PDF 워크북",
      cover: "assets/coloring_vol1_kkami.jpg",
      coverFit: "contain",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=cb&view=1",
      kr: { status: "pending", upaperId: "1235699", price: "4,900원" },
      kindle: null,
      paperback: { asin: "B0HWC8CDPY", price: "$9.99" }
    },
    {
      id: "05",
      no: "05",
      set: 2,
      ko: "무지개를 먹고 싶은 호랑이",
      en: "Hoya Wants to Eat a Rainbow",
      theme: "색깔",
      themeEn: "Colors",
      desc: "무지개를 먹고 싶은 호야가 아기 토끼 토비와 함께 일곱 빛깔을 찾아 나서는 색깔과 나눔 이야기예요.",
      meta: "8.5×8.5 in · 23쪽",
      cover: "assets/cover_05.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=5&view=1",
      kr: { status: "pending", upaperId: "1235316", price: "4,900원" },
      kindle: { asin: "B0HW2RCX6Q", price: "$2.99" },
      paperback: { status: "preparing", label: "준비 중" }
    },
    {
      id: "06",
      no: "06",
      set: 2,
      ko: "달님에게 보내는 편지",
      en: "A Letter to the Moon",
      theme: "상상력",
      themeEn: "Imagination",
      desc: "보름달이 뜬 초가을 밤, 호야가 아기 부엉이 부리와 달님에게 편지를 띄우는 상상력 이야기예요.",
      meta: "8.5×8.5 in · 23쪽",
      cover: "assets/cover_06.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=6&view=1",
      kr: { status: "pending", upaperId: "1236864", price: "4,900원" },
      kindle: { asin: "B0HWZ5GVVB", price: "$2.99" },
      paperback: { status: "preparing", label: "준비 중" }
    },
    {
      id: "07",
      no: "07",
      set: 2,
      ko: "호야의 작은 씨앗",
      en: "Hoya's Tiny Seed",
      theme: "인내",
      themeEn: "Patience",
      desc: "아기 다람쥐 다람이와 함께, 작은 씨앗이 싹이 나기까지 기다리는 인내 이야기예요.",
      meta: "8.5×8.5 in · 23쪽",
      cover: "assets/cover_07.jpg",
      preview: "https://hoya-kkami-bookshelf.vercel.app/?book=7&view=1",
      kr: { status: "pending", upaperId: "1236395", price: "4,900원" },
      kindle: { asin: "B0HTXF4NPV", price: "$2.99" },
      paperback: { status: "preparing", label: "준비 중" }
    },
    {
      id: "08",
      no: "08",
      set: 2,
      published: false,          /* ★ 출간되면 이 줄을 지우거나 true 로 — 카드·구매 버튼이 자동 활성화 */
      ko: "까미는 날고 호야는 달려요",
      en: "Kkami Flies, Hoya Runs",
      theme: "다양성",
      themeEn: "Respect",
      desc: "까미는 날고 호야는 달려요. 서로 다른 능력은 부족함이 아니라 다른 방식의 힘이라는 것을 배우는 이야기예요.",
      meta: "8.5×8.5 in · 23쪽",
      cover: null,
      preview: null,
      kr: null,
      kindle: null,
      paperback: null
    },
    {
      id: "cb2",
      type: "coloring",
      vol: 2,
      set: 2,
      no: "COLORING",
      published: false,          /* ★ 출간되면 이 줄을 지우거나 true 로 */
      ko: "호야와 친구들 컬러링북 Vol. 2",
      en: "Hoya & Friends: Coloring Book Vol. 2",
      theme: "컬러링북",
      themeEn: "5~8권 연계",
      desc: "5~8권의 친구들 — 토비·다람이·부리·아롱이 — 와 호야·까미를 직접 색칠해 보세요. 16도안으로 준비 중이에요.",
      meta: "도안 16개 · 5~8권 편 · 출간 준비 중",
      cover: "assets/coloring_vol2_kkami.jpg",
      coverFit: "contain",
      preview: null,
      kr: null,
      kindle: null,
      paperback: null
    }
  ]
};
