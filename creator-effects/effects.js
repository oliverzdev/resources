const W=432,H=768,bottom=569,PI=Math.PI,tau=2*PI
const lessons=[]
// Blade Slice
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const d=48*q
  for(let i=0;i<4;i++){
    const y=i*240-100
    c.save();c.beginPath();c.moveTo(0,y+104);c.lineTo(W,y);c.lineTo(W,y+241);c.lineTo(0,y+345);c.clip()
    place(bg,1+.26*q,(i%2?1:-1)*d,0);c.restore()
    line([[0,y+104],[W,y]],lime,2*q+.01)
  }
  layer(216,641,q,-.236,()=>text(title,0,0,68,paper,380,'italic','Georgia'))
}

lessons.push({ ...{"id": "blade-slice", "name": "Blade Slice", "goal": "Cut on the word you want people to remember.", "how": "Split the picture into four diagonal strips. Enlarge the image 26% before sliding adjacent strips in opposite directions. Hold for one beat and put them back.", "exercise": "Move each strip 48 pixels on a 432-pixel canvas. Pause at maximum separation and look for empty corners.", "title": "SLICE"}, draw })
}

// Clone Row
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  box(0,0,W,H,'rgba(4,18,23,'+q*.68+')')
  for(const i of [2,1]){
    const p=ease(t,.04+.12*i,.61+.12*i)*(1-ease(t,1.49+.055*i,1.94))
    c.globalAlpha=p*(1-.18*i)
    for(const dir of [-1,1])place(fg,1-.19*i,dir*p*i*103,-42*i)
  }
  c.globalAlpha=1
  place(fg)
  layer(216,88,q,0,()=>{
   text('01     /     03     /     05',0,-30,12,lime,340,'normal','monospace')
   text(title,0,12,56,paper,398,'italic','Georgia')
  })
  c.drawImage(bg,0,872,720,408,0,523.2,W,244.8)
}

lessons.push({ ...{"id": "clone-row", "name": "Clone Row", "goal": "Make one presenter look like a team.", "how": "Keep the original in front. Put two smaller copies behind each shoulder. Start the outer pair 0.18 seconds after the inner pair and bring them back before the next sentence.", "exercise": "Mute all copies. Check that the center face stays clear and there is only one voice.", "title": "In good company"}, draw })
}

// Code Body
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function pixelsOf(src){
  const a=document.createElement('canvas')
  a.width=W;a.height=H
  const g=a.getContext('2d')
  g.drawImage(src.canvas,0,0,W,H)
  return g.getImageData(0,0,W,H).data
}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const px=pixelsOf(subject),edge=q*H
  c.save();c.beginPath();c.rect(0,0,W,edge);c.clip()
  box(0,0,W,H,ink)
  for(let y=0;y<H;y+=9)for(let x=1;x<W;x+=6){
   const j=4*(y*W+x)
   if(px[j+3]<115)continue
   const l=(px[j]+px[j+1]+px[j+2])/3
   const shirt=y>331&&l<107
   c.globalAlpha=.24+.76*Math.min(1,l/150)
   const alphabet=title+'+%#<>'
   text(alphabet[(x*37+y*41+Math.floor(seconds*3))%alphabet.length],x,y,10,shirt?'#ff755c':paper,6,'bold','monospace')
  }
  c.restore();box(0,edge,W,1,lime)
}

lessons.push({ ...{"id": "code-body", "name": "Code Body", "goal": "Turn a dark shirt into a field of type.", "how": "Mask the presenter. Sample a grid of brightness values and use dense letters in dark areas. Change the letters three times per second while the mask follows every frame.", "exercise": "Try your initials as the alphabet. Squint at the preview and check whether the face still reads.", "title": "0101"}, draw })
}

