# 10.0: the opening screen (src2/ui100.py) follows the loading, and nothing is drawn behind it
_K("const say=t=>{const e=$('load')","const say=t=>{window.__prog?.(t);const e=$('load')")
_K("function draw(){if(!POST.on","function draw(){if(st.mode==='intro'&&loaded&&!window.__hold&&!$('go').hidden)return;if(!POST.on")
_K("function begin(m){$('intro').hidden=true;","function begin(m){if(st.mode==='intro')window.__dive?.();$('intro').hidden=true;")
