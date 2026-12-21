// A timing diagram, not a physical simulation. One satellite illustrates broadcast direction.
const checkpoints = Array.from($('checks').children)
function draw(t) {
  const reverse = $('reverse').checked
  const arrival = +$('arrival').value
  const source = reverse ? 475 : 165
  const radius = (475 - 165) * t / 6
  const color = reverse ? '#ff9489' : blue
  backdrop(reverse ? 'REVERSED TAKE' : 'ONE-WAY BROADCAST', color)
  // Satellite with two solar arrays
  for (const x of [56, 214]) {
    box(x, 121, 90, 42, '#48689b', 4)
    for (let k = 1; k < 5; k++) line(x+k*18, 121, x+k*18, 163, blue, 1)
    line(x,142,x+90,142,blue,1)
  }
  box(143, 110, 74, 55, gold, 9)
  box(139, 475, 82, 111, white, 13)
  box(145, 481, 70, 99, t >= arrival ? mint : '#384357', 9)
  label(t >= arrival ? 'ON' : 'OFF',180,538,14,t >= arrival ? ink : white)
  line(180, 165, 180, 475, '#ffffff25', 1)
  const angle = reverse ? -Math.PI/2 : Math.PI/2
  ctx.beginPath()
  ctx.arc(180, source, radius, angle - 0.7, angle + 0.7)
  ctx.lineWidth = 4
  ctx.strokeStyle = color
  ctx.stroke()
  box(174,source + (reverse ? -radius : radius) - 6,12,12,color,6)
  label('TIME & DISTANCE NOT TO SCALE', 180, 615, 11)
  $('seconds').textContent = arrival.toFixed(1) + ' s'
  $('verdict').textContent = reverse ? 'Fix the source. The phone is receiving this broadcast. Turn off the reversed take.'
    : arrival < 6 ? 'Too early. The screen lights ' + (6-arrival) + ' s before contact. Move it to 6 s.'
    : 'Ready. The signal starts at the satellite and reaches the phone just as its screen lights up.'
  $('export').disabled = reverse || arrival < 6
  checkpoints.forEach((b,i) => b.setAttribute('aria-pressed', t === i*3))
}
const movie = studio('broadcast', 6, draw)
checkpoints.forEach((b,i) => b.onclick = () => movie.seek(i*3))
$('reverse').onchange = movie.render
$('arrival').oninput = () => movie.seek(+$('arrival').value)
$('export').onclick = () => download('broadcast.txt','text/plain',`Six-second vertical motion diagram, 9:16. Locked overhead view, navy grid.
Keep one satellite above a stationary phone. A single pale blue arc expands outwards from the satellite at constant speed. The phone only receives. Its display stays dark until contact. Hold the final frame. Add “Time & distance not to scale” in the edit.

Review the rendered clip:
0 s — The source is at the satellite. The phone is dark.
3 s — The leading edge is halfway down. Both objects remain still.
6 s — The edge meets the top of the phone. The screen turns green.

If the direction is reversed, replace the motion sentence with “The arc centre stays pinned to the satellite.” Keep the timing and camera unchanged.
If the screen lights too early, split the glow into a separate layer and keyframe it at contact.
`)
