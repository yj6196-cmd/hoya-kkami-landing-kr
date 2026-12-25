# -*- coding: utf-8 -*-
"""《호야와 까미의 작은 세상》 랜딩 페이지 렌더 검증 + 스크린샷 (5세트 탭 구조)
사용:
  LD_LIBRARY_PATH=/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu \
    python3 shot.py <URL or file path> <out dir>

기본(전체 보기) · ?set=1 · ?set=2 세 모드를 모바일(390×844)에서 각각 검증하고,
탭 줄바꿈·가로 넘침·콘솔 오류가 0인지 출력합니다.
"""
import asyncio
import os
import sys
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
TARGET = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SITE, "index.html")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join("/workspace/downloads", "hoya-kkami-landing-verify", "local")
if not (TARGET.startswith("http") or TARGET.startswith("file:")):
    TARGET = "file://" + os.path.abspath(TARGET)
os.makedirs(OUT, exist_ok=True)


def with_set(url, n):
    if n is None:
        return url
    base, _, frag = url.partition("#")
    sep = "&" if "?" in base else "?"
    return f"{base}{sep}set={n}" + (("#" + frag) if frag else "")


async def warm(page):
    """lazy 이미지가 전부 로드되도록 페이지를 끝까지 훑은 뒤 맨 위로 돌아온다."""
    await page.evaluate("document.fonts.ready")
    y = 0
    for _ in range(40):
        h = await page.evaluate("document.body.scrollHeight")
        if y >= h:
            break
        y += 600
        await page.evaluate(f"window.scrollTo(0,{y})")
        await page.wait_for_timeout(110)
    await page.wait_for_function("Array.from(document.images).every(i=>i.complete)", timeout=15000)
    await page.evaluate("window.scrollTo(0,0)")
    await page.wait_for_timeout(500)


async def state_report(page, tag):
    st = await page.evaluate("""() => {
      const q = s => document.querySelector(s);
      const qa = s => Array.from(document.querySelectorAll(s));
      const tabs = qa('.set-tab').map(t => ({
        set: t.getAttribute('data-set'), active: t.classList.contains('is-active'),
        selected: t.getAttribute('aria-selected'),
        h: Math.round(t.getBoundingClientRect().height),
        subRects: t.querySelector('.st-sub') ? t.querySelector('.st-sub').getClientRects().length : 1,
        bRects: t.querySelector('b') ? t.querySelector('b').getClientRects().length : 1,
        text: t.textContent.replace(/\\s+/g,' ').trim()
      }));
      const panels = qa('.set-panel').map(p => ({
        set: p.getAttribute('data-set'), hidden: p.hidden,
        cards: Array.from(p.querySelectorAll('.card')).map(c => c.getAttribute('data-book')),
        upcoming: p.querySelectorAll('.card-upcoming').length
      }));
      const tw = q('#setTabsWrap');
      const tabsEl = q('#setTabs');
      const actEl = q('.set-tab.is-active');
      let actVisible = true;
      if (actEl) { const a = actEl.getBoundingClientRect(), t = tabsEl.getBoundingClientRect(); actVisible = a.left >= t.left - 1 && a.right <= t.right + 1; }
      const imgs = qa('img').filter(i => i.offsetParent !== null && (!i.complete || i.naturalWidth === 0)).map(i => i.getAttribute('src'));
      return {
        url: location.href,
        activeTab: (qa('.set-tab.is-active')[0] || {}).getAttribute ? qa('.set-tab.is-active')[0].getAttribute('data-set') : null,
        activeTabVisible: actVisible,
        tabs, panels,
        visiblePanels: panels.filter(p => !p.hidden).map(p => p.set),
        docScrollW: document.documentElement.scrollWidth, innerW: window.innerWidth,
        tabsWrapTop: Math.round(tw.getBoundingClientRect().top), scrollY: Math.round(window.scrollY),
        tabsOverflow: tabsEl.scrollWidth - tabsEl.clientWidth,
        brokenImgs: imgs,
        cardCount: qa('.card').length,
        publishedCards: qa('.card:not(.card-upcoming)').length,
        upcomingCards: qa('.card-upcoming').length
      };
    }""")
    print(f"\n===== [{tag}] =====")
    print("url:", st["url"])
    print("activeTab:", st["activeTab"], "| visible:", st["activeTabVisible"], "| visiblePanels:", st["visiblePanels"])
    print("tabs:", [(t["set"], t["active"], t["h"], t["subRects"], t["bRects"], t["text"]) for t in st["tabs"]])
    print("panels:", [(p["set"], p["hidden"], p["cards"], p["upcoming"]) for p in st["panels"]])
    print("cardCount:", st["cardCount"], "published:", st["publishedCards"], "upcoming:", st["upcomingCards"])
    print("overflowX:", st["docScrollW"], "vs", st["innerW"], "| tabs internal overflow:", st["tabsOverflow"])
    print("tabsWrapTop:", st["tabsWrapTop"], "scrollY:", st["scrollY"])
    print("brokenImgs:", st["brokenImgs"])
    return st


