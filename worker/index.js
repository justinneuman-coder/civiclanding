// Civic Landing: form handler. Every submission becomes one JSON file in the
// private repo justinneuman-coder/civiclanding-inbox. Nothing is emailed.
// Secret required on the Worker: INBOX_TOKEN (fine-grained GitHub token,
// Contents read/write on civiclanding-inbox only).
const REPO = 'justinneuman-coder/civiclanding-inbox';
const TYPES = ['contact', 'correction', 'press', 'town-brief', 'town-report', 'your-town'];
const MAX_FIELD = 60000;      // characters per field (town reports can be long)
const MAX_TOTAL = 200000;     // characters per submission
const ORIGINS = [/^https:\/\/(www\.)?civiclanding\.com$/, /^https:\/\/[a-z0-9-]+\.justinneuman\.workers\.dev$/, /^http:\/\/localhost(:\d+)?$/];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/submit') {
      if (request.method !== 'POST') return json({ ok: false, error: 'Use POST.' }, 405);
      return submit(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};

async function submit(request, env) {
  const origin = request.headers.get('Origin') || '';
  if (origin && !ORIGINS.some(r => r.test(origin))) return json({ ok: false, error: 'Not allowed.' }, 403);
  const wantsHtml = !(request.headers.get('Accept') || '').includes('application/json');

  let data = {};
  const ct = request.headers.get('Content-Type') || '';
  try {
    if (ct.includes('application/json')) data = await request.json();
    else {
      const fd = await request.formData();
      for (const [k, v] of fd.entries()) {
        if (typeof v !== 'string') continue;
        if (k in data) data[k] = [].concat(data[k], v); else data[k] = v;
      }
    }
  } catch (_) { return json({ ok: false, error: 'Could not read the form.' }, 400); }

  // Honeypot: real people leave this empty.
  if (data.website) return done(wantsHtml, data, true);

  const type = TYPES.includes(data.type) ? data.type : 'contact';
  const clean = {};
  let total = 0;
  for (const [k, v] of Object.entries(data)) {
    if (k === 'website' || k === 'type' || k === 'return') continue;
    if (!/^[a-z_]{1,40}$/.test(k)) continue;
    const val = Array.isArray(v) ? v.map(x => String(x).slice(0, 200)) : String(v).slice(0, MAX_FIELD);
    total += JSON.stringify(val).length;
    clean[k] = val;
  }
  if (total > MAX_TOTAL) return json({ ok: false, error: 'That is too long to send here. Shorten it, or split it in two.' }, 413);
  const msg = String(clean.message || clean.answer || clean.report || '').trim();
  if (msg.length < 5) return json({ ok: false, error: 'Write a message before sending.' }, 400);

  if (!env.INBOX_TOKEN) return json({ ok: false, error: 'The form is not connected yet. Please try again later.' }, 503);

  const now = new Date();
  const stamp = now.toISOString().replace(/[:.]/g, '-');
  const rand = crypto.getRandomValues(new Uint32Array(1))[0].toString(36);
  const path = `${type}/${now.toISOString().slice(0, 7)}/${stamp}-${rand}.json`;
  const record = {
    type,
    received: now.toISOString(),
    page: (request.headers.get('Referer') || '').slice(0, 300),
    country: (request.cf && request.cf.country) || '',
    fields: clean,
  };
  const body = JSON.stringify({
    message: `${type}: ${String(clean.subject || clean.town || '').slice(0, 60) || 'new submission'}`,
    content: b64(JSON.stringify(record, null, 2) + '\n'),
  });
  const r = await fetch(`https://api.github.com/repos/${REPO}/contents/${path}`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${env.INBOX_TOKEN}`,
      Accept: 'application/vnd.github+json',
      'User-Agent': 'civiclanding-inbox-worker',
      'X-GitHub-Api-Version': '2022-11-28',
    },
    body,
  });
  if (!r.ok) {
    let gh = '';
    try { gh = String((await r.json()).message || '').slice(0, 120); } catch (_) {}
    return json({ ok: false, error: 'Something went wrong on our end. Please try again in a few minutes.', code: r.status, detail: gh }, 502);
  }
  return done(wantsHtml, data, false);
}

function done(wantsHtml, data, _spam) {
  if (wantsHtml) {
    const back = typeof data.return === 'string' && data.return.startsWith('/') && !data.return.startsWith('//') ? data.return : '/contact.html';
    return new Response(null, { status: 303, headers: { Location: back + (back.includes('?') ? '&' : '?') + 'sent=1' } });
  }
  return json({ ok: true });
}

function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
}

function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
