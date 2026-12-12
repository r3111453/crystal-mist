"""Release gate. Usage: python package_check.py --root GAME_ROOT --zip FULL.zip --zip UPDATE.zip --zip PUBLIC.zip"""
import argparse, hashlib, zipfile
from pathlib import Path, PurePosixPath
LIMIT=100
PRIVATE="不需上傳_開發文件與工具/"
def check_count(names,label):
    if len(names)>LIMIT: raise SystemExit(f"{label}: {len(names)} files exceeds {LIMIT}")
    if len(names)!=len(set(names)): raise SystemExit(f"{label}: duplicate paths")
    for n in names:
        q=PurePosixPath(n)
        if q.is_absolute() or ".." in q.parts or "\\" in n: raise SystemExit(f"{label}: unsafe path {n}")
        if q.suffix.lower() in (".zip",".7z",".rar",".tar",".gz",".bz2",".xz"): raise SystemExit(f"{label}: nested archive {n}")
    print(f"{label}: {len(names)}/{LIMIT} files" + (" (warning: >=80)" if len(names)>=80 else ""))
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--root",required=True,type=Path);ap.add_argument("--zip",action="append",type=Path,default=[]);a=ap.parse_args()
    root=a.root.resolve(); fs=[f for f in root.rglob("*") if f.is_file()];
    if any(f.is_symlink() for f in fs): raise SystemExit("symlink rejected")
    names=[f.relative_to(root).as_posix() for f in fs]; check_count(names,"root"); allnames=set(names); public={n for n in names if not n.startswith(PRIVATE)}
    for path in a.zip:
        with zipfile.ZipFile(path) as z:
            ns=[i.filename for i in z.infolist() if not i.is_dir()];check_count(ns,path.name)
            if z.testzip() is not None: raise SystemExit("ZIP CRC failure")
            kind="update" if path.stem.endswith("-update") else "public" if path.stem.endswith("-public") else "full"
            if kind=="full" and set(ns)!=allnames: raise SystemExit("full ZIP contents mismatch")
            if kind=="public" and set(ns)!=public: raise SystemExit("public ZIP contents mismatch")
            if kind=="update" and (not ns or not set(ns)<=public or not {"index.html","version.json"}<=set(ns)): raise SystemExit("update ZIP contains invalid files")
            for n in ns:
                if z.read(n)!=(root/n).read_bytes(): raise SystemExit(f"content mismatch: {n}")
        print("  SHA256",hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=="__main__":main()
