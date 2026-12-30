"""Sondas sucesoras FO v2; no parte de la regresión; ejecutar desde raíz. Original intacto."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json
from zks_profiles import ProfileManager
from zks_geometry import import_svg, Offsets
from shapely.geometry import box
P=ProfileManager(json.loads(Path("config-inicial.json").read_text(encoding="utf-8"))["profiles"])
svg=Path("calibracion/CAL-01.svg").read_text(encoding="utf-8")
drawing=import_svg(svg)
cases=[]
def check(group,name,expected,actual):
    cases.append((group,name,expected,actual,expected==actual))
def fixture(pid="LP-02",family="MBK",process="shine-through",method="laser"):
    opt=dict(sourceSvg=svg,intent="monochrome",led="north",polarity="positive",confirmMask=process!="dye-sub")
    ctx=dict(provider="synthetic-A",channel="custom",material="ABS",mold="m1",revision="r1",editor="synthetic-editor",editorVersion="v1",editorConfiguration="cfg1",markingMethod=method)
    ident=dict(ctx,profileId=pid,profile=family,process=process,variant="1u-standard",surface="top",orientation="normal",layoutPitchMm=None,sourceSha256=sha256(svg.encode()).hexdigest(),led="north",polarity="positive",intent="monochrome",confirmMask=opt["confirmMask"])
    rec=dict(context=ident,status="accepted",method="editor",observation="synthetic observation",source="synthetic fixture",date="2026-12-30")
    return opt,ctx,rec
def run(pid,opt,ctx,recs,**kwargs):
    return P.resolve_selection(pid,physical_orientation="normal",optical=opt,evidence_context=ctx,evidence_history=recs,**kwargs)
for pid,family,proc,method in [("LP-01","MBK","dye-sub","dye-sub"),("LP-02","MBK","shine-through","laser"),("LP-03","LPF","dye-sub","dye-sub"),("LP-04","LPF","laser-opaque","laser"),("LP-05","LPF","shine-through","laser")]:
    opt,ctx,rec=fixture(pid,family,proc,method)
    s=run(pid,opt,ctx,[rec])
    check("F01",pid+" exact digital without physical escalation",("accepted",method,"unverified",False), (s["digitalEvidence"]["status"],s["markingMethod"]["value"],s["calibrationStatus"],s["productionAllowed"]))
    altered=run(pid,opt,dict(ctx,markingMethod=None),[rec])
    check("F01",pid+" missing method",("unverified",None,[rec]),(altered["digitalEvidence"]["status"],altered["markingMethod"]["value"],altered["digitalEvidence"]["history"]))
    if proc!="shine-through":
        wrong="laser" if method=="dye-sub" else "dye-sub"
        bad=deepcopy(rec);bad["context"]["markingMethod"]=wrong
        s=run(pid,opt,dict(ctx,markingMethod=wrong),[bad])
        check("F01",pid+" contradictory fixed technique","unverified",s["digitalEvidence"]["status"])
opt,ctx,rec=fixture()
for key in ctx:
    altered=dict(ctx,**{key:("stock" if key=="channel" else "dye-sub" if key=="markingMethod" else "synthetic-B")})
    s=run("LP-02",opt,altered,[rec])
    check("F02","exact identity changed "+key,("unverified",[rec]),(s["digitalEvidence"]["status"],s["digitalEvidence"]["history"]))
for key,val in [("provider","NO_CONFIRMADO"),("editorVersion","?"),("material","N/D"),("revision","not applicable"),("channel","unknown"),("markingMethod","shine-through")]:
    bad=deepcopy(rec);bad["context"][key]=val
    s=run("LP-02",opt,dict(ctx,**{key:val}),[bad])
    check("F02","matching unknown "+key,"unverified",s["digitalEvidence"]["status"])
for variant in ("thumb-unspecified","invented"):
    bad=deepcopy(rec);bad["context"]["variant"]=variant
    s=run("LP-02",opt,ctx,[bad],variant=variant)
    check("F02","matching variant "+variant,"unverified",s["digitalEvidence"]["status"])
bad=deepcopy(rec);bad["context"]["surface"]="invented"
s=run("LP-02",opt,ctx,[bad],surface="invented")
check("F02","matching foreign surface","unverified",s["digitalEvidence"]["status"])
for kind,ref,length,expect in [
    ("metric_artifact","CAL-01 declared ruler",6,("accepted",4)),
    ("editor_dimension","synthetic editor mm readout",6,("accepted",4)),
    (None,"synthetic ruler",6,("relative",None)),
    ("metric_artifact","zoom 200%",6,("relative",None)),
    ("editor_dimension","SVG nominal 4 mm",6,("relative",None)),
    ("editor_dimension","400px",6,("relative",None)),
    ("metric_artifact","synthetic ruler",0,("relative",None)),
    ("metric_artifact","synthetic ruler",float("inf"),("relative",None)),
    ("metric_artifact","synthetic ruler",True,("relative",None)),
    ("editor_dimension","screen",4,("relative",None)),
    ("editor_dimension","pantalla",4,("relative",None)),
    ("editor_dimension","screen width",4,("relative",None)),
    ("editor_dimension","2x",4,("relative",None)),
    ("metric_artifact","DPI 96",4,("relative",None)),
]:
    r=dict(rec,method="screenshot",measurementMm=4,scaleReference=dict(kind=kind,reference=ref,length=length,unit="mm"))
    if ref == "CAL-01 declared ruler":
        r["scaleReference"] = dict(schemaVersion=2, kind=kind, unit="mm",
                                   observationSource=r["source"], targetId="art-width",
                                   artifactId="ruler-01", featureId="span-6mm",
                                   referenceLengthMm=6, referenceSpanPx=180, targetSpanPx=120)
    elif ref == "synthetic editor mm readout":
        r["scaleReference"] = dict(schemaVersion=2, kind=kind, unit="mm",
                                   observationSource=r["source"], targetId="art-width",
                                   editorFieldId="reported-width-mm", reportedValueMm=4)
    original=deepcopy(r)
    s=run("LP-02",opt,ctx,[r])["digitalEvidence"]
    check("F03",f"{kind}/{ref}/{length}",expect,(s["status"],s["applicable"][0]["measurementMm"]))
    check("history",f"{kind}/{ref}/{length}",[original],s["history"])
for rs in ([rec,dict(rec,status="rejected")],[dict(rec,status="rejected"),rec]):
    s=run("LP-02",opt,ctx,rs)["digitalEvidence"]
    check("F02","contradictory statuses",("inconclusive",rs),(s["status"],s["history"]))
s=run("LP-02",opt,ctx,[rec])
a=P.evaluate_drawing(s,drawing,safe_region=box(2,1,6,5),offsets=Offsets(),allow_reposition=True)
check("integration","original and candidate separated",("outside",(1,0),"accepted",False,svg),(a["containment"],a["placement"]["additionalOffsetMm"],a["digitalEvidence"]["status"],a["productionAllowed"],drawing.original_svg))
o01 = []
for field,value in [("variant",None),("variant",2),("variant",[]),("surface",None),("surface",2)]:
    if value is None:
        s = P.resolve_selection("LP-02", **{field:value})
        a = P.evaluate_drawing(s, drawing, safe_region=box(0,0,6,6), allow_reposition=True)
        expected = "not_in_catalogue" if field == "variant" else "informational"
        ok = (s[field] is None and s["variantStatus"] == expected and
              not s["draftEligible"] and a["containment"] is None and
              a["placement"]["candidateGeometry"] is None and not a["productionAllowed"])
    else:
        s = P.resolve_selection("LP-02")
        s[field] = value
        results = []
        for operation in (lambda: P.resolve_selection("LP-02", **{field:value}),
                          lambda: P.evaluate_drawing(s, drawing, safe_region=box(0,0,6,6))):
            try:
                operation()
            except ValueError as e:
                results.append(field in str(e))
            else:
                results.append(False)
        ok = all(results)
    o01.append(ok)
    print("O01", field, repr(value), "PASS" if ok else "FAIL", sep=" | ")
print("O01 TOTAL", len(o01), "PASS", sum(o01))
from collections import Counter
print("PROBE COUNTS",dict(Counter((g,ok) for g,_,_,_,ok in cases)))
for g,n,e,a,ok in cases:
    if not ok: print("FAIL",g,n,repr(e),repr(a),sep=" | ")
print("TOTAL",len(cases),"PASS",sum(r[-1] for r in cases),"FAIL",sum(not r[-1] for r in cases))

if not all(r[-1] for r in cases) or not all(o01):
    raise SystemExit(1)
