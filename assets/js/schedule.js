/* ==========================================================================
   기수별 교육 일정 — 'BPM TTC Schedule' 구글 시트에서 대표 승인된 일정만 불러온다.

   · 시트 탭: BPM HQ(서울역) · 강북 · 서초 · Bangkok · Jakarta · workshop
   · 웹 앱(Apps Script doGet)이 승인된 기수만 JSON으로 내보낸다. 시작일 순으로 정렬돼 온다.
   · 불러오기에 실패하면 index.html 에 직접 쓴 카드가 그대로 남는다 (검색 로봇·JS 꺼진 경우도 동일).
   · 해외 센터는 일정만 보여 주고 신청 버튼을 달지 않는다.
   ========================================================================== */
(function () {
  'use strict';

  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbwfi_6aeQRc5vBVGows4MKukjSX1t840wvxD2j8PRCmsIeGm6qdXuxoQ6ieZWzPPnuLrQ/exec';

  // 상세 모집 페이지가 있는 기수 (없으면 신청 페이지로 연결)
  var RECRUIT_PAGES = { 79: './recruit-79.html' };
  // 카드 사진이 있는 기수
  var INTAKE_IMAGES = { 79: './assets/img/intake-79.jpg?v=103', 80: './assets/img/intake-80.jpg?v=106', 81: './assets/img/intake-81.jpg?v=105', 82: './assets/img/intake-82.jpg?v=105' };

  var FLAGS = { 'BPM HQ': 'kr', '강북': 'kr', '서초': 'kr', 'Bangkok': 'th', 'Jakarta': 'id' };
  var FLAG_LABEL = { kr: '대한민국', th: '태국', id: '인도네시아' };
  var STATUS_CLASS = { '모집중': 'status--open', '마감': 'status--closed', '진행중': 'status--waiting', '종료': 'status--closed' };

  var grid = document.querySelector('#schedule .intakes');
  if (!grid || !window.fetch) return;

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function pad(n) { return (n < 10 ? '0' : '') + n; }

  /** 시작일(YYYY-MM-DD)과 마지막 일정('6월 5일')으로 '2027.02.13 ~ 06.05' */
  function period(it) {
    if (!it.start) return '';
    var p = it.start.split('-');
    var out = p[0] + '.' + p[1] + '.' + p[2];
    var last = it.schedule && it.schedule.length ? it.schedule[it.schedule.length - 1].date : '';
    var md = lastDay(last);
    if (md) {
      var mm = md[0], sm = +p[1];
      var y = +p[0] + (mm < sm ? 1 : 0);
      out += ' ~ ' + (y !== +p[0] ? y + '.' : '') + pad(mm) + '.' + pad(md[1]);
    }
    return out;
  }

  // "5월 8, 9일" / "March 27,28" / "Mar 27" → [월, 마지막 날]
  var MONTHS = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'];
  function lastDay(text) {
    var t = String(text), mm = null, m = t.match(/(\d{1,2})\s*월/);
    if (m) { mm = +m[1]; t = t.slice(m.index + m[0].length); }
    else {
      m = t.match(/([A-Za-z]{3})[A-Za-z]*\.?/);
      if (m && MONTHS.indexOf(m[1].toLowerCase()) >= 0) { mm = MONTHS.indexOf(m[1].toLowerCase()) + 1; t = t.slice(m.index + m[0].length); }
    }
    var days = t.match(/\d{1,2}/g);
    return mm && days ? [mm, +days[days.length - 1]] : null;
  }

  function cohortNo(title) {
    var m = String(title).match(/^(\d+)\s*기/);
    return m ? +m[1] : null;
  }

  function metaRow(dl, label, value, flag) {
    if (!value) return;
    var d = el('div');
    d.appendChild(el('dt', null, label));
    var dd = el('dd');
    if (flag) {
      var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      svg.setAttribute('class', 'flag');
      svg.setAttribute('role', 'img');
      svg.setAttribute('aria-label', FLAG_LABEL[flag]);
      var use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
      use.setAttribute('href', '#flag-' + flag);
      svg.appendChild(use);
      dd.appendChild(svg);
    }
    dd.appendChild(document.createTextNode(value));
    d.appendChild(dd);
    dl.appendChild(d);
  }

  function card(it) {
    var no = cohortNo(it.title);
    var art = el('article', 'intake');

    if (no && INTAKE_IMAGES[no]) {
      var img = el('img', 'photo-slot--wide');
      img.src = INTAKE_IMAGES[no];
      img.alt = no + '기 BPM 지도자 과정';
      img.width = 1200; img.height = 750;
      img.loading = 'lazy'; img.decoding = 'async';
      art.appendChild(img);
    }

    var body = el('div', 'intake__body');
    var top = el('div', 'intake__top');
    top.appendChild(el('h3', 'intake__no', no ? no + '기' : it.title));
    if (!it.overseas && it.status) {
      top.appendChild(el('span', 'status ' + (STATUS_CLASS[it.status] || 'status--soon'), it.status));
    }
    body.appendChild(top);
    body.appendChild(el('p', 'intake__course', 'BPM 지도자 과정'));

    var dl = el('dl', 'intake__meta');
    metaRow(dl, '교육기간', period(it));
    metaRow(dl, '요일·시간', it.time);
    metaRow(dl, '장소', it.centerName, FLAGS[it.center]);
    if (!it.overseas && it.capacity) metaRow(dl, '정원', /^\d+$/.test(it.capacity) ? it.capacity + '명' : it.capacity);
    body.appendChild(dl);

    if (it.schedule && it.schedule.length) {
      var det = el('details', 'disclosure intake__plan');
      det.appendChild(el('summary', 'disclosure__summary', '모듈별 일정 보기'));
      var ul = el('ul', 'intake__plan-list');
      it.schedule.forEach(function (s) {
        var li = el('li');
        li.appendChild(el('span', 'intake__plan-label', s.label));
        li.appendChild(el('span', 'intake__plan-date', s.date));
        ul.appendChild(li);
      });
      det.appendChild(ul);
      body.appendChild(det);
    }

    if (!it.overseas) {
      var a = el('a', 'btn btn--primary btn--block btn--sm');
      if (no && RECRUIT_PAGES[no]) { a.href = RECRUIT_PAGES[no]; a.textContent = '세부일정 보기'; }
      else { a.href = './apply.html'; a.textContent = '교육 신청하기'; }
      body.appendChild(a);
    }

    art.appendChild(body);
    return art;
  }

  function workshops(list) {
    if (!list || !list.length) return;
    var box = el('div', 'workshops');
    box.appendChild(el('h3', 'table-title', '워크숍 · 특강'));
    var ul = el('ul', 'intake__plan-list workshops__list');
    list.forEach(function (w) {
      var li = el('li');
      li.appendChild(el('span', 'intake__plan-label', [w.date, w.title].filter(Boolean).join(' · ')));
      var info = [w.type, w.center, w.time, w.instructor].filter(Boolean).join(' · ');
      li.appendChild(el('span', 'intake__plan-date', info));
      ul.appendChild(li);
    });
    box.appendChild(ul);
    grid.parentNode.insertBefore(box, grid.nextSibling);
  }

  function render(data) {
    if (!data || !data.intakes || !data.intakes.length) return false;   // 승인된 기수가 없으면 기존 카드 유지
    var frag = document.createDocumentFragment();
    data.intakes.forEach(function (it) { frag.appendChild(card(it)); });
    grid.innerHTML = '';
    grid.appendChild(frag);
    grid.setAttribute('data-source', 'sheet');
    var old = grid.parentNode.querySelector('.workshops');
    if (old) old.parentNode.removeChild(old);
    workshops(data.workshops);
    return true;
  }

  // 지난번 받은 일정을 먼저 보여 준다 (Apps Script 응답이 몇 초 걸림). 그다음 새로 받아 바꾼다.
  var KEY = 'bpm_schedule_v1';
  var cachedText = null;
  try { cachedText = localStorage.getItem(KEY); if (cachedText) render(JSON.parse(cachedText)); } catch (e) { /* 저장소 사용 불가 */ }

  var ctrl = window.AbortController ? new AbortController() : null;
  var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);

  fetch(ENDPOINT, ctrl ? { signal: ctrl.signal } : {})
    .then(function (r) { return r.ok ? r.text() : null; })
    .then(function (text) {
      clearTimeout(timer);
      if (!text || text === cachedText) return;
      var data = JSON.parse(text);
      if (!data || !data.intakes) return;
      try { localStorage.setItem(KEY, text); } catch (e) { /* 무시 */ }
      if (!render(data) && cachedText) location.reload();   // 승인 취소로 목록이 비면 원래 카드로
    })
    .catch(function () { clearTimeout(timer); /* 기존 카드 유지 */ });
})();
