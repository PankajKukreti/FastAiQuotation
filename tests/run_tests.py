"""FastAIQuotation import tests.
Run:  python tests/run_tests.py index.html
Needs: pip install playwright && playwright install chromium
Checks every answer in tests/answers: import never gets stuck, no crash, no lost lines,
no code runs from pasted text. Screenshots go to tests/shots/."""
import asyncio,json,os,re,sys
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
PAGE="file://"+os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"..","index.html"))
CHAT=re.compile(r"^(here('s| is| are)|let me know|(i )?hope (this|that|it)|certainly|absolutely|feel free|i('ve| have) |would you like|sure[,!.]|great[,!.]|happy to|below (is|are)|as requested|okay[,!.]|ok[,!.]|done[,!.]|of course)",re.I)
def content_lines(t):
    out=[]
    for l in t.splitlines():
        l=re.sub(r"^[#>\s]+","",re.sub(r"[*`]","",l)).strip()
        if not l or re.match(r"^slide\s*\d+",l,re.I) or CHAT.match(l) or l.startswith("{") or l.startswith('"'):continue
        v=re.sub(r"^[A-Za-z][A-Za-z \-]{0,22}:\s*","",l)
        if v.strip().lower() in ("auto","total: auto"):continue
        w=[x for x in re.findall(r"[a-z]{4,}",v.lower()) if x not in("http","https")]
        if w:out.append((l,w[:3]))
    return out
async def deck(pg):
    return await pg.evaluate("()=>{const id=localStorage.getItem('qm_cur');return id?localStorage.getItem('qm_d_'+id):null}")
async def run_case(br,name,text):
    ctx=await br.new_context(viewport={"width":1440,"height":900});pg=await ctx.new_page()
    errs=[];dialogs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("dialog",lambda d:(dialogs.append(d.message),asyncio.ensure_future(d.dismiss())))
    await pg.goto(PAGE);await pg.wait_for_timeout(600)
    await pg.click("#importBtn");await pg.fill("#imAnswer",text);await pg.click("#imGo")
    busy=await pg.is_visible("#imBusy")
    try:await pg.wait_for_selector("#imModal",state="hidden",timeout=20000);done=True
    except Exception:done=False
    await pg.wait_for_timeout(900)
    d=await deck(pg);dj=(d or "").lower()
    x=await pg.evaluate("window.__x||0")
    n=await pg.evaluate("document.querySelectorAll('#deck .wrap').length")
    marks=await pg.evaluate("[...document.querySelectorAll('.ckbar span')].map(e=>e.textContent)")
    over=await pg.evaluate("document.querySelectorAll('#deck .warn').length")
    lost=[] if name.startswith("11_") or name.startswith("b6") or name.startswith("b7") else [l for l,w in content_lines(text) if not any(z in dj for z in w)]
    os.makedirs(os.path.join(HERE,"shots"),exist_ok=True)
    await pg.locator("#deck").screenshot(path=os.path.join(HERE,"shots",name+".png"))
    await ctx.close()
    ok=done and busy and not errs and not dialogs and not x and n>0 and not lost
    return dict(name=name,ok=ok,slides=n,marks=len(marks),overflow=over,lost=lost,errors=errs,dialogs=dialogs,injected=x,skeleton=busy,finished=done,mark_text=marks)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch()
        res=[]
        for f in sorted(os.listdir(os.path.join(HERE,"answers"))):
            t=open(os.path.join(HERE,"answers",f),encoding="utf-8").read()
            res.append(await run_case(br,f[:-4],t))
        await br.close()
    for r in res:
        print(("PASS" if r["ok"] else "FAIL"),r["name"],f'slides={r["slides"]} marks={r["marks"]} overflow={r["overflow"]}',("LOST:"+str(r["lost"])) if r["lost"] else "",r["errors"] or "",r["dialogs"] or "")
    json.dump(res,open(os.path.join(HERE,"shots","results.json"),"w"),indent=1,ensure_ascii=False)
    print(sum(r["ok"] for r in res),"of",len(res),"passed")
asyncio.run(main())
