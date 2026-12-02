// 临时脚本：滚到指定标题并截图
const port = 9222
const out = process.argv[2]

const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
const page = list.find((t) => t.type === 'page')
const ws = new WebSocket(page.webSocketDebuggerUrl)

let id = 0
const pending = new Map()
const send = (method, params = {}) =>
  new Promise((resolve) => {
    const msgId = ++id
    pending.set(msgId, resolve)
    ws.send(JSON.stringify({ id: msgId, method, params }))
  })

ws.addEventListener('message', (event) => {
  const msg = JSON.parse(event.data)
  if (msg.id && pending.has(msg.id)) {
    pending.get(msg.id)(msg.result)
    pending.delete(msg.id)
  }
})
await new Promise((r) => ws.addEventListener('open', r))

await send('Emulation.setDeviceMetricsOverride', {
  width: 1400,
  height: 1200,
  deviceScaleFactor: 1,
  mobile: false,
})
await send('Page.navigate', { url: 'http://127.0.0.1:5173/start/guide' })
await new Promise((r) => setTimeout(r, 2500))

await send('Runtime.evaluate', {
  expression: `(() => {
    const h = [...document.querySelectorAll('h2')].find((el) => el.textContent.includes('数学公式'))
    if (h) h.scrollIntoView({ block: 'start' })
    window.scrollBy(0, -120)
  })()`,
})
await new Promise((r) => setTimeout(r, 800))

const shot = await send('Page.captureScreenshot', { format: 'png' })
const { writeFileSync } = await import('node:fs')
writeFileSync(out, Buffer.from(shot.data, 'base64'))
console.log('saved', out)
ws.close()
