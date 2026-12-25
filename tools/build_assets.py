# -*- coding: utf-8 -*-
"""《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지 — 이미지 자산 빌드

실행:
  cd /workspace/hoya-kkami-landing-kr/tools && python3 build_assets.py

원본(모두 기존 프로젝트 자산):
  - 1~5권 표지 : hoho-kkami-world/00_Project_Master/detail_page_kr/assets/cover_0N.jpg
  - 6~7권 표지 : 10_Book_06/output/2026-12-19-Book06-완성본-페이지/00_cover_front.jpg
                11_Book_07/output/2026-12-18-Book07-완성본-페이지/00_cover_front.jpg
  - 컬러링북   : detail_page_kr/assets/coloring_vol1_kr_cover.jpg (국내 유페이퍼판 한글 표지)
  - 민화 수록면: detail_page_kr/assets/p32_hojakdo_b05.jpg · p33_sipjangsaeng_b04.jpg
                · p34_chochungdo_b04.jpg · spread_b05_p4-5.jpg
  - 한지 배경  : detail_page_kr/build/build_detail_kr.py 의 make_hanji() 와 같은 방식으로 생성
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)                     # hoya-kkami-landing-kr/
ASSETS = os.path.join(SITE, "assets")
ROOT = "/workspace"
PROJ = os.path.join(ROOT, "hoho-kkami-world")
DP = os.path.join(PROJ, "00_Project_Master", "detail_page_kr", "assets")
FONTS = os.path.join(ROOT, "vocab", "fonts")

SOURCES = {
    "cover_01.jpg": os.path.join(DP, "cover_01.jpg"),
    "cover_02.jpg": os.path.join(DP, "cover_02.jpg"),
    "cover_03.jpg": os.path.join(DP, "cover_03.jpg"),
    "cover_04.jpg": os.path.join(DP, "cover_04.jpg"),
    "cover_05.jpg": os.path.join(DP, "cover_05.jpg"),
    "cover_06.jpg": os.path.join(PROJ, "10_Book_06/output/2026-12-19-Book06-완성본-페이지/00_cover_front.jpg"),
    "cover_07.jpg": os.path.join(PROJ, "11_Book_07/output/2026-12-18-Book07-완성본-페이지/00_cover_front.jpg"),
    "coloring_vol1.jpg": os.path.join(DP, "coloring_vol1_kr_cover.jpg"),
    # 2026-12-25 확정: 새 까미 표지 (Vol. 1·Vol. 2 국내 유페이퍼판 한글 표지)
    "coloring_vol1_kkami.jpg": os.path.join(PROJ, "coloring_book/vol_01/output/cover_kkami_fix/01_cover_front_kkami_fixed.png"),
    "coloring_vol2_kkami.jpg": os.path.join(PROJ, "coloring_book/vol_02/output/cover_kkami_fix/01b_vol02_kr_cover_upaper_kkami_fixed.png"),
    "p32_hojakdo_b05.jpg": os.path.join(DP, "p32_hojakdo_b05.jpg"),
    "p33_sipjangsaeng_b04.jpg": os.path.join(DP, "p33_sipjangsaeng_b04.jpg"),
    "p34_chochungdo_b04.jpg": os.path.join(DP, "p34_chochungdo_b04.jpg"),
    "spread_b05_p4-5.jpg": os.path.join(DP, "spread_b05_p4-5.jpg"),
}
SIZES = {
    "cover_01.jpg": 760, "cover_02.jpg": 760, "cover_03.jpg": 760, "cover_04.jpg": 760,
    "cover_05.jpg": 760, "cover_06.jpg": 760, "cover_07.jpg": 760,
    "coloring_vol1.jpg": 760,
    "coloring_vol1_kkami.jpg": 760, "coloring_vol2_kkami.jpg": 760,
    "p32_hojakdo_b05.jpg": 760, "p33_sipjangsaeng_b04.jpg": 760,
    "p34_chochungdo_b04.jpg": 760, "spread_b05_p4-5.jpg": 760,
}


def save_jpg(src, dst, width, quality=84):
    im = Image.open(src).convert("RGB")
    if im.size[0] > width:
        h = int(round(im.size[1] * width / im.size[0]))
        im = im.resize((width, h), Image.LANCZOS)
    im.save(dst, quality=quality, optimize=True, progressive=True)
    return im.size


def make_hanji(w, h, base, noise=1.25, blot=2.6, seed=11, vignette=0.0):
    """책과 같은 한지 질감 — 베이스 색 + 미세 노이즈 + 저주파 얼룩(+선택 비네트)."""
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w, 3), dtype=np.float32)
    a[:, :, 0], a[:, :, 1], a[:, :, 2] = base
    a += rng.normal(0, noise, (h, w, 1))
    small = rng.normal(0, 1.0, (24, 24, 1))
    blot_img = Image.fromarray(
        ((small - small.min()) / ((small.max() - small.min()) + 1e-9) * 255).astype(np.uint8)[:, :, 0]
    )
    blot_img = blot_img.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(min(w, h) * 0.02))
    b = (np.asarray(blot_img).astype(np.float32) - 128.0) / 128.0 * blot
    a += b[:, :, None]
    if vignette > 0:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        dx = (xx - w / 2) / (w / 2)
        dy = (yy - h / 2) / (h / 2)
        v = 1.0 - vignette * np.clip((dx * dx + dy * dy) / 2.0, 0, 1)
        a *= v[:, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def make_backgrounds():
    make_hanji(1100, 2200, (246, 239, 226), noise=1.25, blot=2.6, seed=11).save(
        os.path.join(ASSETS, "bg_cream.jpg"), quality=80, optimize=True, progressive=True
    )
    make_hanji(1100, 2200, (251, 247, 238), noise=1.15, blot=2.0, seed=17).save(
        os.path.join(ASSETS, "bg_ivory.jpg"), quality=80, optimize=True, progressive=True
    )
    make_hanji(1100, 2200, (30, 58, 47), noise=1.15, blot=2.2, seed=23, vignette=0.10).save(
        os.path.join(ASSETS, "bg_green.jpg"), quality=80, optimize=True, progressive=True
    )


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def make_og():
    """1200×630 공유 미리보기 — 크림 한지 + 제목 + 3권 표지 부채꼴."""
    W, H = 1200, 630
    bg = make_hanji(W, H, (246, 239, 226), noise=1.2, blot=2.4, seed=31).convert("RGBA")
    # 위·아래 딥그린 띠
    d = ImageDraw.Draw(bg)
    d.rectangle([0, 0, W, 54], fill=(30, 58, 47, 255))
    d.rectangle([0, H - 46, W, H], fill=(30, 58, 47, 255))
    d.text((W // 2, 27), "HOYA & KKAMI'S LITTLE WORLD  ◆  호야와 까미의 작은 세상",
           font=font("NotoSansKR-500.ttf", 17), fill=(234, 219, 192, 255), anchor="mm")
    d.text((W // 2, H - 23), "Little Adventures, Big Hearts  ·  지은이 이윤정 Lee Yun-jung",
           font=font("NotoSansKR-400.ttf", 15), fill=(234, 219, 192, 255), anchor="mm")

    # 왼쪽 텍스트
    x = 76
    d.text((x, 118), "K-CULTURE BILINGUAL PICTURE BOOK SERIES",
           font=font("NotoSansKR-500.ttf", 17), fill=(184, 139, 74, 255))
    f66 = font("NotoSerifKR-700.ttf", 66)
    d.text((x, 158), "영어로 읽고,", font=f66, fill=(30, 58, 47, 255))
    # '한국의 멋'만 웜 테라코타로 강조
    d.text((x, 238), "한국의 멋", font=f66, fill=(200, 92, 60, 255))
    w_mut = d.textlength("한국의 멋", font=f66)
    d.text((x + w_mut, 238), "을 만나요", font=f66, fill=(30, 58, 47, 255))

    d.line([x, 338, x + 110, 338], fill=(184, 139, 74, 255), width=2)
    d.text((x, 354), "한·영 이중언어 그림동화 1~7권",
           font=font("NotoSansKR-500.ttf", 26), fill=(43, 38, 34, 255))
    d.text((x, 395), "& 《호야와 친구들》 컬러링북 Vol. 1",
           font=font("NotoSansKR-500.ttf", 23), fill=(78, 68, 57, 255))
    d.text((x, 438), "국내 유페이퍼 4,900원 · 해외 Amazon KDP",
           font=font("NotoSansKR-400.ttf", 21), fill=(78, 68, 57, 255))
    d.text((x, 520), "만 3~5세  ·  책 뒤 조선 민화 수록  ·  국립중앙박물관 공공누리 제1유형",
           font=font("NotoSansKR-400.ttf", 18), fill=(148, 104, 47, 255))

    # 오른쪽 표지 3장 (4·3·5)
    def card(name, size, angle, cx, cy, z=None):
        im = Image.open(os.path.join(ASSETS, name)).convert("RGB").resize((size, size), Image.LANCZOS)
        matted = Image.new("RGBA", (size + 16, size + 16), (255, 253, 248, 255))
        matted.paste(im, (8, 8))
        ImageDraw.Draw(matted).rectangle([0, 0, size + 15, size + 15], outline=(126, 98, 52, 200), width=2)
        rot = matted.rotate(angle, resample=Image.BICUBIC, expand=True)
        # 그림자
        sh = Image.new("RGBA", rot.size, (0, 0, 0, 0))
        sh.paste((60, 40, 15, 90), (0, 0), rot.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(8))
        bg.alpha_composite(sh, (cx - rot.size[0] // 2 + 8, cy - rot.size[1] // 2 + 14))
        bg.alpha_composite(rot, (cx - rot.size[0] // 2, cy - rot.size[1] // 2))

    card("cover_03.jpg", 235, 9, 862, 335)
    card("cover_05.jpg", 235, -9, 1112, 335)
    card("cover_04.jpg", 280, 0, 985, 325)

    bg.convert("RGB").save(os.path.join(SITE, "og.jpg"), quality=90, optimize=True, progressive=True)


def main():
    os.makedirs(ASSETS, exist_ok=True)
    for name, src in SOURCES.items():
        if not os.path.exists(src):
            print("MISSING", src)
            continue
        wh = save_jpg(src, os.path.join(ASSETS, name), SIZES[name])
        print("ok", name, wh)
    make_backgrounds()
    make_og()
    print("done:", sorted(os.listdir(ASSETS)))


if __name__ == "__main__":
    main()