async def main():
    async with async_playwright() as p:
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = ("/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:"
                                  "/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu")
        browser = await p.chromium.launch(env=env)
        problems = []

        # ── 1) 기본(전체 보기) · ?set=1 · ?set=2 모바일 390×844 ──
        for tag, param, name in [("all", None, "all"), ("set1", 1, "set1"), ("set2", 2, "set2")]:
            ctx = await browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                            has_touch=True, is_mobile=True, color_scheme="light")
            page = await ctx.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
            page.on("console", lambda m: errors.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
            url = with_set(TARGET, param)
            await page.goto(url, wait_until="load")
            await page.wait_for_timeout(700)
            if param is None:
                await warm(page)
            else:
                # ?set=N 진입 직후: 세트 탭 자리로 스크롤됐는지 먼저 확인
                await page.wait_for_timeout(400)
            st = await state_report(page, f"mobile {tag}")
            await page.screenshot(path=os.path.join(OUT, f"{name}_01_entry.png"))

            # 세트 탭 줄(스크린샷)
            await page.eval_on_selector("#setTabsWrap", "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY, behavior:'instant'})")
            await page.wait_for_timeout(450)
            await page.screenshot(path=os.path.join(OUT, f"{name}_02_tabs_header.png"))

            if param is None:
                for sec, fname in [("#set-2 .set-head", "all_03_set2_header"), ("#set-3", "all_04_set3_soon")]:
                    await page.eval_on_selector(sec, "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 70, behavior:'instant'})")
                    await page.wait_for_timeout(400)
                    await page.screenshot(path=os.path.join(OUT, fname + ".png"))

            # 활성 패널 안의 카드들
            vis = st["visiblePanels"]
            for pset in vis:
                cards = await page.eval_on_selector_all(f'.set-panel[data-set="{pset}"] .card', "els=>els.map(e=>e.getAttribute('data-book'))")
                for bid in cards:
                    if bid not in ("02", "04", "08", "cb", "cb2"):
                        continue
                    sel = f'.set-panel[data-set="{pset}"] .card[data-book="{bid}"]'
                    await page.eval_on_selector(sel, "e=>e.scrollIntoView({block:'start'})")
                    await page.wait_for_timeout(250)
                    await page.eval_on_selector(sel, "e=>window.scrollBy(0,-90)")
                    await page.wait_for_timeout(350)
                    await page.screenshot(path=os.path.join(OUT, f"{name}_card_{bid}.png"))
            if param is None:
                await page.screenshot(path=os.path.join(OUT, f"{name}_00_full.png"), full_page=True)

            # ---- 자동 점검 ----
            if st["docScrollW"] > st["innerW"] + 1:
                problems.append(f"[{tag}] horizontal overflow {st['docScrollW']} > {st['innerW']}")
            if st["brokenImgs"]:
                problems.append(f"[{tag}] broken imgs {st['brokenImgs']}")
            if errors:
                problems.append(f"[{tag}] console errors {errors}")
            for t in st["tabs"]:
                if t["subRects"] != 1 or t["bRects"] != 1:
                    problems.append(f"[{tag}] tab wrap {t}")
            expect_active = "all" if param is None else str(param)
            if st["activeTab"] != expect_active:
                problems.append(f"[{tag}] activeTab {st['activeTab']} != {expect_active}")
            if param is not None:
                if st["visiblePanels"] != [str(param)]:
                    problems.append(f"[{tag}] visiblePanels {st['visiblePanels']}")
                if abs(st["tabsWrapTop"]) > 40:
                    problems.append(f"[{tag}] ?set={param} scroll landing off: tabsWrapTop={st['tabsWrapTop']}")
                if not st["activeTabVisible"]:
                    problems.append(f"[{tag}] active tab clipped in tab strip")

            # 탭 클릭 → 전환 + URL 동기화
            if tag == "all":
                await page.click('.set-tab[data-set="1"]')
                await page.wait_for_timeout(400)
                st2 = await page.evaluate("""() => ({q: location.search, act: (document.querySelector('.set-tab.is-active')||{}).getAttribute('data-set'),
                    vis: Array.from(document.querySelectorAll('.set-panel')).filter(p=>!p.hidden).map(p=>p.getAttribute('data-set'))})""")
                print("after click set1:", st2)
                if st2["act"] != "1" or st2["vis"] != ["1"] or "set=1" not in st2["q"]:
                    problems.append(f"[all] tab click failed: {st2}")
                # 세트 링크 복사 토스트
                await page.click('.js-copy-set[data-set="1"]')
                await page.wait_for_timeout(250)
                tst = await page.inner_text("#toast")
                print("set copy toast:", tst)
                await page.screenshot(path=os.path.join(OUT, "copy_set_toast.png"))
                if "세트 1" not in tst:
                    problems.append(f"[all] set copy toast: {tst}")
                # 전체 보기로 되돌리기
                await page.click('.set-tab[data-set="all"]')
                await page.wait_for_timeout(300)
                q = await page.evaluate("location.search")
                if "set=" in q:
                    problems.append(f"[all] back to all url: {q}")

            if tag == "all":
                # 링크 전수 점검
                links = await page.eval_on_selector_all("a[href]", "els=>els.map(e=>[e.textContent.replace(/\\s+/g,' ').trim(), e.getAttribute('href'), (e.getAttribute('target')||''), (e.getAttribute('rel')||'')])")
                print("--- links (all mode) ---")
                for t, h, tg, rl in links:
                    print(f"{t[:44]!r:48} -> {h} | target={tg} | rel={rl}")
                print("btn-buy:", await page.eval_on_selector_all(".btn-buy", "els=>els.map(e=>e.getAttribute('href')+' | '+e.textContent.trim())"))
                print("btn-pending:", await page.eval_on_selector_all(".btn-pending", "els=>els.length"))
                print("btn-amz:", await page.eval_on_selector_all(".btn-amz", "els=>els.map(e=>e.getAttribute('href'))"))
                print("btn-soon:", await page.eval_on_selector_all(".btn-soon", "els=>els.map(e=>e.textContent.trim())"))
                print("heroBuy:", await page.eval_on_selector("#heroBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
                print("qbBuy:", await page.eval_on_selector("#qbBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
                print("ctaBuy:", await page.eval_on_selector("#ctaBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
                print("heroNote:", await page.inner_text("#heroBuyNote"))
                # 하단 고정 바 링크 복사 토스트 (전체 보기 주소)
                await page.click(".qb-copy")
                await page.wait_for_timeout(250)
                print("qb copy toast:", await page.inner_text("#toast"))
            await ctx.close()

        # ── 2) 데스크톱 1280×900 ──
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1, color_scheme="light")
        page = await ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        page.on("console", lambda m: errors.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
        await page.goto(TARGET, wait_until="load")
        await warm(page)
        await page.screenshot(path=os.path.join(OUT, "d01_hero.png"))
        await page.eval_on_selector("#setTabsWrap", "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 20, behavior:'instant'})")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "d02_lineup_all.png"))
        await page.click('.set-tab[data-set="1"]')
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "d03_lineup_set1.png"))
        await page.click('.set-tab[data-set="2"]')
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "d04_lineup_set2.png"))
        st = await state_report(page, "desktop set2")
        if st["docScrollW"] > st["innerW"] + 1:
            problems.append("desktop horizontal overflow")
        if errors:
            problems.append(f"desktop console errors {errors}")
        await page.screenshot(path=os.path.join(OUT, "d05_lineup_set2_full.png"), full_page=True)
        await ctx.close()
        await browser.close()

        print("\n================ PROBLEMS ================")
        for x in problems:
            print(" -", x)
        print("PROBLEM_COUNT:", len(problems))


asyncio.run(main())
