// A single frequency, observed at one point. Phase is in radians inside the model.
const presets = [[0,100],[0,80],[180,100]]
const buttons = Array.from($('presets').children)
let samples
function sample(x, t, phase, gain) {
  const angle = 2 * Math.PI * (3 * x / 300 - t / 2)
  const a = Math.sin(angle)
  const b = -gain * Math.sin(angle - phase)
  return [a, b, a + b]
}
function draw(t) {
  const deg = +$('phase').value
  const phase = deg * Math.PI / 180
  const gain = $('gain').value / 100
  const peak = Math.hypot(1 - gain * Math.cos(phase), gain * Math.sin(phase))
  const pct = Math.round(peak * 100)
  samples = Array.from({length:301}, (_, x) => sample(x, t, phase, gain))
  backdrop('NOISE CANCELLATION', blue)
  const colors = [blue, gold, mint]
  const titles = ['INPUT', 'ANTI-NOISE', 'SUM AT ONE POINT']
  for (let row = 0; row < 3; row++) {
    const y = 172 + row * 153
    label(titles[row], 30, y-67, 12, colors[row], 'left')
    line(30, y, 330, y, '#ffffff55', 1)
    ctx.beginPath()
    samples.forEach((values, x) => ctx.lineTo(x+30, y - 28 * values[row]))
    ctx.strokeStyle = colors[row]
    ctx.lineWidth = 3
    ctx.stroke()
  }
  label(pct + '% residual amplitude', 180, 575, 19, mint)
  label(deg + '° delay   /   ' + Math.round(gain*100) + '% strength', 180, 604, 13)
  $('degrees').textContent = deg + '°'
  $('percent').textContent = $('gain').value + '%'
  $('result').textContent = 'The sum peaks at ' + pct + '% of the input amplitude. ' +
    (pct === 0 ? 'At this point the waves cancel.' : pct > 100 ? 'The sum is larger than the original.' : 'Try matching the amplitude and setting the delay to zero.')
  buttons.forEach((b,i) => b.setAttribute('aria-pressed', presets[i][0] === deg && presets[i][1] === +$('gain').value))
}
const movie = studio('waves', 6, draw)
buttons.forEach((b,i) => b.onclick = () => {
  $('phase').value = presets[i][0]
  $('gain').value = presets[i][1]
  movie.render()
})
$('phase').oninput = $('gain').oninput = movie.render
$('export').onclick = () => {
  movie.stop()
  const rows = samples.map((values,x) => [x, $('time').value, $('phase').value, $('gain').value,
    ...values.map(v => v.toFixed(6))].join(','))
  download('waves.csv', 'text/csv', ['x_px,time_s,delay_deg,gain_percent,input,anti_noise,sum',...rows].join('\n'))
}