// Comic Hit
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function pixelsOf(src){
  const a=document.createElement('canvas')
  a.width=W;a.height=H
  const g=a.getContext('2d',{willReadFrequently:true})
  g.drawImage(src.canvas,0,0,W,H)
  return g.getImageData(0,0,W,H).data
}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  c.globalAlpha=q;box(0,0,W,H,paper)
  for(let i=0;i<66;i++)layer(216,316,1,tau*i/66,()=>{box(143+29*Math.sin(i*7+t*3.2),0,510,1+i%4,i%2?ink:"#a58d67")})
  const px=pixelsOf(subject)
  for(let y=0;y<H;y+=4)for(let x=0;x<W;x+=4){
   const j=4*(y*W+x)
   if(px[j+3]<99)continue
   box(x,y,4,4,paper);c.beginPath();c.arc(x+2,y+2,3.65*(1-Math.min(1,px[j+1]/166)),0,tau);c.fillStyle=ink;c.fill()
  }
  layer(216,556,q,0,()=>{box(-205,-64,410,128,ink);text(title,0,5,110,paper,388,'900')})
}

lessons.push({ ...{"id": "comic-hit", "name": "Comic Hit", "goal": "Freeze a punchline in a comic panel.", "how": "Mark the stressed syllable. Build a halftone portrait from small dots and aim thin rays at the shoulders. Bring in a short word below the chin.", "exercise": "Use one syllable. Check the rays do not cross the eyes and the caption clears the subtitles.", "title": "IMPACT"}, draw })
}

// Day Dial
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  c.globalAlpha=q
  box(0,0,W,H,paper)
  layer(216,270,.83+.17*q,-.45+.72*ease(t,.06,1.93),()=>{
    for(let i=0;i<60;i++)layer(0,0,1,i*tau/60,()=>{
      box(-1,-204,2,i%5?9:24,ink)
      if(i%5===0)text(String(i/5||12),0,-160,26,ink,63,'bold','Georgia')
    })
  })
  layer(216,270,1,t*3.2,()=>box(-3,-197,6,236,'#f0462a',3))
  box(112,20,208,28,ink,2);text(title,216,35,14,lime,190)
  for(let j=0;j<3;j++){
   c.beginPath();c.arc(216,270,209-j*3,0,tau);c.strokeStyle=ink;c.lineWidth=j===0?1.6:.5;c.stroke()
  }
  c.globalAlpha=1;place(fg)
  c.drawImage(bg,0,872,720,408,0,523.2,W,244.8)
}

lessons.push({ ...{"id": "day-dial", "name": "Day Dial", "goal": "Show a time change without cutting away.", "how": "Place the clock behind the speaker. Draw 60 marks with a longer mark every five steps. Ease the dial into its final angle and hold the last hour.", "exercise": "Try morning to evening. Check that the hands and the hour can be read together.", "title": "A  DAY  IN  MOTION"}, draw })
}

// Dolly Zoom
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  c.save()
  c.beginPath();c.rect(0,0,W,525);c.clip()
  layer(216,272,1+q*.38,0,()=>{
    c.drawImage(bg,0,0,720,255,-216,-272,W,526)
    const light=c.createRadialGradient(-137,0,4,-137,0,167)
    light.addColorStop(0,'#f7deb155');light.addColorStop(1,'#fbcb6f00')
    box(-216,-272,W,525,light)
    for(let i=0;i<3;i++){
      const x=61+i*21
      box(x,-163,16,340,'#0c211d',3)
      box(x,-163,1,340,'#698474')
    }
    box(-143,26,4,230,'#9f7746');box(-163,-22,44,48,'#e4b975',18)
    box(-160,-19,38,42,'#f9d799',16)
    text(title,0,-127,34,paper,248,'italic','Georgia')
  })
  c.restore()
  place(fg)
  c.drawImage(bg,0,872,720,408,0,523.2,W,244.8)
}

lessons.push({ ...{"id": "depth-push", "name": "Dolly Zoom", "goal": "Push the room forward while the presenter stays still.", "how": "Use a locked shot and a matching empty room. Hold the person at the original size. Scale the room toward the face and reverse the move over the final beat.", "exercise": "Start with a 15% push. Check the hairline for a second silhouette before increasing it.", "title": "Perspective"}, draw })
}

