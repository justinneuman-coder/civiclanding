/* Anchor losses page: adds a layer to the shared record map and wires the table filters. */
(function () {
  var A = JSON.parse(document.getElementById('anchordata').textContent);
  var D = JSON.parse(document.getElementById('mapdata').textContent);
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pct(r) { return r >= 10 ? r.toFixed(0) + '%' : r.toFixed(1) + '%'; }
  var M = CLMap(document.getElementById('map'), D, { layers: { projects: false, sites: false, actions: false },
    link: function (t, r) { return (t === 'sites' ? 'sites.html#' : 'index.html#') + r.id; } });
  var map = M.map, layer = L.layerGroup().addTo(map), marks = {};
  A.forEach(function (a) {
    if (a.lat == null || a.lon == null) return;
    var r = Math.max(6, Math.min(22, 5 + Math.sqrt(a.ratio) * 4.2));
    var m = L.circleMarker([a.lat, a.lon], { radius: r, color: '#fff', weight: 1.5, fillColor: '#8E3B33', fillOpacity: 0.78 });
    m.bindPopup('<div class="pop"><div class="pop-where">' + esc(a.municipality) + ', ' + esc(a.state) + ' · ' + esc(a.county) + ' County</div>' +
      '<div class="pop-title">' + esc(a.employer) + '</div><span class="pop-badge" style="background:#8E3B33">' + pct(a.ratio) + ' of population</span>' +
      '<div class="pop-kv"><b>' + a.jobs_lost.toLocaleString() + '</b> jobs lost · ' + a.population_2020.toLocaleString() + ' residents</div>' +
      '<div class="pop-kv">' + esc(a.sector) + ' · site today: ' + esc(a.site_status || 'unknown') + '</div>' +
      '<a class="pop-link" href="anchors/' + esc(a.town_slug) + '.html#' + esc(a.id) + '">Town page →</a></div>', { maxWidth: 320 });
    m.addTo(layer); marks[a.id] = m; m._a = a;
  });
  var leg = document.querySelector('#map .cl-legend');
  if (leg) {
    var d = document.createElement('div');
    d.innerHTML = '<label><input type="checkbox" id="lg-anchor" checked> <span class="lg-anchor"></span><b>Anchor losses</b> <i>' + A.length + '</i></label><div style="font-size:11px;color:#656D69;margin:2px 0 8px 22px">Larger circle, larger share of the town</div>';
    leg.insertBefore(d, leg.firstChild);
    document.getElementById('lg-anchor').addEventListener('change', function (e) { if (e.target.checked) layer.addTo(map); else map.removeLayer(layer); });
  }
  function focus(id) {
    var m = marks[id]; if (!m) return;
    if (!map.hasLayer(layer)) layer.addTo(map);
    if (!layer.hasLayer(m)) layer.addLayer(m);
    document.getElementById('map-wrap').scrollIntoView({ behavior: 'smooth', block: 'start' });
    map.flyTo(m.getLatLng(), 9, { duration: 0.8 }); setTimeout(function () { m.openPopup(); }, 850);
  }
  document.addEventListener('click', function (e) { var b = e.target.closest('[data-focus]'); if (b) focus(b.getAttribute('data-focus')); });
  var q = document.getElementById('q'), fs = document.getElementById('fs'), fk = document.getElementById('fk');
  var rows = [].slice.call(document.querySelectorAll('#rows tr'));
  function apply() {
    var t = q.value.trim().toLowerCase(), s = fs.value, k = fk.value, n = 0, pts = [];
    rows.forEach(function (r) {
      var ok = (!t || r.getAttribute('data-q').indexOf(t) > -1) && (!s || r.getAttribute('data-state') === s) && (!k || r.getAttribute('data-sector') === k);
      r.classList.toggle('hidden', !ok); if (ok) n++;
      var m = marks[r.id]; if (m) { if (ok) { layer.addLayer(m); pts.push(m.getLatLng()); } else layer.removeLayer(m); }
    });
    document.getElementById('count').textContent = n + ' shown';
    document.getElementById('nores').classList.toggle('hidden', n > 0);
    if ((t || s || k) && pts.length) map.fitBounds(L.latLngBounds(pts), { padding: [50, 50], maxZoom: 9 });
  }
  [q, fs, fk].forEach(function (el) { el.addEventListener('input', apply); });
  var P = new URLSearchParams(location.search);
  if (P.get('q')) { q.value = P.get('q'); apply(); }
  if (P.get('focus')) setTimeout(function () { focus(P.get('focus')); }, 300);
})();
