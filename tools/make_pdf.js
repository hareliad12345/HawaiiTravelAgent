// Usage: node tools/make_pdf.js trip/pdf/road-to-hana-4.12.html  -> writes .pdf next to it
const {chromium}=require('playwright');const path=require('path');
(async()=>{const src=path.resolve(process.argv[2]);const out=src.replace(/\.html$/,'.pdf');
const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+src);
await p.pdf({path:out,format:'A4',printBackground:true,margin:{top:'10mm',bottom:'10mm',left:'8mm',right:'8mm'}});
await b.close();console.log(out)})();
