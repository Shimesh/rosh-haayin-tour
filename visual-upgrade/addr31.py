
def R31(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
R31("l.sort((a,b)=>a[1]-b[1]);","l.sort((a,b)=>parseInt(a[1])-parseInt(b[1])||(String(a[1])<String(b[1])?-1:1));const HN=h=>parseInt(h[1]);")
R31("function house(s,n){const l=BYST[s.i]||[],e=l.find(h=>h[1]===n);","function house(s,n,x){const l=BYST[s.i]||[],e=l.find(h=>String(h[1])===n+(x||''))||l.find(h=>HN(h)===n);n=e&&x&&String(e[1])===n+x?e[1]:n;")
R31("sub:e[4]?'כתובת, לפי סדר הבתים':'כתובת'","sub:e[4]?'כתובת לפי רשימות העירייה':'כתובת לפי המפה הרשמית'")
R31("p=l.filter(h=>h[1]%2===n%2),a=p.filter(h=>h[1]<n).pop(),b=p.find(h=>h[1]>n);if(a&&b&&b[1]-a[1]<=24){const t=(n-a[1])/(b[1]-a[1]);","p=l.filter(h=>HN(h)%2===n%2),a=p.filter(h=>HN(h)<n).pop(),b=p.find(h=>HN(h)>n);if(a&&b&&HN(b)-HN(a)<=24){const t=(n-HN(a))/(HN(b)-HN(a));")
R31("sort((u,v)=>Math.abs(u[1]-n)-Math.abs(v[1]-n))[0];return c&&Math.abs(c[1]-n)<=6","sort((u,v)=>Math.abs(HN(u)-n)-Math.abs(HN(v)-n))[0];return c&&Math.abs(HN(c)-n)<=6")
R31(r"(\d{1,3})\s*[א-ד]?\s*$/)",r"(\d{1,3})\s*([א-ד]?)['׳]?\s*$/)")
R31("map(o=>house(o,n))","map(o=>house(o,n,num[2]))")
R31("k==='history')TAGS.push({n,x,z:-y,r:5});","k==='history')TAGS.push({n,x,z:-y,r:5});else if(k==='mall')TAGS.push({n,x,z:-y,r:2,m:1});else if(k==='shop'||k==='food'||k==='money'||k==='health')TAGS.push({n:n.length>26?n.slice(0,25)+'…':n,x,z:-y,r:8});")
R31("t.r===4?alt>190||D>90+alt*1.5:","t.r===4?alt>190||D>90+alt*1.5:t.r===8?alt>240||D>110+alt*1.7:")
R31("shop:['עסק','חנות']","shop:['עסק','חנות'],mall:['מרכז מסחרי','קניון מרכז קניות חנויות']")
R31("t.r===4?4:t.r===5?9:26","t.r===4?4:t.r===5?9:t.r===8?6:26")

R31("function shopFront(g,gl,signs,x,z,[,,a,w_,name,k]){const n=[Math.cos(a/100),-Math.sin(a/100)],","function shopFront(g,gl,signs,x,z,[,,a,w_,name,k,dp]){const n=[Math.cos(a/100),-Math.sin(a/100)],o0=dp?.62:0;x+=n[0]*o0;z+=n[1]*o0;const ")
R31(" B(0,.02,w,.2,3.02,3.78,SHOPS.get(name)||(SHOPS.set(name,c),c));signs.push({t:name,x:at(0,.24)[0],z:at(0,.24)[1],y:y+3.4,ry:Math.atan2(n[0],n[1]),s:Math.min(w*.94,3.7)});"," const big=w>7.5;if(o0)B(0,-.7,w,.7,-.6,big?4.75:3.9,'#dcd9d0',PLAST,2);B(0,.02,w,.2,3.02,big?4.75:3.78,SHOPS.get(name)||(SHOPS.set(name,c),c));signs.push({t:name,x:at(0,.24)[0],z:at(0,.24)[1],y:y+(big?3.88:3.4),ry:Math.atan2(n[0],n[1]),s:big?7.8:Math.min(w*.94,3.7)});")
R31("if(k===1||q%3===0){const s=1.5","if(w<7.5&&(k===1||q%3===0)){const s=1.5")