// Head Stack
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const lines=['Record','Edit','Colour','Publish',title]
  for(let i=0;i<5;i++){
   const p=ease(t,.14*i,.55+.14*i)*(1-ease(t,1.27+(4-i)*.065,1.72+(4-i)*.065))
   const settle=Math.max(0,t-.55-.14*i)
   const bounce=9*Math.exp(-8*settle)*Math.sin(22*settle)
   layer(214+10*Math.sin(i*3.7),-60+(219-29*i)*p+bounce,1,.065*Math.sin(i*5+t),()=>{
    c.shadowColor='#061b15aa';c.shadowBlur=7;c.shadowOffsetY=4
    box(-62,-16,124,32,i===4?lime:paper,3);c.shadowBlur=0;c.shadowOffsetY=0
    text(lines[i],0,1,20,ink,107,'bold','Georgia')
   })
  }
  place(fg)
}

lessons.push({ ...{"id": "head-stack", "name": "Head Stack", "goal": "Build a list above the speaker.", "how": "Leave space above the hair. Drop the lowest label first, then the next four. Add one small settling bounce and lift the top label away first.", "exercise": "Use five short verbs. Pause after the fifth landing and make sure every line can be read.", "title": "Plan"}, draw })
}

// Layer Explode
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  box(0,0,W,H,ink)
  for(let i=0;i<3;i++){
    c.save();c.translate(216+(i-1)*108*ease(t,.05+.09*i,.81+.09*i)*(1-ease(t,1.24+.08*i,1.82+.08*i)),384+(i-1)*46*q)
    c.transform(1-.58*q,-.18*q,0,1-.36*q,0,0);c.translate(-216,-384)
    if(i===0){
      place(bg)
      c.globalAlpha=ease(q,0,.14)
      c.filter="blur(15px)";c.drawImage(bg,0,0,90,1280,-10,-15,242,H+30)
      c.drawImage(bg,638,0,82,1280,210,-15,242,H+30)
    }
    if(i===1)place(fg)
    if(i===2){
      text(title,216,77,102,paper,388,'normal','Georgia')
      text('exploded',216,155,81,lime,389,'italic','Georgia')
    }
    c.strokeStyle=paper;c.lineWidth=2*q;c.strokeRect(0,0,W,H)
    c.restore()
  }
}

lessons.push({ ...{"id": "layer-explode", "name": "Layer Explode", "goal": "Show how a finished picture was built.", "how": "Separate the room, presenter and title. Move the three planes apart with a slight delay. Hold the expanded view, then reverse the spacing.", "exercise": "Use a one-word title. Check the joined frame against the untouched original.", "title": "Layers"}, draw })
}

// Letter Dive
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const p=ease(t,.29,1.84)
  c.save();box(0,0,W,H,paper);c.globalCompositeOperation='destination-out'
  layer(216,350,1+34*p*p,0,()=>text(title,0,0,211,ink,426,'normal','Georgia'))
  c.restore();c.globalCompositeOperation='destination-over';place(bg,1.18-.18*p);c.globalCompositeOperation='source-over'
  c.globalAlpha=p;place(bg,1.18-.18*p)
}

lessons.push({ ...{"id": "letter-dive", "name": "Letter Dive", "goal": "Travel through one letter into a live shot.", "how": "Use a heavy word as a mask over the opening frame. Center the zoom on a thick stroke and enlarge it until the footage fills the screen.", "exercise": "Try the letter O. If the screen goes blank, move the anchor off the hole and onto the stroke.", "title": "Dive"}, draw })
}

