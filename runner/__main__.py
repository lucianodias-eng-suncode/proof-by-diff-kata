"""list | diagnose | verify | explain | report"""
import argparse
import html
import locale
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = {
    "en": {"broken": "broken code fails", "fixed": "fixed code passes", "ok": "PROVEN", "bad": "NOT PROVEN", "report": "Kata report", "written": "Written", "unknown": "Unknown kata"},
    "fr": {"broken": "le code défectueux échoue", "fixed": "le code corrigé réussit", "ok": "PROUVÉ", "bad": "NON PROUVÉ", "report": "Rapport des katas", "written": "Écrit", "unknown": "Kata inconnu"},
}


def language(explicit=None, env=None):
    env = os.environ if env is None else env
    value = explicit or env.get("LC_ALL") or env.get("LANG") or locale.getlocale()[0] or "en"
    return "fr" if value.lower().startswith("fr") else "en"


def katas():
    return sorted(p.name for p in (ROOT / "katas").iterdir() if (p / "WHY.md").is_file())


def run(name, target):
    env = dict(os.environ, KATA_TARGET=target, PYTHONDONTWRITEBYTECODE="1")
    proof = f"katas/{name}/proof"
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", proof, "-t", proof],
                            cwd=ROOT, env=dict(env, PYTHONPATH=str(ROOT)), capture_output=True, text=True, timeout=60)
    return result.returncode == 0, result.stderr


def verify(name):
    """A kata is proven only when the proof fails on broken/ and passes on fixed/."""
    why = (ROOT / "katas" / name / "WHY.md").read_text(encoding="utf-8")
    complete = all(h in why for h in ("## Symptom", "## Mechanism", "## Meta-lesson"))
    broken_fails = not run(name, "broken")[0]
    fixed_passes = run(name, "fixed")[0]
    return complete and broken_fails and fixed_passes, broken_fails, fixed_passes


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m runner", description="Proof-by-diff katas.")
    parser.add_argument("--lang", choices=["en", "fr"])
    parser.add_argument("command", choices=["list", "diagnose", "verify", "explain", "report"])
    parser.add_argument("kata", nargs="?")
    args = parser.parse_args(argv)
    t = TEXT[language(args.lang)]
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if args.kata and args.kata not in katas():
        print(f"{t['unknown']}: {args.kata!r}", file=sys.stderr)
        return 1
    names = [args.kata] if args.kata else katas()
    if args.command == "list":
        print("\n".join(names))
        return 0
    if args.command == "diagnose":
        for name in names:
            print(f"== {name}\n{run(name, 'broken')[1]}")
        return 0
    if args.command == "explain":
        for name in names:
            print((ROOT / "katas" / name / "WHY.md").read_text(encoding="utf-8"))
        return 0
    results = {name: verify(name) for name in names}
    for name, (ok, broken_fails, fixed_passes) in results.items():
        print(f"{t['ok' if ok else 'bad']:11} {name}  ({t['broken']}: {broken_fails}, {t['fixed']}: {fixed_passes})")
    if args.command == "report":
        rows = "".join(f"<tr><td>{html.escape(n)}</td><td>{t['ok' if r[0] else 'bad']}</td></tr>" for n, r in results.items())
        Path("report.html").write_text(
            '<!doctype html><meta charset="utf-8">'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'">'
            f"<title>{t['report']}</title><h1>{t['report']}</h1><table border=1>{rows}</table>", encoding="utf-8")
        print(f"{t['written']}: report.html")
    return 0 if all(r[0] for r in results.values()) else 2


if __name__ == "__main__":
    raise SystemExit(main())
