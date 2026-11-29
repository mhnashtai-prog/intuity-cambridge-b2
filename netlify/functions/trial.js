/* trial.js · Netlify Function · 29 Nov 2026 – 5 Jan 2027
   The pupils' questionnaire (/trial.html) posts its answers here. Each set of answers becomes one line
   of trials/answers.jsonl in the GitHub repo, so the owner and the Sunday assessors read them live.

   The GitHub key never reaches a phone: it lives in Netlify as the environment variable GITHUB_TOKEN
   (a fine-grained token with Contents: read and write on this repo only). Without it, this answers
   503 and the page's copy in Netlify Forms (form "trial") still keeps the answers.

   Answers are anonymous: only the question ids and the pupil's choices or words, cut to a fixed length.
   The commit message carries [skip netlify], so an answer never starts a new deploy. */

const REPO = 'mhnashtai-prog/intuity-cambridge-b2';
const PATH = 'trials/answers.jsonl';
const BRANCH = process.env.TRIAL_BRANCH || 'main';   /* a test can point it at a throwaway branch */
const END = Date.parse('2027-01-06T00:00:00Z');

const json = (statusCode, body) => ({ statusCode, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { ok: false, reason: 'post-only' });
  if (Date.now() > END) return json(410, { ok: false, reason: 'closed' });
  if ((event.body || '').length > 8000) return json(413, { ok: false, reason: 'too-long' });

  let input;
  try { input = JSON.parse(event.body || '{}'); } catch (e) { return json(400, { ok: false, reason: 'bad-json' }); }
  if (input.bot) return json(200, { ok: true });   /* the honeypot: a bot filled the hidden field */

  /* keep only q1…q40 (and their parts, q8w), as short text */
  const answers = {};
  for (const [k, v] of Object.entries(input.answers || {})) {
    if (!/^q\d{1,2}[a-z]?$/.test(k)) continue;
    const s = Array.isArray(v) ? v.map(String).join(' · ') : String(v == null ? '' : v);
    const t = s.replace(/\s+/g, ' ').trim().slice(0, 400);
    if (t) answers[k] = t;
  }
  if (!Object.keys(answers).length) return json(400, { ok: false, reason: 'empty' });

  const token = process.env.GITHUB_TOKEN;
  if (!token) return json(503, { ok: false, reason: 'no-token' });

  const line = JSON.stringify({ at: new Date().toISOString().slice(0, 16) + 'Z', ...answers }) + '\n';
  const url = `https://api.github.com/repos/${REPO}/contents/${PATH}`;
  const H = { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'intuity-trial', 'X-GitHub-Api-Version': '2022-11-28' };

  /* a class answering at once: re-read and retry when another answer landed first */
  const stop = Date.now() + 8500;   /* Netlify stops a function at 10 s; past this, Netlify Forms' copy is the record */
  while (Date.now() < stop) {
    let sha, old = '';
    const get = await fetch(`${url}?ref=${BRANCH}`, { headers: H });
    if (get.status === 200) {
      const j = await get.json();
      sha = j.sha;
      old = Buffer.from(j.content || '', 'base64').toString('utf8');
    } else if (get.status !== 404) {
      return json(502, { ok: false, reason: 'github-read-' + get.status });
    }
    const put = await fetch(url, {
      method: 'PUT', headers: H,
      body: JSON.stringify({ message: 'Trial answer [skip netlify]', content: Buffer.from(old + line, 'utf8').toString('base64'), sha, branch: BRANCH })
    });
    if (put.ok) return json(200, { ok: true });
    if (put.status === 409 || put.status === 422) { await sleep(150 + Math.random() * 1100); continue; }
    return json(502, { ok: false, reason: 'github-write-' + put.status });
  }
  return json(503, { ok: false, reason: 'busy' });
};