// Live Cursor
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function badge(label,x,y,w,fill,color){
  c.fillStyle=fill;c.beginPath();c.roundRect(x-w/2,y-10,w,20,5);c.fill()
  c.font='600 11px Arial';c.textAlign='center';c.textBaseline='middle';c.fillStyle=color;c.fillText(label,x,y+1,w-8)
}
function draw(seconds){
  sample(Math.min(71,Math.max(0,Math.floor(seconds*24+.0001))))
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const e=(a,b)=>ease(seconds,a,b)
  const active=e(.31,.91)-e(2.21,2.94)
  const dx=active*(46-97*e(1,1.64)),dy=-active*(76+43*e(.83,1.45))
  const scale=1-.33*active
  const x=216+dx-199*scale,y=bottom+dy-399*scale,w=398*scale,h=399*scale

  c.drawImage(room.canvas,0,0,W,H)
  c.save()
  c.translate(216+dx,bottom+dy);c.scale(scale,scale)
  c.shadowColor='#0006';c.shadowBlur=active*23;c.shadowOffsetY=active*13
  c.drawImage(subject.canvas,-216,-bottom,W,H)
  c.restore()
  const accent=v.accent
  c.globalAlpha=e(.12,.28)-e(1.96,2.16)
  c.strokeStyle=accent;c.lineWidth=1.4;c.strokeRect(x,y,w,h)
  for(const u of [0,.5,1])for(const b of [0,.5,1]){
    if(u===.5&&b===.5)continue
    c.fillStyle='#fffefa';c.fillRect(x+w*u-4,y+h*b-4,8,8);c.strokeRect(x+w*u-4,y+h*b-4,8,8)
  }
  badge(Math.round(w*5/3)+' × '+Math.round(h*5/3),216+dx,y-20,83,accent,'#211e17')
  c.globalAlpha=e(.04,.23)-e(2.25,2.51)
  const drop=e(1.83,2.37)
  c.translate(x+w*.79+38*(1-e(0,.36))+103*drop,y+h*.74+160*(1-e(0,.36))+175*drop)
  c.shadowColor='#0008';c.shadowBlur=5;c.shadowOffsetY=2
  c.fillStyle='#fff';c.strokeStyle='#172423';c.lineWidth=1.3
  const arrow=new Path2D('M0 0L2 30L10 23L16 36L23 33L16 20L27 20Z')
  c.stroke(arrow);c.fill(arrow)
  badge(v.title,-9,49,77,'#163c33','#fff')
}

lessons.push({ ...{"id": "live-cursor", "name": "Live Cursor", "goal": "Let a pointer pick up the presenter.", "how": "Use a locked background. Put the presenter and selection box in one group. Move the pointer in, press, drag the group, release and let the pointer leave.", "exercise": "Scrub to the middle of the drag. The box must follow the presenter while the room stays fixed.", "title": "Presenter"}, draw })
}

// Orbit Ring
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const letters=Array.from(('   '+title+'   •   ').repeat(3))
  for(const front of [false,true]){
   if(front)place(fg)
   for(let i=0;i<letters.length;i++){
    const a=t*1.35-i*tau/letters.length,z=Math.sin(a)
    if((z>0)!==front)continue
    const x=174*Math.cos(a),y=85*z-14*Math.cos(a)
    layer(216+x,311+y,(.82+.25*z)*q,0,()=>{
     c.globalAlpha=front?1:.54
     c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=6
     text(letters[i],0,0,32,front?paper:lime,28,'normal','Georgia')
    })
   }
  }
}

lessons.push({ ...{"id": "orbit-ring", "name": "Orbit Ring", "goal": "Wrap a readable phrase around a head.", "how": "Repeat a short phrase around an ellipse. Draw the back letters first, then the presenter, then the front letters. Keep each letter upright as it travels.", "exercise": "Move the front arc below the mouth. Pause at both edges and look for upside-down letters.", "title": "ORBIT"}, draw })
}

// Particle Drift
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  box(0,0,W,H,ink)
  for(let y=0;y<H;y+=24)for(let x=0;x<W;x+=24)box(x,y,2,2,'#4e6364')
  text(title,216,302,99,paper,394,'italic','Georgia')
  for(let y=0;y<H;y+=6)for(let x=0;x<W;x+=6){
   const a=Math.sin(x*12.9+y*1.72),p=ease(t+(x/W)*.71+.12*a,.85,1.86)
   c.globalAlpha=1-p*p
   c.drawImage(fg,x*5/3,y*5/3,10,10,x+p*(340+145*a),y+p*(a*182-180),6-3*p,6-3*p)
  }
}

