from flask import Flask, jsonify, request, render_template_string
from catalog_store import search_catalog
app = Flask(__name__)
DATA = [{"id":1,"name":"Construction permits","category":"Construction","records":25000},{"id":2,"name":"Government procurement","category":"Government","records":10000},{"id":3,"name":"Real estate market","category":"Real estate","records":20000},{"id":4,"name":"Industrial suppliers","category":"Industry","records":10000}]
@app.get("/api/catalog")
def catalog():
    q=request.args.get("q","").strip()
    category=request.args.get("category","").strip()
    if len(q)>200 or len(category)>100: return jsonify({"error":"Filter too long"}),400
    return jsonify({"sample":True,"datasets":search_catalog(q,category,DATA)})
@app.get("/health")
def health():
    return {"status":"ok"}
@app.get("/")
def home():
    return render_template_string("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>VERIDATA | Catalog</title><style>body{font:16px system-ui;background:#f4f7fa;color:#14243b;margin:0}header{background:#14243b;color:white;padding:24px}main{max-width:960px;margin:auto;padding:24px}input{padding:12px;width: min(90%,500px);border:1px solid #8895a5;border-radius:8px}#results{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-top:24px}article{background:white;padding:20px;border-radius:12px;border:1px solid #dce3eb}small{color:#526479}</style><header><strong>VERIDATA Intelligence</strong></header><main><h1>Discover business datasets</h1><p>Demonstration catalog — illustrative record counts, not verified inventory.</p><label for="q">Search datasets</label><p><input id="q" placeholder="Construction, government, industry"></p><section id="results" aria-live="polite"></section></main><script>const q=document.getElementById('q'),r=document.getElementById('results');let seq=0;async function load(){const s=++seq;try{const res=await fetch('/api/catalog?q='+encodeURIComponent(q.value));if(!res.ok)throw Error();const data=await res.json();if(s!==seq)return;r.replaceChildren();for(const d of data.datasets){const a=document.createElement('article');for(const [tag,value] of [['small',d.category],['h2',d.name],['p',d.records.toLocaleString()+' illustrative records']]){const e=document.createElement(tag);e.textContent=value;a.append(e)}r.append(a)}if(!data.datasets.length)r.textContent='No matching datasets.'}catch{if(s===seq)r.textContent='Unable to load catalog. Try again.'}}q.addEventListener('input',load);load()</script></html>""")
if __name__=="__main__":
    app.run()
