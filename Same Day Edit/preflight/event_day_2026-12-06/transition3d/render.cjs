const pw=require('playwright-core'),http=require('http'),fs=require('fs'),path=require('path');
const D=process.argv[2],F=+process.argv[3];const types={'.html':'text/html','.js':'text/javascript'};
const srv=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return;}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d);});});
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));
 const b=await pw.chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const pg=await b.newPage({viewport:{width:1920,height:1080}});pg.on('pageerror',e=>console.error('pageerror',e.message));
 await pg.goto(`http://127.0.0.1:${srv.address().port}/index.html`);await pg.waitForFunction('window.READY===true',null,{timeout:60000});
 for(const [dir,name] of [[1,'f_L'],[-1,'f_R']]) for(let n=0;n<F;n++){const u=await pg.evaluate(([t,T,d])=>window.renderAt(t,T,d),[n,F,dir]);
   fs.writeFileSync(path.join(path.dirname(D),name,`f_${String(n).padStart(4,'0')}.png`),Buffer.from(u.split(',')[1],'base64'));}
 console.log('FINISHED');await b.close();srv.close();})().catch(e=>{console.error(e);process.exit(1);});
