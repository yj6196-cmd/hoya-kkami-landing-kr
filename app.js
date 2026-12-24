/* 《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지 — data/books.js 를 읽어
   시리즈 라인업 카드와 구매 버튼을 그리고, 대표 구매 버튼·링크 복사를 연결합니다. */
(function () {
  'use strict';

  var D = window.HOYA_DATA;
  if (!D || !Array.isArray(D.books)) return;
  var books = D.books;

  function $(s, r) { return (r || document).querySelector(s); }
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function amz(asin) { return 'https://www.amazon.com/dp/' + encodeURIComponent(asin); }
  function isSale(b) { return !!(b.kr && b.kr.status === 'sale' && b.kr.url); }
  function bookName(b) {
    var n = String(b.no || '').replace(/^0+/, '');
    return b.id === 'cb' ? '컬러링북 《' + b.ko + '》' : n + '권 《' + b.ko + '》';
  }

  /* ── 국내(유페이퍼) 버튼 ── */
  function krHtml(b) {
    var price = (b.kr && b.kr.price) || '4,900원';
    if (isSale(b)) {
      return '<a class="btn-buy" href="' + esc(b.kr.url) + '" target="_blank" rel="noopener">' +
        '유페이퍼 구매 · ' + esc(price) + ' <span aria-hidden="true">↗</span></a>';
    }
    return '<span class="btn-pending" aria-label="유페이퍼 승인 대기 중">' +
      '<span class="dot" aria-hidden="true"></span>유페이퍼 승인 대기 중</span>';
  }

  /* ── 해외(Amazon) 버튼 ── */
  function amzHtml(b) {
    var out = '';
    if (b.kindle && b.kindle.asin) {
      out += '<a class="btn-amz" href="' + esc(amz(b.kindle.asin)) + '" target="_blank" rel="noopener" ' +
        'aria-label="' + esc(bookName(b) + ' Amazon Kindle 영어판 구매') + '">' +
        '<b>Amazon Kindle</b> <small>' + esc(b.kindle.price || '') + '</small> <span class="arr" aria-hidden="true">↗</span></a>';
    }
    if (b.paperback && b.paperback.asin) {
      out += '<a class="btn-amz" href="' + esc(amz(b.paperback.asin)) + '" target="_blank" rel="noopener" ' +
        'aria-label="' + esc(bookName(b) + ' Amazon 종이책 Paperback 구매') + '">' +
        '<b>Amazon Paperback</b> <small>' + esc(b.paperback.price || '') + '</small> <span class="arr" aria-hidden="true">↗</span></a>';
    } else if (b.paperback && b.paperback.status === 'soon') {
      out += '<span class="btn-soon">Amazon Paperback · ' + esc(b.paperback.label || 'Coming Soon') + '</span>';
    } else if (b.paperback && b.paperback.status === 'preparing') {
      out += '<span class="btn-soon muted">Amazon Paperback · ' + esc(b.paperback.label || '준비 중') + '</span>';
    }
    return out;
  }

  function cardHtml(b) {
    var fit = b.coverFit === 'contain' ? ' fit-contain' : '';
    var h = '';
    h += '<article class="card" data-book="' + esc(b.id) + '" aria-labelledby="bk-' + esc(b.id) + '">';
    h += '  <div class="card-main">';
    h += '    <div class="card-cover' + fit + '"><img src="' + esc(b.cover) + '" alt="' + esc(bookName(b) + ' 표지') + '" loading="lazy" width="760" height="760"></div>';
    h += '    <div class="card-head">';
    h += '      <div class="chips"><span class="chip-no">' + esc(b.no) + '</span><span class="chip-theme">' + esc(b.theme + ' · ' + b.themeEn) + '</span></div>';
    h += '      <h3 id="bk-' + esc(b.id) + '">' + esc(b.ko) + '</h3>';
    h += '      <p class="en">' + esc(b.en) + '</p>';
    h += '      <p class="desc">' + esc(b.desc) + '</p>';
    if (b.meta) h += '      <p class="meta">' + esc(b.meta) + '</p>';
    if (b.preview) h += '      <a class="preview" href="' + esc(b.preview) + '" target="_blank" rel="noopener">전용 웹서고에서 플립북 미리보기 <span aria-hidden="true">→</span></a>';
    h += '    </div>';
    h += '  </div>';
    h += '  <div class="buy">';
    h += '    <div class="buy-row"><span class="buy-label">국내 · 유페이퍼</span><div class="buy-btns">' + krHtml(b) + '</div></div>';
    h += '    <div class="buy-row"><span class="buy-label">해외 · Amazon</span><div class="buy-btns">' + amzHtml(b) + '</div></div>';
    h += '  </div>';
    h += '</article>';
    return h;
  }

  var grid = $('#bookGrid');
  if (grid) grid.innerHTML = books.map(cardHtml).join('');

  /* ── 대표 구매 버튼(히어로 · 하단 CTA · 고정 바): 판매 중인 첫 권으로 연결 ── */
  var sale = books.filter(isSale);
  var heroBuy = $('#heroBuy'), ctaBuy = $('#ctaBuy'), qbBuy = $('#qbBuy'), heroNote = $('#heroBuyNote');
  var prices = document.querySelectorAll('#heroBuyPrice, #ctaBuyPrice, #qbBuyPrice');
  if (sale.length) {
    var first = sale[0];
    var price = first.kr.price || '4,900원';
    [heroBuy, ctaBuy, qbBuy].forEach(function (el) { if (el) el.setAttribute('href', first.kr.url); });
    prices.forEach(function (el) { el.textContent = price; });
    if (heroNote) {
      var extra = sale.length > 1 ? ' 외 ' + (sale.length - 1) + '권' : '';
      heroNote.innerHTML = '지금 국내 판매 중 — <b>' + esc(bookName(first)) + extra + '</b>';
    }
    if (qbBuy) qbBuy.setAttribute('aria-label', '유페이퍼에서 ' + bookName(first) + ' 구매 · ' + price);
  } else {
    [heroBuy, ctaBuy, qbBuy].forEach(function (el) { if (el) el.hidden = true; });
    if (heroNote) heroNote.textContent = '국내 유페이퍼 판매를 준비하고 있어요. 전용 웹서고에서 플립북을 먼저 만나 보세요.';
  }

  /* ── 링크 복사 ── */
  var toast = $('#toast');
  var toastTimer = null;
  function showToast(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2200);
  }
  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.top = '-1000px'; ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function copyLink() {
    var url = location.href.split('#')[0];
    function done(ok) {
      showToast(ok ? '링크를 복사했어요!' : '주소창의 링크를 직접 복사해 주세요');
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(url).then(function () { done(true); }, function () { done(legacyCopy(url)); });
    } else {
      done(legacyCopy(url));
    }
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('.js-copy') : null;
    if (t) { e.preventDefault(); copyLink(); }
  });
})();
