# 《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지

한·영 이중언어 그림동화 **1~7권 + 《호야와 친구들》 컬러링북 Vol. 1**의 국내 출판·판매용 **클릭형 HTML 랜딩 페이지**입니다.
`hoho-kkami-world/00_Project_Master/detail_page_kr/`의 한지·딥그린·골드·테라코타 디자인과 5단 서사 구조를 모바일 퍼스트 반응형 웹으로 옮기고, **실제로 확인한 유페이퍼·Amazon KDP 구매 링크**를 연결했습니다.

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

- 유페이퍼 2권 `https://yj6196.upaper.kr/content/1233785` 판매 중, 나머지 권은 `승인대기`(4·5·6·7권은 12-25 판권 보강 후 재신청).
- 컬러링북 Vol. 2 → `출간 준비 중` (라인업 아래 문구).
- 해외 출간 문구: `Amazon KDP 영어판 전자책 1~7권 · 종이책(페이퍼백) 1~3권`.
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
├── index.html          ← 5단 서사: 히어로 → 왜 부모님이 좋아할까요 → 조선 민화 → 시리즈 1~7권+컬러링북 → 책 정보/CTA
├── style.css           ← 모바일 퍼스트 반응형 (390px 기준 → 760px 이상 데스크톱)
├── app.js              ← data/books.js로 라인업 카드·구매 버튼 렌더, 대표 버튼 연결, 링크 복사
├── data/books.js       ← 구매 링크·판매 상태 단일 원본 (승인 시 여기만 수정)
├── assets/             ← 표지 1~7권·컬러링북(국내판), 민화 수록면 4장, 한지 배경 3종
├── og.jpg              ← 공유 미리보기 1200×630
├── favicon.svg · .nojekyll
└── tools/
    ├── build_assets.py ← 표지·민화 리사이즈, 한지 배경·og.jpg 생성
    └── shot.py         ← Playwright 모바일(390×844)·데스크톱(1280×900) 렌더 검증 + 링크 점검
```

### 페이지 구성

1. **히어로** — `영어로 읽고, 한국의 멋을 만나요` · 만 3~5세/한·영 이중언어/국립중앙박물관 민화 배지 · 1~7권 표지(모바일: 옆으로 넘기는 스트립 / 데스크톱: 부채꼴) · 대표 유페이퍼 구매 버튼
2. **왜 부모님이 좋아할까요?** — 3가지 포인트
3. **책 속 진짜 조선 민화** (딥그린) — 호작도·십장생도·초충도·본문 펼침면, 국립중앙박물관 공공누리 제1유형 출처 표기
4. **시리즈 한눈에 보기** — 01~07권 + 컬러링북 Vol. 1 카드 8장. 카드마다 국내(유페이퍼) 버튼/승인 대기 배지, 해외 Amazon Kindle·Paperback 버튼, 전용 웹서고 플립북 미리보기 링크
5. **책 정보 & 구매 안내** — 정보 표(`Amazon KDP 영어판 전자책 1~7권 · 종이책(페이퍼백) 1~3권`), 구매 안내, AI 협업 안내(ChatGPT & Pickle AI)
6. **마무리 CTA** — `유페이퍼에서 바로 구매` · `전용 웹서고에서 플립북 미리보기` · `링크 복사`
7. **하단 고정 바** — `플립북 미리보기` · `유페이퍼 구매 4,900원` · `링크 복사`

## 다시 빌드 · 검증

```bash
cd /workspace/hoya-kkami-landing-kr/tools
python3 build_assets.py                      # assets/·og.jpg 재생성 (원본 자산은 detail_page_kr·6~7권 완성본)
LD_LIBRARY_PATH=/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu \
  python3 shot.py /workspace/hoya-kkami-landing-kr/index.html /workspace/downloads/hoya-kkami-landing-verify/local
```

## 변경 기록

- **2026-12-25** — 최초 제작·배포. 국내 클릭형 랜딩 페이지(1~7권+컬러링북 Vol. 1), 유페이퍼 판매 중 2권 활성 버튼·나머지 승인 대기 배지, Amazon 실제 Live ASIN 링크, 전용 웹서고 플립북 미리보기·링크 복사, og.jpg.
- 같은 날 기존 통이미지(`hoho-kkami-world/00_Project_Master/detail_page_kr/`)의 05 섹션 문구 `종이책(페이퍼백) 1~2권` → `1~3권`으로 수정해 재렌더(3권 페이퍼백 `B0HXD5CFLN` Live 반영).
