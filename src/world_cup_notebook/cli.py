"""CLI: demo | notebook <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"""
import json, sys
from .core import compute, demo_input, grafico_svg
from .server import serve
VERSION="1.0.0"
def _report(data):
    print("ARA 1786 World Cup Notebook")
    for k,v in compute(data).items(): print(f"  {k}: {v}")
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if "--lang" in args:
        i=args.index("--lang"); lang=args[i+1] if i+1<len(args) else "en"
        if lang not in ("en","pt","es"): print("error: --lang must be en|pt|es",file=sys.stderr); return 2
        del args[i:i+2]
    cmd=args[0] if args else "help"
    try:
        if cmd in ("--version","version"): print("ara1786 "+VERSION)
        elif cmd=="demo": _report(demo_input())
        elif cmd=="notebook":
            if len(args)<2: print("usage: ara1786 notebook <file.json>",file=sys.stderr); return 2
            with open(args[1],encoding="utf-8") as f: _report(json.load(f))
        elif cmd=="grafico":
            svg=grafico_svg()
            if len(args)>1:
                with open(args[1],"w",encoding="utf-8") as f: f.write(svg)
                print("wrote "+args[1])
            else: sys.stdout.write(svg)
        elif cmd=="serve": serve()
        elif cmd in ("help","--help","-h"): print(__doc__)
        else: print("unknown command: "+cmd,file=sys.stderr); return 2
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
