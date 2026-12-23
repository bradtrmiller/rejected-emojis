// Draws PNGs (1024x1024, transparent) from the SVGs.   node tools/render.js [name ...]   (extras: node tools/render.js extras [name ...])
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const args=process.argv.slice(2),extras=args[0]==='extras';
const root=path.join(__dirname,'..',extras?'extras':''),names=extras?args.slice(1):args;
(async()=>{
  const files=names.length?names.map(n=>n.replace(/\.svg$/,'')+'.svg'):fs.readdirSync(root+'/svg').filter(f=>f.endsWith('.svg'));
  const missing=files.filter(f=>!fs.existsSync(`${root}/svg/${f}`));
  if(missing.length){console.log('No SVG found for:',missing.join(', '));process.exit(1)}
  const browser=await chromium.launch(); let warn=0;
  await Promise.all([0,1,2].map(async k=>{
    const page=await browser.newPage({viewport:{width:1024,height:1024}});
    for(let i=k;i<files.length;i+=3){
      const f=files[i],svg=fs.readFileSync(`${root}/svg/${f}`,'utf8');
      await page.setContent('<style>body{margin:0;background:transparent}svg{display:block;width:1024px;height:1024px}</style>'+svg);
      const png=await page.screenshot({omitBackground:true}); fs.writeFileSync(`${root}/png/${f.replace('.svg','.png')}`,png);
      const cut=await page.evaluate(async d=>{const im=new Image();im.src='data:image/png;base64,'+d;await im.decode();const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');x.drawImage(im,0,0);const a=x.getImageData(0,0,1024,1024).data;for(let i=0;i<1024;i++)for(const p of [i,1023*1024+i,i*1024,i*1024+1023])if(a[p*4+3])return true;return false},png.toString('base64'));
      if(cut){warn++;console.log('WARNING: artwork touches the edge:',f)}
    }}));
  await browser.close(); console.log(`${files.length} PNGs drawn, ${warn} warnings`);
})();