lessons.push({ ...{"id": "particle-drift", "name": "Particle Drift", "goal": "Dissolve a silhouette from one side.", "how": "Divide the cutout into small tiles. Start the rightmost tiles first. Give each tile a fixed direction and fade it as it travels, revealing a word behind it.", "exercise": "Replay the same second twice. The same tile should travel along the same path.", "title": "Gone."}, draw })
}

// Post Wall
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,fg=subject.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  c.globalAlpha=q;box(0,0,W,H,ink)
  for(let i=0;i<48;i++){
    const j=(i*7+f)%72,x=i%8*54,y=94+Math.floor(i/8)*74
    const z=ease(t,.04+i*.011,.74+i*.011)
    c.globalAlpha=q*(.65+.16*(i%3))
    sample(j)
    c.drawImage(photo.canvas,0,136,720,1000,x,y+80*(1-z),52,72)
  }
  sample(f)
  c.globalAlpha=q
  text(title+'  /  '+String(f+1).padStart(2,'0'),216,53,38,paper,380,'normal','Georgia')
  c.globalAlpha=1;place(fg)
  c.drawImage(bg,0,872,720,408,0,523.2,W,244.8)
}

lessons.push({ ...{"id": "post-wall", "name": "Post Wall", "goal": "Show several moments behind one speaker.", "how": "Sample a different time for each card. Arrange the cards in a grid behind the cutout. Start each row slightly later and let the last row settle.", "exercise": "Use one continuous clip. Make sure the cards show different moments and the foreground stays sharp.", "title": "Studio archive"}, draw })
}

// Press Cover
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  layer(216,384,1.24-.24*q,.18*(1-q),()=>{
   c.globalAlpha=q;c.translate(-216,-384)
   box(0,0,W,H,paper)
  for(let y of [16,75,78,101,213,687,693,738])line([[11,y],[421,y]],ink,1)
  text(title,216,49,48,ink,303,'bold','Georgia')
  text('WEEKEND EDITION      /      MOTION DESIGN      /      VOL. 20',216,91,10,ink,396,'normal','monospace')
  text('CREATOR EFFECTS',216,145,52,ink,407,'bold','Georgia')
  text('in one minute of motion',216,187,31,ink,396,'italic','Georgia')
  for(const x of [10,347]){
   text(x===10?'BEHIND':'DESIGN',x+37,232,16,ink,73,'bold','Georgia')
   for(let i=0;i<87;i++){
    if(i%17===0)continue
    for(let k=0;k<5;k++)box(x+k*15,241+i*5,11+Math.sin(i*12+k)*3,1.65,'#655f51')
   }
  }
  c.filter='grayscale(1) contrast(1.3)'
  c.drawImage(bg,135,158,450,800,92,223,248,441);c.filter='none'
  text('THE ART OF THE MOVING IMAGE',216,676,11,ink,243,'bold','Georgia')
  text('EvolveCut     /     The Visual Journal',216,716,17,ink,391,'italic','Georgia')
  })
}

lessons.push({ ...{"id": "press-cover", "name": "Press Cover", "goal": "Turn a portrait into a magazine cover.", "how": "Reserve a clean window for the face. Set a short masthead and two side columns. Bring the page in slightly enlarged and tilted, then settle upright.", "exercise": "Use your own series name. Make sure the page edges stay visible at the final angle.", "title": "The Daily Reel"}, draw })
}

// Rack Shift
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  const shift=ease(t,.28,1.58)
  c.filter='blur('+((1-shift)*8)+'px)';place(bg,1.12);c.filter='none'
  c.filter='blur('+(shift*12)+'px)';c.globalAlpha=1-shift*.76
  text(title,216,425+90*shift,110,paper,400,'italic','Georgia')
}

lessons.push({ ...{"id": "rack-shift", "name": "Rack Shift", "goal": "Move attention from a headline to a face.", "how": "Start with sharp text over a soft image. As the speaker starts, reduce the image blur while softening and lowering the title. Hold the sharp face at the end.", "exercise": "Stop halfway and check that the title moves out of the eyes. Leave half a second of clear footage.", "title": "Focus"}, draw })
}

