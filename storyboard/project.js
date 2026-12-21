// Each cut owns its start time. The next cut supplies the end time.
const shots = [
  [0, 'Puzzle', 'What holds a zipper shut?', 'Crop out the slider. Show both fabric strips pulling away from the centre.'],
  [3, 'Detail', 'Each bump fits a hollow.', 'Keep the colours consistent. The two faces should meet without overlapping.'],
  [7, 'Motion', 'The slider guides the teeth together.', 'Watch the join travel upwards. Only the rows behind the slider should meet.'],
  [12, 'Test', 'Pull sideways. The teeth stay locked.', 'Repeat the opening angle so the viewer can compare the two pulls.']
]
let active = -1
const cuts = shots.map(([start, title]) => {
  const button = document.createElement('button')
  button.textContent = title
  button.onclick = () => movie.seek(start)
  $('cuts').append(button)
  return button
})
function pull(distance) {
  for (const side of [-1, 1]) {
    const x = 180 + side * (119 + distance)
    line(x, 315, x - side * 38, 315, mint, 4)
    for (const dy of [-10, 10]) line(x, 315, x - side * 11, 315 + dy, mint, 4)
  }
}
function zipper(slider, tension) {
  // Alternate the two rows by one half pitch. Above the slider they diverge.
  for (const side of [-1, 1]) {
    const color = side < 0 ? blue : gold
    const offset = y => 24 + clamp((slider - y) / 195) * 78
    for (let y = 130; y < 497; y++) {
      const x = 180 + side * offset(y)
      line(x, y, x + side * (35 + tension), y, color + '60', 2)
    }
    for (let y = side < 0 ? 130 : 150; y < 497; y += 40) {
      const x = 180 + side * offset(y)
      box(side < 0 ? x - 7 : x - 32, y, 39, 18, color, 4)
      box(side < 0 ? x + 24 : x - 33, y - 3, 10, 24, color, 4)
    }
  }
  if (slider > 0) {
    box(136, slider - 45, 88, 90, '#ffffff31', 16)
    for (const side of [-1, 1]) line(180 + side * 36, slider - 36, 180, slider + 9, white, 5)
    line(180, slider + 9, 180, slider + 36, white, 5)
  }
}
function detail(progress) {
  const gap = 18 * (1 - progress)
  box(40 - gap, 243, 126, 144, blue, 12)
  box(128 - gap, 286, 78, 58, blue, 19)
  box(169 + gap, 243, 151, 144, gold, 12)
  box(162 + gap, 283, 47, 64, ink, 19)
  // Redraw the protrusion inside the socket.
  box(128 - gap, 286, 78, 58, blue, 19)
  label('BUMP', 90, 215, 14, blue)
  label('HOLLOW', 268, 420, 14, gold)
}
function draw(t) {
  const i = shots.findLastIndex(([s]) => t >= s)
  const [start, name, caption, hint] = shots[i]
  const end = shots[i+1]?.[0] ?? 15
  if (active !== i) {
    active = i
    cuts.forEach((button, n) => button.setAttribute('aria-pressed', n === i))
    $('shot').textContent = name + ' · ' + start + '–' + end + ' seconds'
    $('caption').value = caption
    $('hint').textContent = hint
  }
  backdrop('0' + (i + 1) + '  /  ' + name.toUpperCase(), '#c8b9fe')
  const u = (t - start) / (end - start)
  if (i === 1) detail(clamp(u * 2 - 0.35))
  else if (i === 2) zipper(485 - 350 * u, 0)
  else {
    const tension = 15 * Math.sin(Math.PI * clamp(u * 1.3))
    zipper(0, tension)
    pull(tension)
    if (i === 3) box(168, 305, 24, 24, mint, 9)
  }
  if (!$('muted').checked) {
    const lines = caption.match(/.{1,34}(?:\s|$)|.{1,34}/g) ?? []
    lines.forEach((s, n) => label(s.trim(), 180, 547 + n * 23, 17))
  }
}
const movie = studio('zipper', 15, draw)
$('caption').onfocus = movie.stop
$('caption').oninput = () => {
  shots[active][2] = $('caption').value
  movie.render()
}
$('muted').onchange = movie.render
$('export').onclick = () => {
  const stamp = t => '00:00:' + String(t).padStart(2, '0') + ',000'
  const cues = shots.flatMap(([start, , text], i) =>
    text.trim() ? [stamp(start) + ' --> ' + stamp(shots[i+1]?.[0] ?? 15) + '\n' + text.trim()] : [])
  if (!cues.length) return $('feedback').textContent = 'Add a caption first.'
  download('zipper.srt', 'text/plain', cues.map((cue, i) => (i+1) + '\n' + cue).join('\n\n') + '\n')
}
