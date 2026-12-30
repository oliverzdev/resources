// Local demo. Crop a 720 x 1280 frame and supply the matching transparent cutout
// in sample() to use your own footage. No files are requested over the network.
const byId = id => document.getElementById(id)
const c = document.querySelector('canvas').getContext('2d',{willReadFrequently:true})
const plane = () => {
  const canvas = document.createElement('canvas')
  canvas.width = 720
  canvas.height = 1280
  return canvas.getContext('2d',{willReadFrequently:true})
}
const photo = plane(), subject = plane(), room = plane()
const v = {title:'',accent:'#ffa88a'}
const gradient = room.createLinearGradient(0,0,720,1280)
gradient.addColorStop(0,'#474779')
gradient.addColorStop(1,'#21192d')
room.fillStyle=gradient
room.fillRect(0,0,720,1280)
room.fillStyle='#87bae3'
room.fillRect(500,225,220,520)
room.fillStyle='#443653'
room.fillRect(595,225,8,520)
room.fillRect(500,465,220,8)
room.fillStyle='#17202d'
room.fillRect(0,965,720,315)
function sample(frame){
  const g=subject
  g.reset()
  g.translate(360+18*Math.sin(frame*Math.PI/36),0)
  function oval(x,y,w,h,fill){
    g.fillStyle=fill
    g.beginPath()
    g.ellipse(x,y,w,h,0,0,2*Math.PI)
    g.fill()
  }
  oval(0,840,264,233,'#ef755f')
  oval(0,625,68,88,'#d07c60')
  oval(0,457,160,196,'#221939')
  oval(0,492,145,173,'#ffbd89')
  oval(-51,335,119,60,'#221939')
  oval(92,363,74,64,'#221939')
  for(const side of [-1,1]){
    oval(62*side,490,54,51,'#272338')
    oval(62*side,490,46,43,'#ffcc9c')
    oval(62*side,490,10,frame===42?2:17,'#292337')
  }
  oval(0,573,36,6+10*Math.abs(Math.sin(frame*Math.PI/12)),'#993752')
  g.clearRect(-420,965,840,400)
  photo.drawImage(room.canvas,0,0)
  photo.drawImage(g.canvas,0,0)
}
const choose=byId('choose'), time=byId('time'), titleField=byId('title')
for(const [i,lesson] of lessons.entries())choose.add(new Option(String(i+1).padStart(2,'0')+' · '+lesson.name,i))
let handle, started
function paint(t){
  time.value=t
  lessons[choose.selectedIndex].draw(+time.value)
}
function stop(){
  cancelAnimationFrame(handle)
  handle=undefined
  byId('toggle').textContent='Play'
}
function play(){
  stop()
  started=performance.now()-(+time.value%3)*1000
  byId('toggle').textContent='Pause'
  function tick(now){
    const t=Math.min(3,(now-started)/1000)
    paint(t)
    if(t>=3)stop()
    else handle=requestAnimationFrame(tick)
  }
  handle=requestAnimationFrame(tick)
}
function select(){
  stop()
  const lesson=lessons[choose.selectedIndex]
  titleField.value=v.title=lesson.title
  for(const key of ['goal','how','exercise'])byId(key).textContent=lesson[key]
  paint(1.4)
}
choose.onchange=select
time.oninput=()=>{stop();paint(time.value)}
titleField.oninput=()=>{v.title=titleField.value;paint(time.value)}
byId('toggle').onclick=()=>handle===undefined?play():stop()
byId('restart').onclick=()=>{time.value=0;play()}
select()
