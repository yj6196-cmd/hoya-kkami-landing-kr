# 《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지

한·영 이중언어 그림동화 **1~7권 + 《호야와 친구들》 컬러링북 Vol. 1**의 국내 출판·판매용 **클릭형 HTML 랜딩 페이지**입니다.
`hoho-kkami-world/00_Project_Master/detail_page_kr/`의 한지·딥그린·골드·테라코타 디자인과 5단 서사 구조를 모바일 퍼스트 반응형 웹으로 옮기고, **실제로 확인한 유페이퍼·Amazon KDP 구매 링크**를 연결했습니다.

## 5세트 구조 (20권 = 동화 4권 + 컬러링북 1권 × 5세트)

| 세트 | 동화 | 컬러링북 | 상태 |
|---|---|---|---|
| **세트 1** | 1~4권 | Vol. 1 | ✅ 출간 (컬러링북 Vol. 1은 승인 대기) |
| **세트 2** | 5~8권 | Vol. 2 | 5~7권 출간 · **8권·Vol. 2는 `출간 준비 중` 카드** |
| 세트 3 | 9~12권 | Vol. 3 | `예정` (탭에 표시) |
| 세트 4 | 13~16권 | Vol. 4 | `예정` |
| 세트 5 | 17~20권 | Vol. 5 | `예정` |

- 라인업 섹션 상단의 **세트 탭** — `전체 보기` / `세트 1 · 1~4권 + Vol. 1` / `세트 2 · 5~8권 + Vol. 2` / `세트 3~5 예정` (모바일은 옆으로 넘기는 가로 스크롤, 데스크톱은 한 줄)
- **바로가기 주소**: `?set=1` → `https://hoya-kkami-landing-kr.vercel.app/?set=1`, `?set=2` → `…/?set=2` (열면 그 세트 탭이 켜지고 세트 자리로 스크롤). 각 세트 헤더의 **「이 세트 링크 복사」** 버튼이 `https://hoya-kkami-landing-kr.vercel.app/?set=N` 을 복사합니다.
- **새 권을 추가하려면** `data/books.js` 의 `books` 배열에 항목을 넣고 `published: false` 를 지우면(또는 `true`) 세트 탭·헤더·카드·구매 버튼이 자동으로 늘어납니다. 8권·Vol. 2는 이미 `published: false` 항목이라, 출간되면 그 줄만 지우거나 구매 링크를 넣으면 됩니다.
- `data/books.js` 의 `series: { totalBooks: 20, setSize: 4, totalSets: 5 }` 가 시리즈 범위입니다.

## 주소

| 구분 | 주소 |
|---|---|
| **Vercel (대표)** | https://hoya-kkami-landing-kr.vercel.app/ |
| GitHub Pages (백업) | https://yj6196-cmd.github.io/hoya-kkami-landing-kr/ |
| GitHub 저장소 | https://github.com/yj6196-cmd/hoya-kkami-landing-kr (public, `main`) |
| 전용 웹서고 (플립북) | https://hoya-kkami-bookshelf.vercel.app/ |

`main`에 push하면 Vercel·GitHub Pages가 함께 자동 재배포됩니다.

## 구매 링크 · 판매 상태 (기준일 2026-12-25)

