#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《호야와 까미의 작은 세상》 국내 랜딩 페이지 — GEO 구조화 데이터(JSON-LD) 생성·검증

- FAQPage: index.html 의 FAQ 섹션(<details class="faq-item">)에서 질문·답변 텍스트를
  그대로 읽어 만들기 때문에, 화면 텍스트와 구조화 데이터가 항상 100% 일치합니다.
  (FAQ 문구를 고친 뒤 이 스크립트를 다시 실행하면 JSON-LD도 함께 바뀝니다.)
- BookSeries: 2026-12-25 기준 실제로 라이브 확인한 1~7권(Kindle)과 컬러링북 Vol. 1
  (Paperback), 그리고 유페이퍼 판매 중인 2권의 URL만 넣습니다.
  출간 전인 8권·컬러링북 Vol. 2 는 URL·offers 없이 creativeWorkStatus만 표시합니다.

사용:
  python3 tools/build_geo_jsonld.py            # index.html 의 GEO-JSONLD 구간을 다시 만든다
  python3 tools/build_geo_jsonld.py --check    # 파일을 고치지 않고 일치 여부만 검사한다
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
SITE = "https://hoya-kkami-landing-kr.vercel.app/"
SERIES_ID = SITE + "#series"
PERSON = {"@type": "Person", "name": "이윤정", "alternateName": "Lee Yun-jung"}

START_RE = re.compile(r"<!-- GEO-JSONLD:START -->.*?<!-- GEO-JSONLD:END -->", re.S)
SCRIPT_RE = re.compile(r'<script[^>]*id="geo-jsonld"[^>]*>(.*?)</script>', re.S)
FAQ_RE = re.compile(r'<details class="faq-item"[^>]*>(.*?)</details>', re.S)
Q_RE = re.compile(r'<span class="faq-q">(.*?)</span>', re.S)
A_RE = re.compile(r'<div class="faq-a">(.*?)</div>', re.S)
TAG_RE = re.compile(r"<[^>]+>")

SERIES_DESC = (
    "한국 민화 호작도의 호랑이 호야와 까치 까미가 친구를 만나는 만 3~5세 한·영 이중언어 그림동화 시리즈. "
    "동화 4권과 《호야와 친구들》 컬러링북 1권을 1세트로 총 20권·5세트로 기획되어 있다. "
    "권당 영어 본문 200~400단어, 2박자 의성어와 3박자 리듬의 낭독 문장, 책 뒤에 국립중앙박물관 소장 조선 민화 도판"
    "(공공누리 제1유형)과 영·한 해설을 담았다. 글·그림 이윤정(Lee Yun-jung). "
    "AI 협업 사실(ChatGPT & Pickle AI)을 매 권 판권 페이지에 밝혀 두었다."
)

