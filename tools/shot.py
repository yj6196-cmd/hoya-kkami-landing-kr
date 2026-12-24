# -*- coding: utf-8 -*-
"""《호야와 까미의 작은 세상》 랜딩 페이지 렌더 검증 + 스크린샷.
사용:
  LD_LIBRARY_PATH=/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu \
    python3 shot.py <URL or file path> <out dir>
"""
import asyncio
import os
import sys
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
TARGET = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SITE, "index.html")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join("/workspace/downloads", "hoya-kkami-landing-verify")
if not (TARGET.startswith("http") or TARGET.startswith("file:")):
    TARGET = "file://" + os.path.abspath(TARGET)
os.makedirs(OUT, exist_ok=True)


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
        await page.wait_for_timeout(120)
    await page.wait_for_function("Array.from(document.images).every(i=>i.complete)", timeout=15000)
    await page.evaluate("window.scrollTo(0,0)")
    await page.wait_for_timeout(600)


async def main():
    async with async_playwright() as p:
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = ("/workspace/.local/browser-libs/usr/lib/x86_64-linux-gnu:"
                                  "/workspace/.local/lib/nspr/usr/lib/x86_64-linux-gnu")
        browser = await p.chromium.launch(env=env)

        # ── 모바일 390×844 ──
        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                        has_touch=True, is_mobile=True, color_scheme="light")
        page = await ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        page.on("console", lambda m: errors.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
        await page.goto(TARGET, wait_until="load")
        await warm(page)
        await page.screenshot(path=os.path.join(OUT, "m01_hero_top.png"))
        await page.evaluate("window.scrollTo(0, 520)")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "m02_hero_books.png"))
        for sec, name in [("#why", "m03_why"), ("#minhwa", "m04_minhwa"), ("#lineup", "m05_lineup_top"),
                          ("#info", "m06_info"), (".cta", "m07_cta")]:
            await page.eval_on_selector(sec, "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 8, behavior:'instant'})")
            await page.wait_for_timeout(450)
            await page.screenshot(path=os.path.join(OUT, name + ".png"))
        # 라인업 카드 개별
        cards = await page.eval_on_selector_all(".card", "els=>els.map(e=>e.getAttribute('data-book'))")
        print("cards:", cards)
        for bid in ["02", "04", "07", "cb"]:
            await page.eval_on_selector(f'.card[data-book="{bid}"]', "e=>e.scrollIntoView({block:'center'})")
            await page.wait_for_timeout(450)
            await page.eval_on_selector(f'.card[data-book="{bid}"]', "e=>e.scrollIntoView({block:'center'})")
            await page.wait_for_timeout(450)
            await page.screenshot(path=os.path.join(OUT, f"m05_card_{bid}.png"))
        # 모바일 전체 페이지
        await page.evaluate("window.scrollTo(0,0)")
        await page.wait_for_timeout(300)
        await page.screenshot(path=os.path.join(OUT, "m00_full.png"), full_page=True)

        print("overflowX mobile:", await page.evaluate("document.documentElement.scrollWidth + ' vs ' + window.innerWidth"))
        print("cards count:", len(cards))
        links = await page.eval_on_selector_all("a[href]", "els=>els.map(e=>[e.textContent.replace(/\\s+/g,' ').trim(), e.getAttribute('href'), (e.getAttribute('target')||''), (e.getAttribute('rel')||'')])")
        print("--- links ---")
        for t, h, tg, rl in links:
            print(f"{t[:48]!r:52} -> {h} | target={tg} | rel={rl}")
        print("buttons pending:", await page.eval_on_selector_all(".btn-pending", "els=>els.length"))
        print("buttons buy:", await page.eval_on_selector_all(".btn-buy", "els=>els.map(e=>e.getAttribute('href')+' | '+e.textContent.trim())"))
        print("buttons amazon:", await page.eval_on_selector_all(".btn-amz", "els=>els.map(e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim())"))
        print("soon badges:", await page.eval_on_selector_all(".btn-soon", "els=>els.map(e=>e.textContent.trim())"))
        print("hero buy:", await page.eval_on_selector("#heroBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
        print("hero note:", await page.inner_text("#heroBuyNote"))
        print("qb buy:", await page.eval_on_selector("#qbBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
        print("cta buy:", await page.eval_on_selector("#ctaBuy", "e=>e.getAttribute('href')+' | '+e.textContent.replace(/\\s+/g,' ').trim()"))
        # 링크 복사 동작
        await page.click(".qb-copy")
        await page.wait_for_timeout(300)
        print("toast:", await page.inner_text("#toast"))
        await page.screenshot(path=os.path.join(OUT, "m08_toast.png"))
        print("errors mobile:", errors)
        await ctx.close()

        # ── 데스크톱 1280×900 ──
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1, color_scheme="light")
        page = await ctx.new_page()
        errs2 = []
        page.on("pageerror", lambda e: errs2.append("pageerror: " + str(e)))
        page.on("console", lambda m: errs2.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
        await page.goto(TARGET, wait_until="load")
        await warm(page)
        await page.screenshot(path=os.path.join(OUT, "d01_hero.png"))
        await page.eval_on_selector("#lineup", "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY, behavior:'instant'})")
        await page.wait_for_timeout(600)
        await page.screenshot(path=os.path.join(OUT, "d02_lineup.png"))
        await page.eval_on_selector("#info", "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY, behavior:'instant'})")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "d03_info.png"))
        await page.eval_on_selector(".cta", "e=>window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 40, behavior:'instant'})")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "d04_cta.png"))
        await page.screenshot(path=os.path.join(OUT, "d00_full.png"), full_page=True)
        print("overflowX desktop:", await page.evaluate("document.documentElement.scrollWidth + ' vs ' + window.innerWidth"))
        print("errors desktop:", errs2)
        await ctx.close()
        await browser.close()


asyncio.run(main())
