(function(){
  var A=JSON.parse(document.getElementById('workeddata').textContent),D=JSON.parse(document.getElementById('mapdata').textContent);
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  var M=CLMap(document.getElementById('map'),D,{layers:{projects:false,sites:false,actions:false},link:function(t,r){return(t==='sites'?'sites.html#':'index.html#')+r.id}});
  var map=M.map,layer=L.layerGroup().addTo(map),marks={},LAB={confirmed:'Confirmed',open:'Proof pending',earlier:'Earlier precedent'},seen={};
  A.forEach(function(a){var k=a.lat.toFixed(2)+','+a.lon.toFixed(2),i=(seen[k]=(seen[k]||0)+1)-1,ll=[a.lat+i*0.03,a.lon+i*0.04];
    var ok=a.tier==='confirmed',m=L.circleMarker(ll,{radius:ok?10:8,color:ok?'#fff':'#4F6B45',weight:ok?2:2.5,fillColor:ok?'#4F6B45':'#F5F3EE',fillOpacity:.95});
    m.bindPopup('<div class="pop"><div class="pop-where">'+esc(a.where)+' · '+esc(a.sector)+'</div><div class="pop-title">'+esc(a.project.length>90?a.project.slice(0,88)+'…':a.project)+'</div><span class="pop-badge" style="background:'+(ok?'#4F6B45':'#8C8C80')+'">'+LAB[a.tier]+'</span><br><a class="pop-link" href="worked-'+esc(a.id)+'.html">Full case →</a></div>',{maxWidth:320});
    m.addTo(layer);marks[a.id]=m});
  var leg=document.querySelector('#map .cl-legend');if(leg){var d=document.createElement('div');d.innerHTML='<label><b>Built projects</b> <i>'+A.length+'</i></label><div style="font-size:11px;color:#656D69;margin:2px 0 10px"><span class="lg-w ok"></span>Confirmed &nbsp; <span class="lg-w"></span>Proof pending</div>';leg.insertBefore(d,leg.firstChild)}
  function focus(id){var m=marks[id];if(!m)return;if(!layer.hasLayer(m))layer.addLayer(m);document.getElementById('map-wrap').scrollIntoView({behavior:'smooth',block:'start'});map.flyTo(m.getLatLng(),9,{duration:.8});setTimeout(function(){m.openPopup()},850)}
  document.addEventListener('click',function(e){var b=e.target.closest('[data-focus]');if(b)focus(b.getAttribute('data-focus'))});
  var q=document.getElementById('q'),ft=document.getElementById('ft'),fk=document.getElementById('fk'),cards=[].slice.call(document.querySelectorAll('.grid .card'));
  function apply(){var t=q.value.trim().toLowerCase(),s=ft.value,k=fk.value,n=0;
    cards.forEach(function(c){var ok=(!t||c.getAttribute('data-q').indexOf(t)>-1)&&(!s||c.getAttribute('data-tier')===s)&&(!k||c.getAttribute('data-sector')===k);c.classList.toggle('hidden',!ok);if(ok)n++;var m=marks[c.id];if(m){if(ok)layer.addLayer(m);else layer.removeLayer(m)}});
    [].forEach.call(document.querySelectorAll('.grid[data-group]'),function(g){var any=g.querySelector('.card:not(.hidden)');g.classList.toggle('hidden',!any);var h=document.getElementById(g.getAttribute('data-group'));if(h){h.classList.toggle('hidden',!any);h.nextElementSibling.classList.toggle('hidden',!any)}});
    document.getElementById('count').textContent=n+' shown';document.getElementById('nores').classList.toggle('hidden',n>0)}
  [q,ft,fk].forEach(function(el){el.addEventListener('input',apply)});
})();