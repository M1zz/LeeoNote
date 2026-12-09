// 앱 기록, data/apps.json 을 읽어 data-app 이 붙은 자리에 숫자판을 그린다.
// 숫자는 scripts/update-app-stats.py 가 갱신하고, 이 파일은 손대지 않아도 된다.
// 값이 없는 칸은 조용히 빠진다. 없는 숫자를 지어내지 않기 위해서.
(function () {
  // 이 파일 옆의 ../data/apps.json. 어느 깊이의 페이지에서 불러도 같은 곳을 읽는다.
  var DATA = new URL('../data/apps.json', document.currentScript.src).href;
  var slots = document.querySelectorAll('.tool-stats[data-app]');
  if (!slots.length) return;

  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  };

  // 1200 → '1,200' / 10000 → '1만' / 12000 → '1.2만'
  function human(n) {
    if (n >= 10000) {
      var man = n / 10000;
      return (man >= 10 ? Math.round(man) : Math.round(man * 10) / 10) + '만';
    }
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }

  // '2020.12' → 몇 해째인지. 두 해가 안 됐으면 출시 연도를 말한다.
  function yearsSince(since) {
    var m = /^(\d{4})[.-](\d{2})$/.exec(String(since || ''));
    if (!m) return null;
    var y = +m[1], mo = +m[2], now = new Date();
    var n = now.getFullYear() - y + (now.getMonth() + 1 >= mo ? 1 : 0);
    return { year: y, nth: n >= 2 ? n : null };
  }

  // 리뷰가 이만큼은 모여야 별점과 리뷰 수를 말한다.
  // 한 명이 준 ★5 는 평점이 아니라 우연이다.
  var MIN_REVIEWS = 5;

  // 각 칸은 { v: 큰 숫자, u: 숫자에 붙는 단위, k: 밑에 적는 이름 }
  var STAT = {
    downloads: function (a) {
      if (!a.downloads) return null;
      return { v: human(a.downloads), k: '다운로드' };
    },
    rating: function (a) {
      if (!a.rating || (a.reviews || 0) < MIN_REVIEWS) return null;
      return { v: '<span class="star">★</span>' + a.rating, k: '평점' };
    },
    reviews: function (a) {
      if (!a.reviews || a.reviews < MIN_REVIEWS) return null;
      return { v: human(a.reviews), k: '평가' };
    },
    countries: function (a) {
      if (!a.countries || a.countries < 2) return null;   // 한 나라뿐이면 자랑이 아니다
      return { v: a.countries, u: '개국', k: '평가한 나라' };
    },
    since: function (a) {
      var y = yearsSince(a.since);
      if (!y) return null;
      return y.nth ? { v: y.nth, u: '년째', k: '운영' }
                   : { v: y.year, u: '년', k: '출시' };
    }
  };

  fetch(DATA, { cache: 'no-cache' })
    .then(function (res) { if (!res.ok) throw new Error('no data'); return res.json(); })
    .then(function (data) {
      var by = {};
      ((data && data.apps) || []).forEach(function (a) { by[a.id] = a; });

      // 숫자가 어디서 왔는지. 평점은 나라별 평가 수로 가중평균한 값이고,
      // 나라 수는 판매국이 아니라 평가가 하나라도 온 곳이다.
      var source = '스토어 공개 API 에서 모은 값입니다. 평점은 나라별 평가 수로 ' +
                   '가중평균했고, 나라 수는 평가가 온 곳입니다. 판매는 그보다 넓습니다.' +
                   (data && data._checkedAt ? ' ' + data._checkedAt + ' 확인.' : '');

      Array.prototype.forEach.call(slots, function (el) {
        var app = by[el.getAttribute('data-app')];
        if (!app) return;

        var order = app.badges || ['downloads', 'rating', 'reviews', 'countries', 'since'];
        var made = [];
        order.forEach(function (k) {
          var fn = STAT[k];
          var got = fn && fn(app);
          if (got) made.push(got);
        });
        if (!made.length) return;   // 채울 게 하나도 없으면 줄 자체를 만들지 않는다

        el.innerHTML = made.map(function (st) {
          return '<span class="stat">' +
                   '<span class="stat-v">' + st.v +
                     (st.u ? '<span class="unit">' + esc(st.u) + '</span>' : '') +
                   '</span>' +
                   '<span class="stat-k">' + esc(st.k) + '</span>' +
                 '</span>';
        }).join('');
        el.hidden = false;

        if (app.name) el.setAttribute('aria-label', esc(app.name) + ' 스토어 기록');
        el.setAttribute('title', source);
      });
    })
    .catch(function () { /* 못 읽으면 기록 없이 둔다 */ });
})();
