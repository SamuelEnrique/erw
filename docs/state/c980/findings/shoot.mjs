// One headless Chrome for every still. Reads lines "page.html<TAB>picture.png" on standard input, photographs each at 1080 by 1080, scale 2, once its
// fonts are ready, and answers "done <picture.png>". Ends its Chrome when the input ends. Usage: node shoot.mjs <chrome.exe> <profile folder>
import { spawn } from 'node:child_process'; import { writeFileSync, readFileSync, existsSync, rmSync } from 'node:fs'; import { createInterface } from 'node:readline'; import { pathToFileURL } from 'node:url'; import { join } from 'node:path'
const [chrome, profile] = process.argv.slice(2), portFile = join(profile, 'DevToolsActivePort'), sleep = (ms) => new Promise((r) => setTimeout(r, ms))
if (existsSync(portFile)) rmSync(portFile)
const p = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', '--disable-extensions', '--disable-background-networking', '--allow-file-access-from-files', '--hide-scrollbars', '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' })
for (let i = 0; i < 100 && !existsSync(portFile); i++) await sleep(100)
const port = readFileSync(portFile, 'utf8').split('\n')[0], tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page'), ws = new WebSocket(tab.webSocketDebuggerUrl)
await new Promise((r) => ws.addEventListener('open', r)); let id = 0; const wait = new Map()
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id) { wait.get(m.id)?.(m); wait.delete(m.id) } })
const send = (method, params = {}) => new Promise((r) => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1080, deviceScaleFactor: 2, mobile: false })
for await (const l of createInterface({ input: process.stdin })) {
  const [page, png] = l.split('\t'), url = pathToFileURL(page).href; await send('Page.navigate', { url })
  for (let i = 0; i < 100; i++) { const r = await send('Runtime.evaluate', { expression: `location.href === ${JSON.stringify(url)} && document.readyState === 'complete' && document.fonts.ready.then(() => document.fonts.size > 0 && [...document.fonts].every((f) => f.status !== 'loading' && f.status !== 'error'))`, awaitPromise: true, returnByValue: true }); if (r.result?.result?.value === true) break; await sleep(50) }
  const s = await send('Page.captureScreenshot', { format: 'png' }); if (s.result?.data) writeFileSync(png, Buffer.from(s.result.data, 'base64')); console.log('done ' + png)
}
await send('Browser.close'); ws.close(); setTimeout(() => p.kill(), 1500).unref()
