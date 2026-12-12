"""Check every Slovak queue item with the language gate (build.sk_gate). Runs on GitHub on every push to daily/queue.
Prints one line per item; writes sk_check_report.txt with the problems (for Telegram). Exit 1 if any item fails."""
import os, sys, json, glob, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import sk_gate
files = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'queue', '*pribehobox*.json')))
rep = []; bad = 0
for f in files:
    d = tempfile.mkdtemp(); ok = sk_gate(json.load(open(f, encoding='utf8')), d)
    print(('OK   ' if ok else 'FAIL ') + os.path.basename(f), flush=True)
    if not ok:
        bad += 1; rep.append('🛑 ' + os.path.basename(f) + '\n' + open(os.path.join(d, 'sk_kontrola.txt'), encoding='utf8').read())
open('sk_check_report.txt', 'w', encoding='utf8').write('\n\n'.join(rep))
sys.exit(1 if bad else 0)