| 권 | 국내 유페이퍼 | Amazon Kindle (전자책) | Amazon Paperback (종이책) |
|---|---|---|---|
| 01 《호야와 까미의 첫 만남》 | 승인 대기 중 (`bookKey 356159`) | [B0GZK9JPSK](https://www.amazon.com/dp/B0GZK9JPSK) $2.99 | [B0HWZNW566](https://www.amazon.com/dp/B0HWZNW566) $9.99 |
| 02 《호야, 용기를 내다》 | **판매 중** — [1233785](https://yj6196.upaper.kr/content/1233785) · 4,900원 | [B0HTKCNWB1](https://www.amazon.com/dp/B0HTKCNWB1) $2.99 | [B0HWZLSNKG](https://www.amazon.com/dp/B0HWZLSNKG) $9.99 |
| 03 《소나무 언덕 너머》 | 승인 대기 중 (도서번호 1234469) | [B0HVQNCZFY](https://www.amazon.com/dp/B0HVQNCZFY) $2.99 | [B0HXD5CFLN](https://www.amazon.com/dp/B0HXD5CFLN) $9.99 |
| 04 《호야의 커다란 눈물》 | 승인 대기 중 (도서번호 1235060) | [B0HW1LSXJG](https://www.amazon.com/dp/B0HW1LSXJG) $2.99 | Coming Soon (12-27 발행 예약) |
| 05 《무지개를 먹고 싶은 호랑이》 | 승인 대기 중 (도서번호 1235316) | [B0HW2RCX6Q](https://www.amazon.com/dp/B0HW2RCX6Q) $2.99 | 준비 중 |
| 06 《달님에게 보내는 편지》 | 승인 대기 중 (도서번호 1236864) | [B0HWZ5GVVB](https://www.amazon.com/dp/B0HWZ5GVVB) $2.99 | 준비 중 |
| 07 《호야의 작은 씨앗》 | 승인 대기 중 (도서번호 1236395) | [B0HTXF4NPV](https://www.amazon.com/dp/B0HTXF4NPV) $2.99 | 준비 중 |
| 《호야와 친구들》 컬러링북 Vol. 1 | 승인 대기 중 (도서번호 1235699) | — (종이책만) | [B0HWC8CDPY](https://www.amazon.com/dp/B0HWC8CDPY) $9.99 |
| 08 《까미는 날고 호야는 달려요》 | `출간 준비 중` 카드 (`published: false`) | 출간 준비 중 | 출간 준비 중 |
| 《호야와 친구들》 컬러링북 Vol. 2 | `출간 준비 중` 카드 (`published: false`, 새 까미 표지 적용) | — | — |

- 유페이퍼 2권 `https://yj6196.upaper.kr/content/1233785` 판매 중, 나머지 권은 `승인대기`(4·5·6·7권은 12-25 판권 보강 후 재신청).
- 해외 출간 문구: `Amazon KDP 영어판 전자책 1~7권 · 종이책(페이퍼백) 1~3권`.
- 컬러링북 표지(2026-12-25 확정, 새 까미): Vol. 1 `assets/coloring_vol1_kkami.jpg` · Vol. 2 `assets/coloring_vol2_kkami.jpg` (기존 `coloring_vol1.jpg` 는 덮어쓰지 않고 남겨 둠).
- 모든 아마존 링크는 공개 페이지 HTTP 200과 실제 책 제목을 확인한 ASIN만 넣었습니다.

## 유페이퍼 승인이 나면 — `data/books.js` 한 줄 교체

`data/books.js`의 해당 권에서

```js
kr: { status: "pending", upaperId: "1234469", price: "4,900원" },
```

을

```js
kr: { status: "sale", url: "https://yj6196.upaper.kr/content/1234469", upaperId: "1234469", price: "4,900원" },
```

로 바꾸고 push하면 끝입니다. 카드의 `유페이퍼 승인 대기 중` 배지가 **딥그린 `유페이퍼 구매 · 4,900원` 버튼**으로 바뀝니다.
히어로·하단 CTA·고정 바의 대표 구매 버튼은 `sale`인 첫 권을 자동으로 따라갑니다.
페이퍼백이 새로 출간되면 `paperback: { status: "soon" }` / `{ status: "preparing" }` 을 `{ asin: "ASIN", price: "$9.99" }` 로 바꾸면 됩니다.

## 구성

```
hoya-kkami-landing-kr/
├── index.html          ← 6단 서사: 히어로 → 왜 부모님이 좋아할까요 → 조선 민화 → 시리즈(5세트 탭) → 책 정보 → FAQ/CTA + JSON-LD(BookSeries·FAQPage)
├── style.css           ← 모바일 퍼스트 반응형 (390px 기준 → 760px 이상 데스크톱) + 세트 탭·헤더·준비 중 카드 + FAQ 아코디언
├── app.js              ← data/books.js로 세트 탭·세트 패널·카드·구매 버튼 렌더, ?set=N·세트 링크 복사·대표 버튼·링크 복사
├── data/books.js       ← 구매 링크·판매 상태·세트 구조 단일 원본 (승인 시 여기만 수정)
├── robots.txt          ← 전체 공개(Allow: /) + AI 크롤러(GPTBot·OAI-SearchBot·ChatGPT-User·PerplexityBot·Google-Extended·ClaudeBot·Claude-SearchBot·Claude-User) 허용 + Sitemap
├── sitemap.xml         ← / · ?set=1 · ?set=2 (canonical Vercel 기준)
├── assets/             ← 표지 1~7권·컬러링북(Vol. 1·Vol. 2 새 까미 표지), 민화 수록면 4장, 한지 배경 3종
├── og.jpg              ← 공유 미리보기 1200×630
├── favicon.svg · .nojekyll
└── tools/
    ├── build_assets.py ← 표지·민화 리사이즈, 한지 배경·og.jpg 생성
    ├── build_geo_jsonld.py ← FAQ 화면 텍스트를 그대로 읽어 BookSeries·FAQPage JSON-LD 생성, `--check`로 100% 일치 검증
    └── shot.py         ← Playwright 모바일(390×844)·데스크톱(1280×900) 렌더 검증 — 기본·?set=1·?set=2 + 링크 점검
```

### 페이지 구성

1. **히어로** — `영어로 읽고, 한국의 멋을 만나요` · 만 3~5세/한·영 이중언어/국립중앙박물관 민화 배지 · 1~7권 표지(모바일: 옆으로 넘기는 스트립 / 데스크톱: 부채꼴) · 대표 유페이퍼 구매 버튼
2. **왜 부모님이 좋아할까요?** — 3가지 포인트
3. **책 속 진짜 조선 민화** (딥그린) — 호작도·십장생도·초충도·본문 펼침면, 국립중앙박물관 공공누리 제1유형 출처 표기
4. **시리즈 한눈에 보기** — 상단 세트 탭(`전체 보기`·`세트 1`·`세트 2`·`세트 3~5 예정`)과 세트별 헤더(`SET 01 · 1~4권 + 컬러링북 Vol. 1` · `이 세트와 함께 칠하는 컬러링북 Vol. 1` · `이 세트 링크 복사`). 세트 1은 01~04권 + 컬러링북 Vol. 1 카드 5장, 세트 2는 05~07권 카드 + 08권·컬러링북 Vol. 2 `출간 준비 중` 자리 표시 카드, 세트 3~5는 `곧 만나요` 안내. 카드마다 국내(유페이퍼) 버튼/승인 대기 배지, 해외 Amazon Kindle·Paperback 버튼, 전용 웹서고 플립북 미리보기 링크
5. **책 정보 & 구매 안내** — 정보 표(세트 구성 · `Amazon KDP 영어판 전자책 1~7권 · 종이책(페이퍼백) 1~3권`), 구매 안내(세트 링크 안내 포함), AI 협업 안내(ChatGPT & Pickle AI)
6. **자주 묻는 질문 (FAQ)** — `<details>/<summary>` 아코디언 6개(Q1 열림이 기본값): 적합 연령 · 영·한 원고 구성 · 조선 민화 수록 · 컬러링북 짝 · AI 협업 · 구매처
7. **마무리 CTA** — `유페이퍼에서 바로 구매` · `전용 웹서고에서 플립북 미리보기` · `링크 복사`
8. **하단 고정 바** — `플립북 미리보기` · `유페이퍼 구매 4,900원` · `링크 복사`

## GEO 세팅 (AI 검색·구조화 데이터)

| 파일 | 내용 |
|---|---|
| `index.html` `#geo-jsonld` | `<script type="application/ld+json">` `@graph` — **BookSeries**(이윤정 · inLanguage ko/en · `audience` 만 3~5세 · `hasPart` 10개) + **FAQPage**(FAQ 6개 질문·답변, 화면 텍스트와 100% 동일) |
| `hasPart` 1~7권 + 컬러링북 Vol. 1 | 실제 라이브 확인한 Amazon ASIN URL·가격(Kindle $2.99 / Paperback $9.99) · 2권은 유페이퍼 `1233785` 4,900원 offer 포함 · ISBN·출간일(Amazon 기준) |
| `hasPart` 8권 · 컬러링북 Vol. 2 | 출간 전(`published:false`)이라 **URL·offers 없이** `creativeWorkStatus: "출간 준비 중 (unpublished)"`만 — 가짜 URL 금지 |
| `robots.txt` | `User-agent: *` `Allow: /` + GPTBot · OAI-SearchBot · ChatGPT-User · PerplexityBot · Google-Extended · ClaudeBot · Claude-SearchBot · Claude-User 허용 + `Sitemap:` |
| `sitemap.xml` | `https://hoya-kkami-landing-kr.vercel.app/` · `/?set=1` · `/?set=2` (lastmod 2026-12-25) |
| `meta description` · `canonical` · `og:*` | 만 3~5세·200~400단어·국립중앙박물관 민화·가격·5세트 20권을 앞세우고, `og:image:type`·`twitter:image:alt`·`robots(max-image-preview:large)` 추가 |

- **FAQ 문구를 고치면** `python3 tools/build_geo_jsonld.py` 로 JSON-LD를 다시 만들고 `--check`로 일치를 확인합니다. (FAQPage는 index.html의 `<details class="faq-item">` 텍스트를 직접 읽어 생성)
- **유페이퍼 판매가 열리거나 새 권이 나오면** `data/books.js`와 함께 `tools/build_geo_jsonld.py`의 `BOOKS`도 맞춰 주세요(offer 추가). 판매 상태만 바뀌고 링크가 없으면 JSON-LD에는 넣지 않습니다.

## 다시 빌드 · 검증

```bash
cd /workspace/hoya-kkami-landing-kr/tools
python3 build_assets.py                      # assets/·og.jpg 재생성 (원본 자산은 detail_page_kr·6~7권 완성본·새 컬러링북 표지)
python3 build_geo_jsonld.py --check          # GEO JSON-LD: FAQ 화면 텍스트 = FAQPage 100% 일치 확인 (고친 뒤에는 --check 없이 실행)
LD_LIBRARY_PATH=/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu \
  python3 shot.py /workspace/hoya-kkami-landing-kr/index.html /workspace/downloads/hoya-kkami-landing-verify/local
# 기본(전체 보기) · ?set=1 · ?set=2 모바일 390px + 데스크톱 1280px — 탭 줄바꿈·가로 넘침·콘솔 오류 0 확인
```

## 변경 기록

- **2026-12-25 (3)** — **GEO 세팅 추가·재배포**. FAQ 6개(`<details>/<summary>` 아코디언, 한지 크림·딥그린·테라코타) · JSON-LD `BookSeries`+`FAQPage`(`#geo-jsonld`, `tools/build_geo_jsonld.py`) · `robots.txt`(AI 크롤러 허용) · `sitemap.xml`(`/`·`?set=1`·`?set=2`) · `meta description`·`canonical`·`og:*` 정교화. `라임` 잔재 정리(`3박자 리듬`), 정보 표 쪽수 `21~23쪽`→`20~23쪽`(books.js의 20쪽 1권과 일치).
- **2026-12-25 (2)** — **5세트(동화 4권 + 컬러링북 1권) 탭 구조로 개편·재배포**. `?set=1`·`?set=2` 바로가기(탭 활성 + 세트 자리로 스크롤), 세트별 헤더·`이 세트 링크 복사`, 세트 2에 8권·컬러링북 Vol. 2 `출간 준비 중` 자리 표시 카드, 세트 3~5 `예정`/`곧 만나요`, `books.js` 한 항목 추가만으로 자동 확장. **컬러링북 Vol. 1·Vol. 2 새 까미 표지 확정 반영**(`assets/coloring_vol1_kkami.jpg`·`assets/coloring_vol2_kkami.jpg`).
- **2026-12-25** — 최초 제작·배포. 국내 클릭형 랜딩 페이지(1~7권+컬러링북 Vol. 1), 유페이퍼 판매 중 2권 활성 버튼·나머지 승인 대기 배지, Amazon 실제 Live ASIN 링크, 전용 웹서고 플립북 미리보기·링크 복사, og.jpg.
- 같은 날 기존 통이미지(`hoho-kkami-world/00_Project_Master/detail_page_kr/`)의 05 섹션 문구 `종이책(페이퍼백) 1~2권` → `1~3권`으로 수정해 재렌더(3권 페이퍼백 `B0HXD5CFLN` Live 반영).
