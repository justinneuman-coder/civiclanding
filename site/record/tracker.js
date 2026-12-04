/* Civic Landing Data Center Tracker page. Data in <script id="data">. */
(function () {
  var D = JSON.parse(document.getElementById('data').textContent);
  var LABEL = { proposed: 'Proposed', under_review: 'Under review', approved: 'Approved', under_construction: 'Under construction',
    operating: 'Operating', withdrawn: 'Withdrawn', rejected: 'Rejected', on_hold: 'On hold', converted: 'Converted', unknown: 'Unknown' };
  var NAME = { VT: 'Vermont', NH: 'New Hampshire', ME: 'Maine', MA: 'Massachusetts', CT: 'Connecticut', RI: 'Rhode Island', NY: 'New York' };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function txt(a) { return a.filter(Boolean).join(' ').toLowerCase(); }

  // index text for search
  D.projects.forEach(function (p) { p._t = txt([p.municipality, p.county, NAME[p.state], p.state, p.project_name, p.site, p.developer, (p.entities || []).join(' '), p.type, p.latest_event, p.notes, (p.officials || []).join(' ')]); });
  D.policy.forEach(function (q, i) { q.id = q.id || 'pol-' + i; q._t = txt([q.jurisdiction, NAME[q.state], q.state, q.action, q.summary, q.status]); });
  D.sites.forEach(function (s) { s._t = txt([s.municipality, s.county, NAME[s.state], s.state, s.site_name, s.former_use, s.owner, s.developer_interest]); });
  D.actions = D.policy.filter(function (q) { return q.lat != null; });

  // cards
  var grid = document.getElementById('grid');
  grid.innerHTML = D.projects.map(function (p) {
    var src = p.sources.map(function (s) { return '<li class="src"><a href="' + esc(s.url) + '" rel="noopener">' + esc(s.title || s.url) + '</a> <span class="o">' + esc(s.outlet || '') + (s.date ? ', ' + esc(s.date) : '') + '</span></li>'; }).join('');
    var size = [p.size_mw, p.investment_usd].filter(Boolean).map(esc).join(' · ');
    return '<article class="card" id="' + esc(p.id) + '" data-state="' + esc(p.state) + '" data-status="' + esc(p.status) + '">' +
      '<div class="where">' + esc(p.municipality) + ', ' + esc(NAME[p.state] || p.state) + (p.county ? ' · ' + esc(p.county) + ' County' : '') + '</div>' +
      '<h3>' + esc(p.project_name) + '</h3>' +
      '<div><span class="badge ' + esc(p.status) + '">' + esc(LABEL[p.status] || p.status) + '</span>' + (p.status_detail ? '<span class="meta">' + esc(p.status_detail) + '</span>' : '') + '</div>' +
      (p.developer ? '<p class="kv"><b>Developer:</b> ' + esc(p.developer) + '</p>' : '') +
      (p.site ? '<p class="kv"><b>Site:</b> ' + esc(p.site) + '</p>' : '') +
      (size ? '<p class="kv"><b>Size:</b> ' + size + '</p>' : '') +
      ((p.entities || []).length ? '<p class="kv"><b>Entities:</b> ' + esc(p.entities.join('; ')) + '</p>' : '') +
      ((p.officials || []).length ? '<p class="kv"><b>On the record:</b> ' + esc(p.officials.join('; ')) + '</p>' : '') +
      '<div class="event"><div class="d">Latest' + (p.latest_event_date ? ' · ' + esc(p.latest_event_date) : '') + (p.first_public ? ' · first public ' + esc(p.first_public) : '') + '</div>' + esc(p.latest_event || '') + '</div>' +
      (p.notes ? '<p class="kv meta">' + esc(p.notes) + '</p>' : '') +
      '<div class="card-foot"><details><summary>Sources (' + p.sources.length + ')</summary><ul>' + src + '</ul></details>' +
      (p.lat != null ? '<button type="button" class="map-btn" data-goto="projects:' + esc(p.id) + '">Show on map</button>' : '') + '</div></article>';
  }).join('');

  // policy table
  document.querySelector('#pol tbody').innerHTML = D.policy.map(function (r) {
    return '<tr id="' + esc(r.id) + '"><td>' + esc(r.date || '') + '</td><td>' + esc(r.jurisdiction || '') + '<br><span class="meta">' + esc(NAME[r.state] || r.state || '') + '</span>' +
      (r.lat != null ? '<br><button type="button" class="map-btn" data-goto="actions:' + esc(r.id) + '">Show on map</button>' : '') + '</td><td>' + esc(r.action || '') + '</td><td>' + esc(r.summary || '') + '</td><td>' + esc(r.status || '') + '</td><td>' +
      r.sources.map(function (s) { return '<a href="' + esc(s.url) + '" rel="noopener">' + esc(s.outlet || 'source') + '</a>'; }).join('<br>') + '</td></tr>';
  }).join('');

  // map
  var params = new URLSearchParams(location.search);
  var door = params.get('door');
  var M = window.CLMap(document.getElementById('map'), { projects: D.projects, actions: D.actions, sites: D.sites }, {
    scroll: false,
    layers: { projects: true, actions: true, sites: door === 'developers' || params.get('layer') === 'sites' },
    link: function (type, r) { return type === 'sites' ? 'sites.html#' + r.id : '#' + r.id; }
  });

  // filters
  var q = document.getElementById('q'), st = document.getElementById('st'), stat = document.getElementById('stat'), count = document.getElementById('count');
  if (params.get('q')) q.value = params.get('q');
  if (params.get('state')) st.value = params.get('state');
  function run(fit) {
    var t = q.value.trim().toLowerCase(), s = st.value, u = stat.value, n = 0;
    grid.querySelectorAll('.card').forEach(function (c, i) {
      var p = D.projects[i];
      var ok = (!s || p.state === s) && (!u || p.status === u) && (!t || p._t.indexOf(t) > -1);
      c.classList.toggle('hidden', !ok); if (ok) n++;
    });
    document.querySelectorAll('#pol tbody tr').forEach(function (tr, i) {
      var r = D.policy[i]; tr.classList.toggle('hidden', !((!s || r.state === s) && (!t || r._t.indexOf(t) > -1)));
    });
    count.textContent = n + ' of ' + D.projects.length + ' projects';
    var shown = M.filter(function (type, r) {
      if (s && r.state !== s) return false;
      if (u && type === 'projects' && r.status !== u) return false;
      if (u && type !== 'projects') return false;
      return !t || r._t.indexOf(t) > -1;
    }, fit && (t || s || u));
    document.getElementById('nores').classList.toggle('hidden', !!(shown || n));
  }
  [q, st, stat].forEach(function (el) { el.addEventListener('input', function () { run(true); }); });
  run(!!(q.value || st.value));

  // doors
  document.querySelectorAll('[data-door]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = b.getAttribute('data-door');
      M.setLayer('projects', true); M.setLayer('actions', true); M.setLayer('sites', d === 'developers');
      if (d === 'residents') q.focus();
      document.getElementById('map-wrap').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });

  // show-on-map buttons and popup links
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-goto]'); if (!b) return;
    var parts = b.getAttribute('data-goto').split(':'), type = parts[0], id = parts.slice(1).join(':');
    if (b.classList.contains('map-btn')) {
      e.preventDefault(); document.getElementById('map-wrap').scrollIntoView({ behavior: 'smooth', block: 'start' }); M.focus(type, id);
    } else if (type !== 'sites') {
      e.preventDefault(); var el = document.getElementById(id);
      if (el) { el.classList.remove('hidden'); el.scrollIntoView({ behavior: 'smooth', block: 'center' }); el.classList.add('flash'); setTimeout(function () { el.classList.remove('flash'); }, 1600); }
    }
  });
  if (location.hash.length > 1) { var h = document.getElementById(location.hash.slice(1)); if (h) setTimeout(function () { h.scrollIntoView({ block: 'center' }); h.classList.add('flash'); }, 300); }
})();
