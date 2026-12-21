// Coordinates are in a 360 × 640 design space. Exports are 1080 × 1920.
const $ = id => document.getElementById(id)
const stage = $('frame')
const ctx = stage.getContext('2d')
ctx.scale(3, 3)
const ink = '#131c2c', white = '#f8f9f2', blue = '#91d7ff', gold = '#ffbd78', mint = '#b6ffbd'
const clamp = x => Math.min(1, Math.max(0, x))

function box(x, y, w, h, fill, radius = 0) {
  ctx.fillStyle = fill
  ctx.beginPath()
  ctx.roundRect(x, y, w, h, radius)
  ctx.fill()
}
function line(x, y, endX, endY, color = white, width = 2) {
  ctx.beginPath()
  ctx.moveTo(x, y)
  ctx.lineTo(endX, endY)
  ctx.lineWidth = width
  ctx.strokeStyle = color
  ctx.stroke()
}
function label(value, x, y, size = 14, color = white, align = 'center') {
  ctx.textAlign = align
  ctx.font = '600 ' + size + 'px system-ui, sans-serif'
  ctx.fillStyle = color
  ctx.fillText(value, x, y, 320)
}
function backdrop(title, accent) {
  box(0, 0, 360, 640, ink)
  for (let i = 0; i <= 640; i += 24) {
    line(0, i, 360, i, '#ffffff0b', 1)
    line(i, 0, i, 640, '#ffffff0b', 1)
  }
  label(title, 180, 60, 19, accent)
}
function download(name, mime, data) {
  const link = document.createElement('a')
  link.href = URL.createObjectURL(new Blob([data], { type: mime }))
  link.download = name
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 30000)
  $('feedback').textContent = 'Prepared ' + name
}

function studio(name, duration, draw) {
  const slider = $('time'), button = $('play')
  let start, running = false, raf
  slider.max = duration
  function render() {
    const seconds = +slider.value
    $('clock').textContent = seconds.toFixed(1) + 's'
    ctx.save()
    draw(seconds)
    ctx.restore()
  }
  function stop() {
    running = false
    cancelAnimationFrame(raf)
    button.textContent = 'Play'
  }
  function seek(seconds) {
    stop()
    slider.value = seconds
    render()
  }
  function tick(now) {
    slider.value = (now - start) / 1000
    render()
    if (+slider.value >= duration) stop()
    else raf = requestAnimationFrame(tick)
  }
  button.onclick = () => {
    if (running) return stop()
    if (+slider.value >= duration) slider.value = 0
    running = true
    button.textContent = 'Pause'
    start = performance.now() - slider.value * 1000
    raf = requestAnimationFrame(tick)
  }
  slider.oninput = () => seek(slider.value)
  $('png').onclick = () => {
    stop()
    const filename = name + '-' + slider.value + 's.png'
    stage.toBlob(blob => download(filename, 'image/png', blob))
  }
  render()
  return { seek, render, stop }
}
