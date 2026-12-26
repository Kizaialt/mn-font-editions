"""Fetches the official files of spec.py into src/<id>/ one after the other (gh api, a pause after each)."""
import json, os, subprocess, sys, time, urllib.parse, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import SPEC
H = "D:/Claude/font-packs/sweep38/"
P = H + "commits.json"
com = json.load(open(P)) if os.path.exists(P) else {}
def path(fid, code, s):
    if s[:3] not in ("gh:", "gf:", "url"): return "D:/Claude/font-packs/" + s
    ext = os.path.splitext(s)[1].lower()
    return f"{H}src/{fid}/{code}/{os.path.basename(s.split(':')[-1])}" if s[:3] != "url" else f"{H}src/{fid}/{code}/{s.rsplit('/', 1)[1]}"
if __name__ == "__main__":
    for fid, d in SPEC.items():
        if len(sys.argv) > 1 and fid not in sys.argv[1:]: continue
        for code, s in d.items():
            p = path(fid, code, s)
            if os.path.exists(p) and os.path.getsize(p) > 5000: continue
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if s[:3] == "url":
                r = subprocess.run(["curl", "-sSfL", "-o", p, s[4:]], capture_output=True)
            else:
                repo, f = ("google/fonts", s[3:]) if s[:3] == "gf:" else s[3:].split(":", 1)
                if repo not in com:
                    q = subprocess.run(["gh", "api", f"repos/{repo}/commits?per_page=1", "--jq", ".[0].sha"], capture_output=True, text=True)
                    com[repo] = q.stdout.strip(); json.dump(com, open(P, "w"), indent=0)
                with open(p, "wb") as fh:
                    r = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw", f"repos/{repo}/contents/{urllib.parse.quote(f)}?ref={com[repo]}"], stdout=fh, stderr=subprocess.PIPE)
            ok = r.returncode == 0 and open(p, "rb").read(4) in (b"\0\1\0\0", b"OTTO", b"true")
            if not ok:
                print("FAIL", fid, code, s, (r.stderr or b"")[:120], flush=True)
                if os.path.exists(p): os.remove(p)
            time.sleep(0.8)
        print(fid, len(d), flush=True)