// Studio Note
{
function ease(x,a,b){let p=Math.max(0,Math.min(1,(x-a)/(b-a)));return p*p*(3-2*p)}
function layer(x,y,z,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);fn();c.restore()}
function box(x,y,w,h,color,r=0){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function text(word,x,y,size,color,max=400,font='bold',face='Arial'){
  c.fillStyle=color;c.textAlign='center';c.textBaseline='middle'
  c.font=font+' '+size+'px '+face;c.fillText(word,x,y,max)
}
function line(points,col,width=1){
  c.strokeStyle=col;c.lineWidth=width;c.beginPath()
  for(const [x,y] of points)c.lineTo(x,y)
  c.stroke()
}
function place(img,z=1,x=0,y=0){c.drawImage(img,216*(1-z)+x,300*(1-z)+y,W*z,H*z)}
function pixelsOf(src){
  const a=document.createElement('canvas')
  a.width=W;a.height=H
  const g=a.getContext('2d',{willReadFrequently:true})
  g.drawImage(src.canvas,0,0,W,H)
  return g.getImageData(0,0,W,H).data
}
function draw(seconds){
  const t=seconds*2/3
  const f=Math.max(0,Math.min(71,Math.floor(seconds*24+.0001)))
  sample(f)
  c.reset();c.scale(c.canvas.width/W,c.canvas.height/H)
  const bg=photo.canvas,ink='#0c231d',paper='#f5eedc',lime=v.accent
  const q=ease(t,.04,.79)*(1-ease(t,1.24,1.98)),title=v.title
  place(bg)
  c.globalAlpha=q
  box(0,0,W,H,'#dee0c9')
  const green='#244c3d',px=pixelsOf(photo)
  for(let i=0;i<37;i++){
   c.beginPath()
   for(let y=16;y<=750;y+=3)c.lineTo(216+Math.cos(y/13+i*.15)*(175+i*.4),y)
   c.strokeStyle='#638171';c.lineWidth=.22;c.stroke()
  }
  for(let i=0;i<4;i++){
   c.strokeStyle=green;c.lineWidth=i===1?3:1;c.strokeRect(10+i*4,12+i*4,412-i*8,744-i*8)
  }
  for(const y of [75,690]){
   box(29,y-45,374,90,'#dee0c9')
   text('S T U D I O    •    E D I T I O N',216,y-17,13,green)
   text(title,216,y+15,30,green,348,'normal','Georgia')
  }
  for(let i=0;i<23;i++){
   c.beginPath();c.ellipse(216,363,171+i,223+i,Math.sin(i*.22+t)*.055,0,tau)
   c.strokeStyle=green;c.lineWidth=.75;c.stroke()
  }
  c.save();c.beginPath();c.ellipse(216,363,170,222,0,0,tau);c.clip()
  box(0,0,W,H,'#e8e5c9')
  for(let y=138;y<588;y+=2)for(let x=41;x<391;x+=2){
   const a=Math.round(214+(x-216)*.53),b=Math.round(262+(y-349)*.53),j=4*(b*W+a)
   const l=Math.min(1,(px[j]+px[j+1]*2+px[j+2])/725)
   box(x,y+Math.sin(x*.04+y*.025)*2,2.12,2*(1-l),green)
  }
  c.restore()
  box(48,542,336,88,'#e8e5c9',4)
  text(Math.round(174953*ease(t,.1,1.3)).toLocaleString('en-US'),216,585,78,green,310,'normal','Georgia')
}

lessons.push({ ...{"id": "studio-note", "name": "Studio Note", "goal": "Make an engraved portrait for a milestone.", "how": "Sample the portrait brightness and map darker areas to denser ink lines. Frame the face with ovals. Count up to your own milestone and leave the final digits still.", "exercise": "Use a fictional studio ticket with a custom label. Check that the last digit does not shift the line.", "title": "Motion Bureau"}, draw })
}
