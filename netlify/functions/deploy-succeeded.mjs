// Netlify runs this by itself after every successful publish.
// It tells Bing and the other IndexNow search engines which pages changed. The key is public by design.
const SITE='https://whetora.com',KEY='014dc83579efd37ee52d39268983f316';
export async function handler(event){
  try{
    const p=JSON.parse(event.body||'{}').payload||{};
    if(p.context&&p.context!=='production')return{statusCode:200,body:'skipped'};
    const xml=await(await fetch(SITE+'/sitemap.xml',{cache:'no-store'})).text();
    const all=[...xml.matchAll(/<loc>(.*?)<\/loc><lastmod>(.*?)<\/lastmod>/g)].map(m=>({u:m[1],d:Date.parse(m[2])}));
    const newest=Math.max(...all.map(x=>x.d)),urlList=all.filter(x=>x.d>newest-6*864e5&&x.u.startsWith(SITE+'/')).map(x=>x.u);
    if(!urlList.length)return{statusCode:200,body:'nothing new'};
    const r=await fetch('https://api.indexnow.org/indexnow',{method:'POST',headers:{'Content-Type':'application/json; charset=utf-8'},body:JSON.stringify({host:'whetora.com',key:KEY,keyLocation:SITE+'/'+KEY+'.txt',urlList})});
    console.log('IndexNow',r.status,urlList.length,'pages');
  }catch(e){console.log('IndexNow failed',e.message)}
  return{statusCode:200,body:'done'};
}
