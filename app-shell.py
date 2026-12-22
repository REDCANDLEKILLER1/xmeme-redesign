import pathlib
site=pathlib.Path(".")
css='''
<style>
/* APP SHELL */
.burger{display:flex;flex-direction:column;gap:5px;background:rgba(0,255,0,.08);border:1px solid rgba(0,255,0,.4);border-radius:12px;padding:11px 12px;cursor:pointer}
.burger span{display:block;width:20px;height:2px;background:#00ff00;border-radius:2px;transition:.3s}
.burger.open span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.burger.open span:nth-child(2){opacity:0}
.burger.open span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.menu-overlay{position:fixed;inset:0;z-index:90;background:rgba(3,6,16,.96);backdrop-filter:blur(14px);display:flex;flex-direction:column;justify-content:center;padding:90px 34px 40px;opacity:0;pointer-events:none;transition:opacity .35s}
.menu-overlay.open{opacity:1;pointer-events:auto}
.menu-overlay a.big{font-size:clamp(34px,8vw,54px);font-weight:800;color:#fff;text-decoration:none;padding:10px 0;border-bottom:1px solid rgba(0,255,0,.15);display:flex;justify-content:space-between;align-items:center;transform:translateY(16px);opacity:0;transition:.45s}
.menu-overlay.open a.big{transform:none;opacity:1}
.menu-overlay a.big small{font-size:13px;color:#00ff00;font-weight:700;letter-spacing:.14em}
.menu-overlay a.big.active{color:#00ff00}
.menu-foot{margin-top:28px;color:#8fa3c8;font-size:14px}
.tabbar{display:none}
@media(max-width:860px){
 nav.main{display:none!important}
 .header-cta{display:none!important}
 .tabbar{display:flex;position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:95;background:rgba(7,11,26,.92);backdrop-filter:blur(16px);border:1px solid rgba(0,255,0,.35);border-radius:22px;padding:8px 4px;box-shadow:0 12px 40px rgba(0,0,0,.6)}
 .tabbar a{flex:1;text-align:center;color:#8fa3c8;text-decoration:none;font-size:11px;font-weight:700;padding:4px 0 2px;border-radius:16px}
 .tabbar a .ic{display:block;font-size:19px;line-height:1.25}
 .tabbar a.active{color:#04150a;background:#00ff00}
 body{padding-bottom:92px}
}
main{animation:pagein .5s ease both}
@keyframes pagein{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){main{animation:none}.menu-overlay a.big{transition:none}}
</style>
'''
pages={"index.html":("Home","⌂"),"history.html":("History","Σ"),"team.html":("Team","◉"),"whitepaper.html":("Paper","▤")}
subs={"index.html":"The showpiece","history.html":"Three years, one cube","team.html":"Behind the cube","whitepaper.html":"The important stuff"}
for fname in pages:
    p=site/fname; s=p.read_text()
    if "APP SHELL" in s: continue
    s=s.replace("</head>",css+"</head>")
    # burger into header after nav
    s=s.replace('<a class="btn btn-green btn-sm header-cta"',
      '<button class="burger" id="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>\n    <a class="btn btn-green btn-sm header-cta"')
    menu='<div class="menu-overlay" id="menuOverlay" aria-hidden="true">'
    for i,(f,(label,ic)) in enumerate(pages.items()):
        act=' active' if f==fname else ''
        menu+=f'<a class="big{act}" style="transition-delay:{i*60}ms" href="{f}">{label}<small>{subs[f]}</small></a>'
    menu+='<a class="big" style="transition-delay:240ms" href="index.html#trading">Trading<small>Five venues</small></a>'
    menu+='<div class="menu-foot">XMΣMΣ · The #1 XRP memecoin · Make good choices.</div></div>'
    tabs='<nav class="tabbar" aria-label="App tabs">'
    for f,(label,ic) in pages.items():
        act=' class="active"' if f==fname else ''
        tabs+=f'<a{act} href="{f}"><span class="ic">{ic}</span>{label}</a>'
    tabs+='<a href="index.html#trading"><span class="ic">⇄</span>Trade</a></nav>'
    js='''<script>
(function(){var b=document.getElementById('burger'),m=document.getElementById('menuOverlay');
function toggle(force){var open=force!==undefined?force:!m.classList.contains('open');
m.classList.toggle('open',open);b.classList.toggle('open',open);
b.setAttribute('aria-expanded',open);m.setAttribute('aria-hidden',!open);
document.body.style.overflow=open?'hidden':'';}
b.addEventListener('click',function(){toggle()});
m.addEventListener('click',function(e){if(e.target.closest('a'))toggle(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')toggle(false)});})();
</script>'''
    s=s.replace("</body>",menu+tabs+js+"</body>")
    p.write_text(s)
print("shell in")
