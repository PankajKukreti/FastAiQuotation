"""Rebuild index.html from the small source files.
Run from the project folder:   python src/build.py
It puts the textures, fonts and PowerPoint library inside one file, so index.html works offline."""
import base64,os
SRC=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(SRC);A=os.path.join(SRC,"assets")
def b64(p):return base64.b64encode(open(os.path.join(A,p),"rb").read()).decode()
s=open(os.path.join(SRC,"index.src.html"),encoding="utf-8").read()
rep={"__GRAIN__":"data:image/png;base64,"+b64("grain.png"),"__DOTS__":"data:image/png;base64,"+b64("dots.png")}
for k,f in {"DMSans":"DMSansopszwght","DMSansI":"DMSans-Italicopszwght","DMSD":"DMSerifDisplay-Regular","DMST":"DMSerifText-Regular","Inter":"Interopszwght","InterI":"Inter-Italicopszwght"}.items():
    rep[f"__F_{k}__"]="data:font/woff2;base64,"+b64(f"fonts/{f}.woff2")
for k,v in rep.items():s=s.replace(k,v)
import json
_m=json.load(open(os.path.join(A,"pdffonts","metrics.json")))
s=s.replace("__PDFFONTS__",json.dumps({k:{"b64":b64("pdffonts/"+k+".ttf"),"asc":v["asc"],"desc":v["desc"]} for k,v in _m.items()}))
s=s.replace("__JSPDFLIB__",open(os.path.join(A,"jspdf.umd.min.js"),encoding="utf-8").read().replace("</script","<\\/script"))
s=s.replace("__PPTXLIB__",open(os.path.join(A,"pptxgen.bundle.js"),encoding="utf-8").read().replace("</script","<\\/script"))
open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8").write(s);print("index.html rebuilt:",len(s)//1024,"KB")
