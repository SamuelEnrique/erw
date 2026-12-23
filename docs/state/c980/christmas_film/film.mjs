// The Christmas film: one headless Chrome draws film.html frame by frame and the encoder that Remotion installs writes the MP4. No bundle, no install.
// node film.mjs <fontsource folder> <ffmpeg folder> <out> <temp> look            five frames and the label check of each version, nothing encoded
// node film.mjs <fontsource folder> <ffmpeg folder> <out> <temp> film sq:a x:b   the films named, ten seconds at 30 frames a second, and the last frame of a square one as a picture
import { spawn } from 'node:child_process'; import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'; import { dirname, join, resolve } from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url'; import { once } from 'node:events'
const [fonts, ff, out, tmp, mode, ...want] = process.argv.slice(2), HERE = dirname(fileURLToPath(import.meta.url)), J = (p) => JSON.parse(readFileSync(join(HERE, p), 'utf8')), sleep = (ms) => new Promise((r) => setTimeout(r, ms))
mkdirSync(out, { recursive: true }); mkdirSync(tmp, { recursive: true })
const ev = J('../christmas2/evening.json'), v = {}; for (const [r, x] of Object.entries(ev)) { const pct = Math.round(-x.median); v[r] = { name: x.name, pct, exact: x.median, band: pct > 12 ? 2 : pct > 8 ? 1 : 0 } }
const map = J('../christmas/regions_map.json'), data = JSON.stringify({ v, map: { height: map.height, states: map.states, regions: Object.fromEntries(Object.entries(map.regions).map(([r, x]) => [r, { d: x.d }])) } })
const face = (f, d, w) => `@font-face{font-family:'${f}';font-weight:${w};src:url('${pathToFileURL(resolve(fonts, d, 'files', `${d}-latin-${w}-normal.woff2`)).href}')}`, css = face('S', 'source-serif-4', 600) + face('P', 'ibm-plex-sans', 400) + face('P', 'ibm-plex-sans', 500)
const profile = resolve(tmp, 'chrome'), pf = join(profile, 'DevToolsActivePort'); if (existsSync(pf)) rmSync(pf)
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--no-first-run', '--disable-extensions', '--disable-background-networking', '--allow-file-access-from-files', '--hide-scrollbars', '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' })
for (let i = 0; i < 100 && !existsSync(pf); i++) await sleep(100)
const port = readFileSync(pf, 'utf8').split('\n')[0]
async function tab() {
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json(), ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => ws.addEventListener('open', r)); let id = 0; const w = new Map()
  ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id) { w.get(m.id)(m); w.delete(m.id) } })
  const send = (method, params = {}) => new Promise((r) => { w.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
  const run = async (expression) => { const r = (await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true })).result; if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? r.exceptionDetails.text); return r.result.value }
  return { send, run, close: () => fetch(`http://127.0.0.1:${port}/json/close/${t.id}`) }
}
const SIZE = { sq: [1080, 1080], ig: [1080, 1920], x: [1080, 1080] }, SCALE = { sq: 2, ig: 1, x: 1 }
async function open(shape, treat, scale) {
  const p = await tab(), [width, height] = SIZE[shape]; await p.send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: scale, mobile: false }); await p.send('Page.navigate', { url: pathToFileURL(join(HERE, 'film.html')).href })
  for (let i = 0; i < 100; i++) { if (await p.run("document.readyState === 'complete' && typeof setup === 'function'")) break; await sleep(50) }
  await p.run(`document.getElementById('fonts').textContent = ${JSON.stringify(css)}; Promise.all(['600 60px S', '400 24px P', '500 24px P'].map((f) => document.fonts.load(f))).then((x) => { if (x.some((y) => !y.length)) throw new Error('a font is missing') })`)
  await p.run(`setup('${shape}', '${treat}', ${data})`)
  p.shot = async (t, format = 'jpeg') => { await p.run(`draw(${t}); 0`); return Buffer.from((await p.send('Page.captureScreenshot', format === 'png' ? { format } : { format, quality: 96 })).result.data, 'base64') }
  return p
}
let bad = 0
if (mode === 'look') for (const s of Object.keys(SIZE)) for (const t of ['a', 'b']) {
  const p = await open(s, t, 1); for (const x of [0, 2, 5, 7.5, 9.9]) writeFileSync(join(out, `${s}_${t}_${x}.jpg`), await p.shot(x)); const c = await p.run('clear(4)'); bad += c.length; console.log(s, t, c.length ? c.join('; ') : 'every label is clear of every border and of every other label by 4 units'); await p.close() }
else for (const w of want) {   // one film a process: tabs behind the front one stall
  const [s, t] = w.split(':'), name = join(out, `christmas_evening_${t}_${{ sq: 'linkedin', ig: 'reels', x: 'x' }[s]}`), p = await open(s, t, SCALE[s]), T0 = Date.now()
  const e = spawn(join(ff, 'ffmpeg.exe'), ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-threads', '4', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', name + '.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] })
  for (let f = 0; f < 300; f++) if (!e.stdin.write(await p.shot(f / 30))) await once(e.stdin, 'drain')
  e.stdin.end(); const [code] = await once(e, 'close'); bad += code; console.log(name, 'exit', code, ((Date.now() - T0) / 1000).toFixed(0) + ' s')
  if (s === 'sq') writeFileSync(join(tmp, `last_${t}.png`), await p.shot(299 / 30, 'png')); await p.close()
}
const b = await tab(); await b.send('Browser.close'); setTimeout(() => { chrome.kill(); process.exit(bad ? 1 : 0) }, 800)