# 2026-12-25 확인값 — Amazon.com 라이브 페이지·data/books.js·KDP A+ v2 기록 기준
KINDLE_URL = "https://www.amazon.com/dp/{}"
BOOKS = [
    dict(
        frag="book-01", position=1, name="호야와 까미의 첫 만남", en="Hoya Meets Kkami",
        desc="호작도의 호랑이 호야가 까치 까미를 처음 만나 친구가 되는 이야기. 주제: 우정. 책 뒤에 국립중앙박물관 소장 호작도(건희4071)를 수록했다.",
        date="2026-12-02", isbn="9798154196762",
        kindle=("B0GZK9JPSK", "2.99"), paperback=("B0HWZNW566", "9.99"),
    ),
    dict(
        frag="book-02", position=2, name="호야, 용기를 내다", en="Hoya Finds His Courage",
        desc="불어난 소나기 물살 속에서 호야가 꼬마 거북이 투리를 구하며 용기를 내는 이야기. 주제: 용기. 책 뒤에 호작도(건희4071)·십장생도(건희4053)를 수록했다.",
        date="2026-12-08", isbn="9798154429914",
        kindle=("B0HTKCNWB1", "2.99"), paperback=("B0HWZLSNKG", "9.99"),
        upaper=("https://yj6196.upaper.kr/content/1233785", "4900", "KRW"),
    ),
    dict(
        frag="book-03", position=3, name="소나무 언덕 너머", en="Beyond the Pine Hill",
        desc="소나무 언덕 너머를 향해 호야·까미와 아롱·학이 넷이 구름을 뚫고 길을 찾아가는 모험 이야기. 주제: 모험. 책 뒤에 호작도(건희4071)·십장생10곡병(건희4063)을 수록했다.",
        date="2026-12-12", isbn="9798155920892",
        kindle=("B0HVQNCZFY", "2.99"), paperback=("B0HXD5CFLN", "9.99"),
    ),
    dict(
        frag="book-04", position=4, name="호야의 커다란 눈물", en="Hoya's Big Tears",
        desc="장마철, 마음과 반대로 말하는 청개구리 청이와 부딪히며 호야가 커다란 눈물을 쏟아 내는 감정 이야기. 주제: 감정. 책 뒤에 호작도(건희4071)·십장생도(건희4053)·초충도(신수3550)를 수록했다.",
        date="2026-12-14",
        kindle=("B0HW1LSXJG", "2.99"),
    ),
    dict(
        frag="coloring-vol-1", position=None,
        name="호야와 친구들 컬러링북 Vol. 1",
        en=["Hoya & Friends: Coloring Book Vol. 1",
            "Hoya & Friends: Together with Mom, Coloring Korean Folk Tales"],
        desc="1~4권에 나온 여섯 친구(호야·까미·투리·아롱·학이·청이)를 색칠하는 컬러링북. 도안 16개(한 면씩), 한 장마다 ‘엄마와 함께하는 한 줄 대화’, 민화 부록 3점(호작도·십장생도·초충도) 수록. A4 24쪽 PDF 워크북(국내) / 8.5×8.5in 40쪽 Paperback(해외).",
        date="2026-12-16", isbn="9798153092218",
        paperback=("B0HWC8CDPY", "9.99"),
    ),
    dict(
        frag="book-05", position=5, name="무지개를 먹고 싶은 호랑이", en="Hoya Wants to Eat a Rainbow",
        desc="무지개를 먹고 싶은 호야가 아기 토끼 토비와 함께 일곱 빛깔을 찾아 나서는 색깔과 나눔 이야기. 주제: 색깔. 책 뒤에 호작도(건희4071)·모란도 10폭 병풍(본관8165)·존재 필 월화백도(동원2428)를 수록했다.",
        date="2026-12-14",
        kindle=("B0HW2RCX6Q", "2.99"),
    ),
    dict(
        frag="book-06", position=6, name="달님에게 보내는 편지", en="A Letter to the Moon",
        desc="보름달이 뜬 초가을 밤, 호야가 아기 부엉이 부리와 달님에게 편지를 띄우는 상상력 이야기. 주제: 상상력. 책 뒤에 호작도(건희4071)·일월오봉도·달밤에 핀 매화를 수록했다.",
        date="2026-12-20",
        kindle=("B0HWZ5GVVB", "2.99"),
    ),
    dict(
        frag="book-07", position=7, name="호야의 작은 씨앗", en="Hoya's Tiny Seed",
        desc="아기 다람쥐 다람이와 함께, 작은 씨앗이 싹이 나기까지 기다리는 인내 이야기. 주제: 인내. 책 뒤에 국립중앙박물관 소장 조선 민화 도판과 해설을 수록했다.",
        date="2026-12-20",
        kindle=("B0HTXF4NPV", "2.99"),
    ),
    # ── 출간 준비 중 (published:false) — URL·offers 없음! ──
    dict(
        frag="book-08", position=8, name="까미는 날고 호야는 달려요", en="Kkami Flies, Hoya Runs",
        desc="까미는 날고 호야는 달려요. 서로 다른 능력은 부족함이 아니라 다른 방식의 힘이라는 것을 배우는 이야기. 세트 2(5~8권 + 컬러링북 Vol. 2)의 8권. 출간 준비 중이다.",
        published=False,
    ),
    dict(
        frag="coloring-vol-2", position=None,
        name="호야와 친구들 컬러링북 Vol. 2", en="Hoya & Friends: Coloring Book Vol. 2",
        desc="5~8권의 친구들과 호야·까미를 색칠하는 컬러링북(16도안). 세트 2(5~8권 + 컬러링북 Vol. 2) 편. 출간 준비 중이다.",
        published=False,
    ),
]


def plain(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(TAG_RE.sub(" ", fragment))).strip()


def read_faqs(html_text: str):
    out = []
    for block in FAQ_RE.findall(html_text):
        q = Q_RE.search(block)
        a = A_RE.search(block)
        if not q or not a:
            raise SystemExit("FAQ 항목에서 질문(.faq-q) 또는 답변(.faq-a)을 찾지 못했습니다.")
        out.append((plain(q.group(1)), plain(a.group(1))))
    return out


def offer(name, url, price, currency):
    return {
        "@type": "Offer",
        "name": name,
        "url": url,
        "price": price,
        "priceCurrency": currency,
        "availability": "https://schema.org/InStock",
    }


