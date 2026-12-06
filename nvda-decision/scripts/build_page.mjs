// Pre-render the NVDA dashboard so its six charts show without JavaScript.
// Opens scripts/template.html in headless Edge or Chrome, waits for the charts to draw,
// reads the DOM over the DevTools protocol and writes it to index.html. In a browser the
// page script still runs and redraws the charts with hover and the calculator.
// Usage: node scripts/build_page.mjs [template] [output]   (Node 22+, for the global WebSocket)
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const template = resolve(process.argv[2] ?? join(here, "template.html"));
const output = resolve(process.argv[3] ?? join(here, "..", "index.html"));
const browser = [
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
  "/usr/bin/google-chrome", "/usr/bin/chromium",
].find(existsSync);
if (!browser) { console.error("No Edge or Chrome found."); process.exit(1); }

const port = 9300 + Math.floor(Math.random() * 500);
const profile = mkdtempSync(join(tmpdir(), "nvda-build-"));
const proc = spawn(browser, ["--headless=new", "--disable-gpu", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  "--blink-settings=preferredColorScheme=1", "--window-size=1100,1400", pathToFileURL(template).href], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function pageTarget() {
  for (let i = 0; i < 60; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
      const t = list.find(x => x.type === "page" && x.url.startsWith("file:"));
      if (t) return t;
    } catch { /* browser still starting */ }
    await sleep(250);
  }
  throw new Error("Browser did not open the page.");
}

function evaluate(wsUrl, expression) {
  return new Promise((ok, fail) => {
    const ws = new WebSocket(wsUrl);
    ws.onopen = () => ws.send(JSON.stringify({ id: 1, method: "Runtime.evaluate", params: { expression, returnByValue: true } }));
    ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id === 1) { ws.close(); m.error ? fail(new Error(m.error.message)) : ok(m.result.result.value); } };
    ws.onerror = () => fail(new Error("DevTools connection failed."));
  });
}

let code = 0;
try {
  const t = await pageTarget();
  let html = "";
  for (let i = 0; i < 60; i++) {   // wait until the script marks the page ready (all six charts drawn, simulation run)
    await sleep(250);
    html = await evaluate(t.webSocketDebuggerUrl, "document.readyState === 'complete' && document.documentElement.dataset.ready === '1' && document.querySelectorAll('.chart svg').length === 6 ? document.documentElement.outerHTML : ''");
    if (html) break;
  }
  const need = ['id="price"><svg', 'id="scen"><svg', 'id="vol"><svg', 'id="dist"><svg', 'id="fan"><svg', 'id="hist"><svg', "<td>8</td>"];
  const missing = need.filter(m => !html.includes(m));
  if (missing.length) throw new Error(`Rendered page is missing ${missing.join(", ")}; not writing ${output}.`);
  writeFileSync(output, "<!doctype html>\n" + html + "\n");
  console.log(`Wrote ${output} (${html.length.toLocaleString()} chars)`);
} catch (e) { console.error(e.message); code = 1; }
finally {
  // Browser.close shuts down every browser process; proc.kill alone leaves children running on Windows.
  try {
    const { webSocketDebuggerUrl } = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json();
    await new Promise(ok => { const ws = new WebSocket(webSocketDebuggerUrl); ws.onopen = () => ws.send(JSON.stringify({ id: 1, method: "Browser.close" })); ws.onclose = ok; ws.onerror = ok; setTimeout(ok, 3000); });
  } catch { /* already gone */ }
  proc.kill(); await sleep(1000); try { rmSync(profile, { recursive: true, force: true }); } catch { /* profile still locked */ } }
process.exit(code);
