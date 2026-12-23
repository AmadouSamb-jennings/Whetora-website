/* Books "Ask for a demo" requests into AJ's Calendly.
   GET  /api/demo -> { slots: ["2026-12-29T09:00:00Z", ...] }  free times, at least 48 hours away
   POST /api/demo -> { ok: true } booked | 409 time gone | 502 could not book (the page then falls back to an email request)
   Needs CALENDLY_TOKEN in Netlify's environment variables. The token never reaches the browser. */
const API = 'https://api.calendly.com', SLUG = '30min', NOTICE = 48 * 36e5;
const DEMOS = ['lead finding', 'call answering', 'CRM', 'reviews', 'content', 'website', 'connected tools', 'job research', 'quote follow-up', 'quote drafting', 'proposal', 'job tracking'];
const json = (body, status = 200, headers = {}) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...headers } });
const call = async (path, body) => {
  const r = await fetch(path.startsWith('http') ? path : API + path, { method: body ? 'POST' : 'GET', headers: { Authorization: `Bearer ${process.env.CALENDLY_TOKEN}`, 'Content-Type': 'application/json' }, body: body && JSON.stringify(body), signal: AbortSignal.timeout(8000) });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) { console.error('Calendly', r.status, path.split('?')[0], d.title || '', d.message || '', JSON.stringify((d.details || []).map(x => ({ parameter: x.parameter, message: x.message, code: x.code })))); throw Object.assign(new Error('calendly'), { status: r.status }) }
  return d;
};
let type;
const eventType = async () => {
  if (type) return type;
  const me = (await call('/users/me')).resource, list = (await call(`/event_types?active=true&count=100&user=${encodeURIComponent(me.uri)}`)).collection;
  type = list.find(t => t.slug === SLUG); if (!type) throw new Error('event type not found');
  return type;
};
const freeTimes = async () => {
  const t = await eventType(), from = Date.now() + NOTICE, week = 7 * 864e5;
  const pages = await Promise.all([0, 1, 2].map(i => call(`/event_type_available_times?event_type=${encodeURIComponent(t.uri)}&start_time=${new Date(from + i * week).toISOString()}&end_time=${new Date(from + (i + 1) * week).toISOString()}`)));
  return [...new Set(pages.flatMap(p => p.collection).filter(s => s.status === 'available').map(s => new Date(s.start_time).toISOString().replace('.000', '')))].sort();
};
export default async req => {
  if (!process.env.CALENDLY_TOKEN) return json({ error: 'not set up' }, 503);
  try {
    if (req.method === 'GET') return json({ slots: await freeTimes() }, 200, { 'Netlify-CDN-Cache-Control': 'public, max-age=60' });
    if (req.method !== 'POST') return json({ error: 'method' }, 405);
    const origin = req.headers.get('origin'); if (origin && new URL(origin).host !== new URL(req.url).host) return json({ error: 'origin' }, 403);
    const b = await req.json().catch(() => ({})), name = String(b.name || '').trim().slice(0, 80), email = String(b.email || '').trim().slice(0, 120), business = String(b.business || '').trim().slice(0, 160), start = new Date(b.start);
    if (b.bot) return json({ ok: true });
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !DEMOS.includes(b.demo) || isNaN(start) || start < Date.now() + NOTICE - 36e5) return json({ error: 'details' }, 400);
    const t = await eventType(), when = start.toISOString().replace('.000', '');
    if (!(await freeTimes()).includes(when)) return json({ error: 'gone' }, 409);
    let timezone = 'Europe/London'; try { new Intl.DateTimeFormat('en', { timeZone: b.timezone }); if (b.timezone) timezone = b.timezone } catch { }
    const q = (t.custom_questions || []).find(x => x.enabled !== false), place = t.locations?.[0]?.kind;
    const base = { event_type: t.uri, start_time: when, invitee: { name, email, timezone } };
    const location = place && { location: { kind: place } }, tracking = { tracking: { utm_source: 'whetora.com', utm_content: `${b.demo} demo` } };
    const answers = q && { questions_and_answers: [{ question: q.name, answer: `Demo request: ${b.demo}. Business: ${business || 'not given'}`, position: q.position ?? 0 }] };
    /* If Calendly refuses an optional extra (400), drop it and try again: the booking matters most, and the alert email has every detail. */
    const tries = [{ ...location, ...answers, ...tracking }, { ...location, ...answers }, { ...location, ...tracking }, { ...location }, {}];
    for (let i = 0; ; i++) {
      try { await call('/invitees', { ...base, ...tries[i] }); console.log('Booked, try', i + 1, 'location', place, 'question type', q?.type); break }
      catch (e) { if (e.status !== 400 || i === tries.length - 1) throw e }
    }
    return json({ ok: true });
  } catch (e) { return json({ error: 'calendly', status: e.status }, 502) }
};
export const config = { path: '/api/demo' };