def book_node(b):
    node = {
        "@type": "Book",
        "@id": SITE + "#" + b["frag"],
        "isPartOf": {"@id": SERIES_ID},
        "name": b["name"],
        "alternateName": b["en"],
        "inLanguage": ["ko", "en"],
        "author": PERSON,
        "illustrator": PERSON,
    }
    if b.get("position"):
        node["position"] = b["position"]
    if not b.get("published", True):
        node["description"] = b["desc"]
        node["creativeWorkStatus"] = "출간 준비 중 (unpublished)"
        return node
    node["description"] = b["desc"]
    node["datePublished"] = b["date"]
    if b.get("isbn"):
        node["isbn"] = b["isbn"]
    formats, offers, same = [], [], []
    if b.get("kindle"):
        asin, price = b["kindle"]
        url = KINDLE_URL.format(asin)
        formats.append("https://schema.org/EBook")
        offers.append(offer("Amazon Kindle 전자책 (영어판)", url, price, "USD"))
        same.append(url)
    if b.get("paperback"):
        asin, price = b["paperback"]
        url = KINDLE_URL.format(asin)
        formats.append("https://schema.org/Paperback")
        offers.append(offer("Amazon Paperback 종이책 (영어판)", url, price, "USD"))
        same.append(url)
    if b.get("upaper"):
        url, price, cur = b["upaper"]
        offers.append(offer("유페이퍼 전자책 (국내)", url, price, cur))
        same.append(url)
    if formats:
        node["bookFormat"] = formats
    node["url"] = same[0]
    if len(same) > 1:
        node["sameAs"] = same
    node["offers"] = offers
    return node


def build_document(faqs):
    series = {
        "@type": "BookSeries",
        "@id": SERIES_ID,
        "name": "호야와 까미의 작은 세상",
        "alternateName": ["Hoya & Kkami's Little World", "《호야와 까미의 작은 세상》"],
        "url": SITE,
        "description": SERIES_DESC,
        "inLanguage": ["ko", "en"],
        "author": PERSON,
        "illustrator": PERSON,
        "genre": ["그림동화", "어린이 그림책", "한국 민화", "한·영 이중언어 그림책"],
        "audience": {
            "@type": "PeopleAudience",
            "suggestedMinAge": 3,
            "suggestedMaxAge": 5,
            "audienceType": "만 3~5세 어린이와 부모",
        },
        "keywords": "그림동화, 한·영 이중언어, 한국 민화, 호작도, 십장생도, 초충도, 국립중앙박물관, 만 3~5세, 이윤정, Hoya & Kkami",
        "sameAs": [
            "https://hoya-kkami-bookshelf.vercel.app/",
            "https://github.com/yj6196-cmd/hoya-kkami-landing-kr",
        ],
        "hasPart": [book_node(b) for b in BOOKS],
    }
    faqpage = {
        "@type": "FAQPage",
        "@id": SITE + "#faq",
        "url": SITE + "#faq",
        "name": "《호야와 까미의 작은 세상》 자주 묻는 질문",
        "inLanguage": "ko",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }
    return {"@context": "https://schema.org", "@graph": [series, faqpage]}


def render_script(doc):
    body = json.dumps(doc, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return (
        "<!-- GEO-JSONLD:START -->\n"
        '<script type="application/ld+json" id="geo-jsonld">\n'
        + body
        + "\n</script>\n<!-- GEO-JSONLD:END -->"
    )


def main():
    check_only = "--check" in sys.argv
    text = INDEX.read_text(encoding="utf-8")
    faqs = read_faqs(text)
    if len(faqs) != 6:
        raise SystemExit(f"FAQ는 6개여야 하는데 {len(faqs)}개를 찾았습니다.")
    doc = build_document(faqs)
    rendered = render_script(doc)
    if check_only:
        m = SCRIPT_RE.search(text)
        if not m:
            raise SystemExit("index.html에 geo-jsonld 스크립트가 없습니다. 먼저 스크립트를 실행하세요.")
        cur = json.loads(m.group(1))
        cur_faq = [x for x in cur["@graph"] if x["@type"] == "FAQPage"][0]["mainEntity"]
        cur_pairs = [(q["name"], q["acceptedAnswer"]["text"]) for q in cur_faq]
        if cur_pairs != faqs:
            for i, (a, b) in enumerate(zip(cur_pairs, faqs)):
                if a != b:
                    print(f"[불일치] FAQ {i + 1}")
                    print("  JSON-LD:", a)
                    print("  화면   :", b)
            raise SystemExit("FAQPage와 화면 텍스트가 일치하지 않습니다.")
        if cur != doc:
            raise SystemExit("JSON-LD가 최신 BOOK 데이터와 다릅니다. 다시 실행하세요.")
        series = [x for x in cur["@graph"] if x["@type"] == "BookSeries"][0]
        parts = series["hasPart"]
        no_url = [p["name"] for p in parts if "url" not in p]
        print(f"OK — FAQ {len(faqs)}개 화면 텍스트 = JSON-LD 100% 일치")
        print(f"OK — BookSeries hasPart {len(parts)}개 (URL 있는 항목 {len(parts) - len(no_url)} · 출간 준비 중 {len(no_url)}: {no_url})")
        return
    new_text, n = START_RE.subn(lambda _: rendered, text, count=1)
    if n != 1:
        raise SystemExit("GEO-JSONLD:START/END 표시를 찾지 못했습니다.")
    INDEX.write_text(new_text, encoding="utf-8")
    print(f"index.html 갱신 완료 — FAQ {len(faqs)}개 · hasPart {len(BOOKS)}개")


if __name__ == "__main__":
    main()
