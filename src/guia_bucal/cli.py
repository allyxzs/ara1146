import json, sys
from .core import guide, demo, grafico, TOPICS
from .server import serve
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in argv:
        i=argv.index("--lang"); lang=argv[i+1]; del argv[i:i+2]
    cmd=argv[0] if argv else "help"
    if cmd in ("--version","version"): print("ara1146 1.0.0"); return 0
    if cmd=="demo":
        d=demo(); print("ARA 1146 Oral Health Guide — demo (2026-12-17)")
        print(f"Topic: {d['title']} · Urgency: {d['urgency']}/3 · Steps: {len(d['steps'])}")
        print(d["plain"][:90]+"..."); print(f"Questions to ask your dentist: {len(d['questions'])}")
        print(d["disclaimer"]); return 0
    if cmd=="guide":
        d=json.load(open(argv[1],encoding="utf-8")) if len(argv)>1 else {}
        print(json.dumps(guide(d.get("topic","bleeding_gums"),d.get("lang",lang),d.get("audience","adult"),d.get("concerns")),ensure_ascii=False,indent=2)); return 0
    if cmd=="topics": print("\n".join(sorted(TOPICS))); return 0
    if cmd=="grafico":
        svg=grafico()
        if len(argv)>1: open(argv[1],"w",encoding="utf-8").write(svg)
        else: sys.stdout.write(svg)
        return 0
    if cmd=="serve": serve(); return 0
    print("Usage: ara1146 demo|guide <file.json>|topics|grafico [out.svg]|serve|--version [--lang en|pt|es]")
    return 0 if cmd=="help" else 2
