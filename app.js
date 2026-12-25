/* 《호야와 까미의 작은 세상》 국내 클릭형 랜딩 페이지 — data/books.js 를 읽어
   「5세트(동화 4권 + 컬러링북 1권)」 탭·세트 헤더·카드·구매 버튼을 그리고,
   ?set=N 바로가기·세트 링크 복사·대표 구매 버튼·링크 복사를 연결합니다. */
(function () {
  'use strict';

  var D = window.HOYA_DATA;
  if (!D || !Array.isArray(D.books)) return;
  var books = D.books;

  var CANONICAL = 'https://hoya-kkami-landing-kr.vercel.app/';
  var SERIES = D.series || {};
  var SET_SIZE = Number(SERIES.setSize) || 4;
  var TOTAL_SETS = Number(SERIES.totalSets) || Math.max(5, Math.ceil((Number(SERIES.totalBooks) || 20) / SET_SIZE));

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function amz(asin) { return 'https://www.amazon.com/dp/' + encodeURIComponent(asin); }
  function isSale(b) { return !!(b.kr && b.kr.status === 'sale' && b.kr.url); }
  function isPublished(b) { return b.published !== false; }
  function isColoring(b) { return b.type === 'coloring' || b.id === 'cb' || /^cb/i.test(String(b.id || '')); }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function bookNo(b) {
    if (isColoring(b)) return null;
    var n = parseInt(b.no, 10);
    return isNaN(n) ? null : n;
  }
  function setOf(b) {
    if (b.set) return parseInt(b.set, 10);
    if (isColoring(b)) return parseInt(b.vol, 10) || 1;
    var n = bookNo(b) || parseInt(b.id, 10) || 1;
    return Math.ceil(n / SET_SIZE);
  }
  function bookName(b) {
    if (isColoring(b)) return b.ko;
    var n = String(b.no || '').replace(/^0+/, '');
    return n + '권 《' + b.ko + '》';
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

  /* ── 아직 출간 전인 권: 「출간 준비 중」 자리 표시 카드 ── */
  function upcomingCoverHtml(b) {
    if (b.cover) {
      var fit = b.coverFit === 'contain' ? ' fit-contain' : '';
      return '<div class="card-cover' + fit + ' is-upcoming"><img src="' + esc(b.cover) + '" alt="' + esc(bookName(b) + ' 표지') + '" loading="lazy" width="760" height="1086"></div>';
    }
    return '<div class="card-cover ph" aria-hidden="true"><span>' + esc(b.no || '') + '</span></div>';
  }
  function upcomingHtml(b) {
    var h = '';
    h += '<article class="card card-upcoming" data-book="' + esc(b.id) + '" aria-labelledby="bk-' + esc(b.id) + '">';
    h += '  <div class="card-main">';
    h += upcomingCoverHtml(b);
    h += '    <div class="card-head">';
    h += '      <div class="chips"><span class="chip-no">' + esc(b.no) + '</span>' +
      (b.theme ? '<span class="chip-theme">' + esc(b.theme + (b.themeEn ? ' · ' + b.themeEn : '')) + '</span>' : '') +
      '<span class="chip-coming">출간 준비 중</span></div>';
    h += '      <h3 id="bk-' + esc(b.id) + '">' + esc(b.ko) + '</h3>';
    h += '      <p class="en">' + esc(b.en) + '</p>';
    if (b.desc) h += '      <p class="desc">' + esc(b.desc) + '</p>';
    if (b.meta) h += '      <p class="meta">' + esc(b.meta) + '</p>';
    h += '    </div>';
    h += '  </div>';
    h += '  <div class="buy">';
    h += '    <div class="buy-row"><span class="buy-label">출간 준비 중</span><div class="buy-btns"><span class="btn-soon muted">곧 만나요 · 구매 링크가 열리면 여기에 표시돼요</span></div></div>';
    h += '  </div>';
    h += '</article>';
    return h;
  }

  /* ── 세트 묶음 (books.js 만 고치면 자동 확장) ── */
  var bySet = {};
  books.forEach(function (b) {
    var s = setOf(b);
    if (!(s >= 1)) return;
    (bySet[s] = bySet[s] || []).push(b);
  });
  var maxSet = 0;
  Object.keys(bySet).forEach(function (k) { maxSet = Math.max(maxSet, Number(k)); });
  var SET_COUNT = Math.max(TOTAL_SETS, maxSet);

  function setInfo(n) {
    var list = (bySet[n] || []).slice().sort(function (a, b) {
      var ac = isColoring(a) ? 1 : 0, bc = isColoring(b) ? 1 : 0;
      if (ac !== bc) return ac - bc;
      return (bookNo(a) || 99) - (bookNo(b) || 99);
    });
    var lo = (n - 1) * SET_SIZE + 1, hi = n * SET_SIZE;
    var coloring = null;
    list.forEach(function (b) { if (isColoring(b) && !coloring) coloring = b; });
    var vol = coloring ? (parseInt(coloring.vol, 10) || n) : n;
    return {
      n: n,
      list: list,
      range: (lo === hi ? String(lo) : lo + '~' + hi) + '권',
      vol: vol,
      coloring: coloring,
      hasLive: list.some(isPublished),
      live: list.filter(isPublished),
      upcoming: list.filter(function (b) { return !isPublished(b); })
    };
  }
  var SETS = [];
  for (var si = 1; si <= SET_COUNT; si++) SETS.push(setInfo(si));

  /* ── 세트 탭 · 세트 패널 렌더 ── */
  var tabsEl = $('#setTabs');
  var panelsEl = $('#setPanels');
  var tabsWrap = $('#setTabsWrap');

  function linkIcon() {
    return '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>';
  }

  function tabHtml(s) {
    var sub = s.hasLive ? (s.range + ' + Vol. ' + s.vol) : '예정';
    return '<button class="set-tab' + (s.hasLive ? '' : ' is-upcoming') + '" type="button" role="tab" id="tab-set-' + s.n + '"' +
      ' data-set="' + s.n + '" aria-selected="false" tabindex="-1" aria-controls="set-' + s.n + '">' +
      '<b>세트 ' + s.n + '</b><span class="st-sub">' + esc(sub) + '</span></button>';
  }

  function setHeadHtml(s) {
    var volName = '컬러링북 Vol. ' + s.vol;
    var kickerChip = '';
    var pairChip = '';
    if (!s.hasLive) kickerChip = '<span class="set-chip">곧 만나요</span>';
    else if (s.coloring && !isPublished(s.coloring)) pairChip = '<span class="set-chip">출간 준비 중</span>';
    var h = '<header class="set-head' + (s.hasLive ? '' : ' is-soon') + '">';
    h += '<div class="set-head-main">';
    h += '<p class="set-kicker"><span class="sk-no">SET ' + pad2(s.n) + '</span><i aria-hidden="true">◆</i>' +
      '<span class="sk-name">' + esc(s.range) + ' + 컬러링북 Vol. ' + s.vol + '</span>' + kickerChip + '</p>';
    h += '<p class="set-pair">이 세트와 함께 칠하는 <b>' + esc(volName) + '</b>' + pairChip + '</p>';
    h += '</div>';
    h += '<button class="set-copy js-copy-set" type="button" data-set="' + s.n + '" aria-label="세트 ' + s.n + ' 링크 복사">' +
      linkIcon() + '이 세트 링크 복사</button>';
    h += '</header>';
    return h;
  }

  function setPanelHtml(s) {
    var h = '<section class="set-panel' + (s.hasLive ? '' : ' is-soon') + '" id="set-' + s.n + '" data-set="' + s.n + '" role="tabpanel" aria-labelledby="tab-set-' + s.n + '">';
    h += setHeadHtml(s);
    if (s.hasLive) {
      h += '<div class="lineup-grid">' + s.list.map(function (b) {
        return isPublished(b) ? cardHtml(b) : upcomingHtml(b);
      }).join('') + '</div>';
    } else {
      h += '<div class="set-soon-box"><p><b>곧 만나요!</b> 세트 ' + s.n + '은 ' + esc(s.range) + '과 컬러링북 Vol. ' + s.vol +
        '으로 준비 중이에요.<br>새 권이 나오는 대로 이곳에 카드와 구매 버튼이 자동으로 열려요.</p></div>';
    }
    h += '</section>';
    return h;
  }

  if (tabsEl) {
    tabsEl.innerHTML = '<button class="set-tab" type="button" role="tab" id="tab-set-all" data-set="all" aria-selected="true" tabindex="0">전체 보기</button>' +
      SETS.map(tabHtml).join('');
  }
  if (panelsEl) panelsEl.innerHTML = SETS.map(setPanelHtml).join('');

  /* ── 세트 탭 전환 · URL(?set=N) 동기화 ── */
  function getParamSet() {
    try {
      var p = new URLSearchParams(location.search).get('set');
      if (p == null) return null;
      if (String(p).toLowerCase() === 'all' || p === '') return 'all';
      var n = parseInt(p, 10);
      return (n >= 1 && n <= SET_COUNT) ? String(n) : 'all';
    } catch (e) { return null; }
  }

  function scrollToSet() {
    if (!tabsWrap) return;
    var y = tabsWrap.getBoundingClientRect().top + (window.pageYOffset || document.documentElement.scrollTop);
    try { window.scrollTo({ top: Math.max(0, Math.round(y)), behavior: 'instant' }); }
    catch (e) { window.scrollTo(0, Math.max(0, Math.round(y))); }
  }

  var currentSet = 'all';

  function syncUrl(v) {
    try {
      var url = new URL(location.href);
      if (v === 'all') url.searchParams.delete('set'); else url.searchParams.set('set', v);
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    } catch (e) { /* file:// 등에서 막혀도 화면 전환은 그대로 */ }
  }

  function applySet(val, opts) {
    opts = opts || {};
    var v = String(val == null ? 'all' : val);
    if (v !== 'all') {
      var n = parseInt(v, 10);
      if (!(n >= 1 && n <= SET_COUNT)) v = 'all'; else v = String(n);
    }
    currentSet = v;
    $$('.set-tab', tabsEl || document).forEach(function (t) {
      var on = t.getAttribute('data-set') === v;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    $$('.set-panel', panelsEl || document).forEach(function (p) {
      p.hidden = !(v === 'all' || p.getAttribute('data-set') === v);
    });
    /* 탭 줄이 넘칠 때(모바일) 선택한 탭이 가운데 오도록 가로 스크롤 */
    if (tabsEl) {
      if (v === 'all') {
        tabsEl.scrollLeft = 0;
      } else {
        var act = $('.set-tab.is-active', tabsEl);
        if (act) {
          try {
            var ar = act.getBoundingClientRect(), tr = tabsEl.getBoundingClientRect();
            tabsEl.scrollLeft += (ar.left + ar.width / 2) - (tr.left + tr.width / 2);
          } catch (e) { /* noop */ }
        }
      }
      updateTabFade();
    }
    if (opts.url !== false) syncUrl(v);
  }

  function updateTabFade() {
    if (!tabsEl || !tabsWrap) return;
    var over = tabsEl.scrollWidth > tabsEl.clientWidth + 1;
    var atEnd = tabsEl.scrollLeft + tabsEl.clientWidth >= tabsEl.scrollWidth - 2;
    tabsWrap.classList.toggle('has-overflow', over);
    tabsWrap.classList.toggle('at-end', !over || atEnd);
  }
  if (tabsEl) {
    tabsEl.addEventListener('scroll', updateTabFade, { passive: true });
    window.addEventListener('resize', updateTabFade);
  }

  if (tabsEl) {
    tabsEl.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('.set-tab') : null;
      if (!t) return;
      applySet(t.getAttribute('data-set'));
      scrollToSet();
    });
    tabsEl.addEventListener('keydown', function (e) {
      var keys = { ArrowRight: 1, ArrowLeft: -1 };
      if (!(e.key in keys)) return;
      var list = $$('.set-tab', tabsEl);
      var i = list.indexOf(document.activeElement);
      if (i < 0) return;
      e.preventDefault();
      var next = list[(i + keys[e.key] + list.length) % list.length];
      next.focus();
      applySet(next.getAttribute('data-set'));
      scrollToSet();
    });
  }

  if (panelsEl) {
    panelsEl.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('.js-copy-set') : null;
      if (!t) return;
      e.preventDefault();
      var n = t.getAttribute('data-set');
      copyText(CANONICAL + '?set=' + n, '세트 ' + n + ' 링크를 복사했어요!');
    });
  }

  /* ── 첫 진입: ?set=N 이면 그 세트를 켜고 세트 자리로 스크롤 ── */
  var initialSet = getParamSet();
  if (initialSet != null) {
    applySet(initialSet, { url: false });
    var jump = function () { requestAnimationFrame(scrollToSet); };
    jump();
    if (document.fonts && document.fonts.ready && document.fonts.ready.then) {
      document.fonts.ready.then(jump);
    }
    window.addEventListener('load', function () { setTimeout(jump, 60); });
    setTimeout(jump, 350);
  } else {
    applySet('all', { url: false });
  }
  window.addEventListener('popstate', function () {
    var p = getParamSet();
    applySet(p == null ? 'all' : p, { url: false });
  });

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
  function copyText(text, okMsg) {
    function done(ok) {
      showToast(ok ? okMsg : '주소창의 링크를 직접 복사해 주세요');
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(legacyCopy(text)); });
    } else {
      done(legacyCopy(text));
    }
  }
  function copyLink() {
    var url = location.href.split('#')[0];
    copyText(url, '링크를 복사했어요!');
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('.js-copy') : null;
    if (t) { e.preventDefault(); copyLink(); }
  });
})();
