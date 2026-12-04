/* Civic Landing record map. Requires Leaflet (vendor/leaflet.js). */
(function () {
  var COL = { approved: '#4F6B45', operating: '#4F6B45', under_construction: '#4F6B45',
    proposed: '#B07D2B', under_review: '#B07D2B', on_hold: '#8C8C80', unknown: '#8C8C80',
    withdrawn: '#8E3B33', rejected: '#8E3B33', converted: '#33424E' };
  var LABEL = { proposed: 'Proposed', under_review: 'Under review', approved: 'Approved', under_construction: 'Under construction',
    operating: 'Operating', withdrawn: 'Withdrawn', rejected: 'Rejected', on_hold: 'On hold', converted: 'Converted', unknown: 'Unknown' };
  var NAME = { VT: 'Vermont', NH: 'New Hampshire', ME: 'Maine', MA: 'Massachusetts', CT: 'Connecticut', RI: 'Rhode Island', NY: 'New York' };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function cut(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s; }

  window.CLMap = function (el, D, opt) {
    opt = opt || {};
    var map = L.map(el, { scrollWheelZoom: !!opt.scroll, zoomSnap: 0.25, minZoom: 5, maxZoom: 11,
      maxBounds: [[38.5, -82.5], [49.5, -64.0]], maxBoundsViscosity: 0.8, attributionControl: true });
    map.fitBounds([[40.5, -79.8], [47.4, -67.0]], { padding: [10, 10] });
    map.attributionControl.setPrefix(false);
    map.attributionControl.addAttribution('Boundaries: U.S. Census Bureau');
    var B = window.CL_BASE;
    if (B) {
      L.geoJSON(B.states, { interactive: false, style: function (f) {
        return f.properties.main ? { color: '#9AA39A', weight: 1.4, fillColor: '#FCFBF8', fillOpacity: 1 }
                                 : { color: '#C9CCC4', weight: 1, fillColor: '#ECEDE8', fillOpacity: 1 }; } }).addTo(map);
      L.geoJSON(B.counties, { interactive: false, style: { color: '#D9DBD3', weight: 0.7, fill: false } }).addTo(map);
      L.geoJSON(B.states, { interactive: false, filter: function (f) { return f.properties.main; },
        style: { color: '#8E978D', weight: 1.4, fill: false } }).addTo(map);
      var labelPane = map.createPane('cl-labels'); labelPane.style.zIndex = 450; labelPane.style.pointerEvents = 'none';
      B.labels.forEach(function (l) {
        L.marker([l[1], l[2]], { pane: 'cl-labels', interactive: false, keyboard: false,
          icon: L.divIcon({ className: 'cl-state-label', html: l[0], iconSize: [160, 14], iconAnchor: [80, 7] }) }).addTo(map);
      });
      var cityLayer = L.layerGroup();
      B.cities.forEach(function (c) {
        L.marker([c.lat, c.lng], { pane: 'cl-labels', interactive: false, keyboard: false,
          icon: L.divIcon({ className: 'cl-city', html: '<i></i><span>' + c.n + '</span>', iconSize: [120, 12], iconAnchor: [3, 6] }) }).addTo(cityLayer);
      });
      function cityVis() { if (map.getZoom() >= 6.5) cityLayer.addTo(map); else map.removeLayer(cityLayer); }
      map.on('zoomend', cityVis); cityVis();
    }

    var groups = { projects: L.layerGroup(), actions: L.layerGroup(), sites: L.layerGroup() };
    var on = opt.layers || { projects: true, actions: true, sites: false };
    var seen = {}, all = [];
    function jit(lat, lng) {
      var k = lat.toFixed(2) + ',' + lng.toFixed(2), n = (seen[k] = (seen[k] || 0) + 1) - 1;
      if (!n) return [lat, lng];
      var a = n * 2.39996, r = 0.018 * Math.sqrt(n);
      return [lat + r * Math.sin(a), lng + r * Math.cos(a) * 1.35];
    }
    var link = opt.link || function (type, r) { return '#' + r.id; };
    function more(type, r) {
      var href = link(type, r);
      return href ? '<a class="pop-link" href="' + esc(href) + '" data-goto="' + esc(type + ':' + r.id) + '">Full record →</a>' : '';
    }
    (D.projects || []).forEach(function (p) {
      if (p.lat == null) return;
      var m = L.circleMarker(jit(p.lat, p.lng), { radius: 8.5, color: '#fff', weight: 2, fillColor: COL[p.status] || '#8C8C80', fillOpacity: 0.95 });
      m.bindPopup('<div class="pop"><div class="pop-where">' + esc(p.municipality) + ', ' + esc(NAME[p.state] || p.state) + '</div><div class="pop-title">' + esc(p.project_name) + '</div>' +
        '<span class="pop-badge" style="background:' + (COL[p.status] || '#8C8C80') + '">' + esc(LABEL[p.status] || p.status) + '</span>' +
        (p.size_mw ? '<div class="pop-kv">' + esc(cut(p.size_mw, 70)) + '</div>' : '') +
        (p.developer ? '<div class="pop-kv"><b>Developer:</b> ' + esc(cut(p.developer, 80)) + '</div>' : '') +
        '<div class="pop-ev">' + esc(cut(p.latest_event, 200)) + '</div>' + more('projects', p) + '</div>', { maxWidth: 320 });
      m._cl = { type: 'projects', r: p }; all.push(m); m.addTo(groups.projects);
    });
    (D.actions || []).forEach(function (q) {
      if (q.lat == null) return;
      var icon = L.divIcon({ className: 'act-icon' + (q.adopted ? '' : ' pending'), html: '<span></span>', iconSize: [14, 14], iconAnchor: [7, 7] });
      var m = L.marker(jit(q.lat, q.lng), { icon: icon, keyboard: true, title: q.jurisdiction });
      m.bindPopup('<div class="pop"><div class="pop-where">' + esc(q.jurisdiction) + '</div><div class="pop-title">' + esc(cut(q.action, 110)) + '</div>' +
        '<span class="pop-badge" style="background:' + (q.adopted ? '#1F2B35' : '#8C8C80') + '">' + (q.adopted ? 'In effect' : 'Pending or proposed') + '</span>' +
        (q.status ? '<div class="pop-kv"><b>Status:</b> ' + esc(cut(q.status, 90)) + '</div>' : '') +
        (q.date ? '<div class="pop-kv">' + esc(q.date) + '</div>' : '') +
        '<div class="pop-ev">' + esc(cut(q.summary, 200)) + '</div>' + more('actions', q) + '</div>', { maxWidth: 320 });
      m._cl = { type: 'actions', r: q }; all.push(m); m.addTo(groups.actions);
    });
    (D.sites || []).forEach(function (s) {
      if (s.lat == null) return;
      var m = L.circleMarker(jit(s.lat, s.lng), { radius: 6.5, color: '#5E6656', weight: 2.5, fillColor: '#F5F3EE', fillOpacity: 0.9 });
      var g = s.grid || {};
      var grid = [g.voltage_kv ? g.voltage_kv + ' kV' : '', g.former_capacity_mw ? g.former_capacity_mw + ' MW former capacity' : ''].filter(Boolean).join(' · ');
      m.bindPopup('<div class="pop"><div class="pop-where">' + esc(s.municipality) + ', ' + esc(NAME[s.state] || s.state) + '</div><div class="pop-title">' + esc(s.site_name) + '</div>' +
        '<span class="pop-badge" style="background:#5E6656">' + (s.proposal_surfaced ? 'Candidate site · proposal surfaced' : 'Candidate site · no proposal on record') + '</span>' +
        '<div class="pop-kv">' + esc(cut(s.former_use, 90)) + '</div>' + (grid ? '<div class="pop-kv"><b>Grid:</b> ' + esc(grid) + '</div>' : '') +
        (s.developer_interest ? '<div class="pop-ev">' + esc(cut(s.developer_interest, 180)) + '</div>' : '') + more('sites', s) + '</div>', { maxWidth: 320 });
      m._cl = { type: 'sites', r: s }; all.push(m); m.addTo(groups.sites);
    });
    Object.keys(groups).forEach(function (k) { if (on[k]) groups[k].addTo(map); });

    // Legend + layer toggles
    var counts = { projects: (D.projects || []).length, actions: (D.actions || []).length, sites: (D.sites || []).length };
    var ctl = L.control({ position: opt.legendPos || 'topright' });
    ctl.onAdd = function () {
      var d = L.DomUtil.create('div', 'cl-legend');
      d.innerHTML =
        (counts.projects ? '<label><input type="checkbox" data-layer="projects"' + (on.projects ? ' checked' : '') + '> <b>Proposals</b> <i>' + counts.projects + '</i></label>' +
        '<div class="lg-sw"><span style="background:#B07D2B"></span>Proposed or under review<span style="background:#8C8C80"></span>On hold<span style="background:#4F6B45"></span>Approved or built<span style="background:#8E3B33"></span>Withdrawn or rejected</div>' : '') +
        (counts.actions ? '<label><input type="checkbox" data-layer="actions"' + (on.actions ? ' checked' : '') + '> <b>Town actions</b> <i>' + counts.actions + '</i></label>' +
        '<div class="lg-sw lg-acts"><span class="lg-act"></span>Moratorium, ban, or zoning limit in effect<span class="lg-act pend"></span>Pending, proposed, or failed</div>' : '') +
        (counts.sites ? '<label><input type="checkbox" data-layer="sites"' + (on.sites ? ' checked' : '') + '> <span class="lg-site"></span><b>Candidate sites</b> <i>' + counts.sites + '</i></label>' : '');
      L.DomEvent.disableClickPropagation(d); L.DomEvent.disableScrollPropagation(d);
      d.addEventListener('change', function (e) { var k = e.target.getAttribute('data-layer'); if (k) api.setLayer(k, e.target.checked); });
      return d;
    };
    ctl.addTo(map);

    var api = {
      map: map, groups: groups, markers: all,
      setLayer: function (k, v) {
        on[k] = v; if (v) groups[k].addTo(map); else map.removeLayer(groups[k]);
        var cb = el.querySelector('input[data-layer="' + k + '"]'); if (cb) cb.checked = v;
      },
      filter: function (fn, fit) {
        var pts = [];
        all.forEach(function (m) {
          var ok = fn(m._cl.type, m._cl.r), g = groups[m._cl.type];
          if (ok && !g.hasLayer(m)) g.addLayer(m); else if (!ok && g.hasLayer(m)) g.removeLayer(m);
          if (ok && on[m._cl.type]) pts.push(m.getLatLng());
        });
        if (fit && pts.length) map.fitBounds(L.latLngBounds(pts), { padding: [40, 40], maxZoom: 11 });
        return pts.length;
      },
      focus: function (type, id) {
        for (var i = 0; i < all.length; i++) {
          var m = all[i];
          if (m._cl.type === type && m._cl.r.id === id) {
            if (!on[type]) api.setLayer(type, true);
            if (!groups[type].hasLayer(m)) groups[type].addLayer(m);
            map.flyTo(m.getLatLng(), 10, { duration: 0.8 }); setTimeout(function () { m.openPopup(); }, 850); return true;
          }
        }
        return false;
      }
    };
    return api;
  };
})();
