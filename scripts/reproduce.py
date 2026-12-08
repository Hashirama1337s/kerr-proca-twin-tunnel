"""reproduce.py -- re-score every sealed test of this release from the shipped data, in a fresh work folder, and compare.

Run from the repository root:  python scripts/reproduce.py [--work DIR]      (default DIR = ./work; must be new or empty)
Needs Python 3.11 and mpmath. A few minutes on one core.

Steps (each output is compared with the shipped file by canonical content, tools/canon.py):
  0. tools/check_pins.py: pins, path-patch table, manifest.
  1. WORK = data/ + scripts/tl*/ copied into one folder with the lab layout; in the copied scorers the placeholder
     <LAB> is replaced by WORK (the scorers name their project root; see PATCHES.md). A LOG.md with the shipped ledger
     lines is written to WORK because the TL2 scorer requires its seal line.
  2. TL2  scripts/tl2/verdict_tl2.py           -> data/tl2/verdict.json      (Borel location, exponent, constant)
     (data/tl2/coeffs/ser_a090_d1o5_K40.json, TL2's optional third point, was written after TL2 was scored and is
     shipped for TL5's calibration; it is hidden during the TL2 re-score so TL2 sees the files it saw when scored)
  3. TL3  scripts/tl3/verdict_tl3.py           -> data/tl3/verdict.json      (two-exponential width)
  4. TL3B scripts/tl3b/compare_tl3b.py         -> data/tl3b/verdict_tl3b.json (blind replica agreement)
  5. TL4a scripts/tl4/verdict_tl4a.py          -> data/tl4/verdict_tl4a.json (physical rate)
     TL5  scripts/tl5/verdict_tl5.py           -> data/tl5/verdict.json      (Borel jump vs width, coth ratio)
  6. scripts/headline.py                       -> data/headline.json         (every printed number)
  7. figures/make_figures.py                   -> figures/*.svg              (byte compare)
Disclosed difference from the sealed runs: the seal-provenance checks inside the scorers (the lane-log seal line plus
the lab pin files, which name lab instruments not shipped here) are switched off for TL3, TL4a and TL5 (their own flags or
a one-line override) and the TL2 pin check is overridden; pins are checked instead by step 0 against tools/pins.json.
Last line: ALL CHECKS PASS, or the list of failures (exit 1).
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import canon  # noqa: E402

PY = [sys.executable]

TL2 = ("import sys, json; sys.path.insert(0, 'tl2'); import verdict_tl2 as V; V.check_pins = lambda: []; "
       "sys.argv = ['verdict_tl2.py', '_out/tl2_verdict.json', '781866276d']; V.main()")
TL3 = ("import sys, json; sys.path.insert(0, 'tl3'); import verdict_tl3 as V; "
       "r = V.main('0461469ddc', '_out/tl3_verdict.json', check_seal=False); "
       "json.dump(r, open('_out/tl3_verdict.json', 'w'), indent=1, default=lambda o: bool(o) if type(o).__name__ "
       "in ('bool', 'bool_') else str(o)); print('OVERALL', r['overall'])")
TL4A = ("import sys; sys.path.insert(0, 'tl4'); import verdict_tl4 as V; V.provenance = lambda s: (True, ''); "
        "import verdict_tl4a as A; r = A.main('_out/tl4a_verdict.json', '407ce7554d'); print('VERDICT', r['verdict'])")
TL5 = ("import sys; sys.path.insert(0, 'tl5'); import verdict_tl5 as V; V.order_ok = lambda s, c: (True, None); "
       "r = V.main('41f1f14cf1', out='_out/tl5_verdict.json'); print(r['outcome'], '-', r['branch'])")


def run(cmd, cwd, log):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    with open(log, 'w', encoding='utf-8') as f:
        f.write(p.stdout + p.stderr)
    return p.returncode


def same_json(a, b):
    ra, rb = open(a, 'rb').read(), open(b, 'rb').read()
    return canon.canon_json(ra) == canon.canon_json(rb)


def main(argv):
    work = os.path.join(ROOT, 'work')
    if argv[:1] == ['--work']:
        work = os.path.abspath(argv[1])
    if os.path.exists(work) and os.listdir(work):
        sys.exit('reproduce: work folder %s exists and is not empty' % work)
    fails = []
    rc = run(PY + [os.path.join(ROOT, 'tools', 'check_pins.py')], ROOT, os.path.join(ROOT, '_pins.log'))
    print('[0] check_pins', 'PASS' if rc == 0 else 'FAIL')
    if rc:
        fails.append('check_pins')
    os.makedirs(work, exist_ok=True)
    shutil.move(os.path.join(ROOT, '_pins.log'), os.path.join(work, 'check_pins.log'))
    shutil.copytree(os.path.join(ROOT, 'data'), work, dirs_exist_ok=True)
    for d in ('tl2', 'tl3', 'tl3b', 'tl4', 'tl5'):
        shutil.copytree(os.path.join(ROOT, 'scripts', d), os.path.join(work, d), dirs_exist_ok=True)
        for f in os.listdir(os.path.join(work, d)):
            if f.endswith('.py'):
                p = os.path.join(work, d, f)
                b = open(p, 'rb').read().replace(b'<LAB>', work.replace('\\', '/').encode())
                open(p, 'wb').write(b)
    led = open(os.path.join(ROOT, 'data', 'LEDGER-EXCERPT.md'), encoding='utf-8').read()
    lines = [l for l in led.splitlines() if re.match(r'^(SEAL|SETTLE|CORRECT) ', l)]
    open(os.path.join(work, 'LOG.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    os.makedirs(os.path.join(work, '_out'), exist_ok=True)
    steps = [
        ('[2] TL2 ', PY + ['-c', TL2], '_out/tl2_verdict.json', 'data/tl2/verdict.json'),
        ('[3] TL3 ', PY + ['-c', TL3], '_out/tl3_verdict.json', 'data/tl3/verdict.json'),
        ('[4] TL3B', PY + ['tl3b/compare_tl3b.py', 'tl3b/blind_tl3b.json', '_out/tl3b_verdict.json'],
         '_out/tl3b_verdict.json', 'data/tl3b/verdict_tl3b.json'),
        ('[5] TL4a', PY + ['-c', TL4A], '_out/tl4a_verdict.json', 'data/tl4/verdict_tl4a.json'),
        ('[5b] TL5', PY + ['-c', TL5], '_out/tl5_verdict.json', 'data/tl5/verdict.json'),
    ]
    third = os.path.join(work, 'tl2', 'coeffs', 'ser_a090_d1o5_K40.json')
    held = os.path.join(work, '_out', 'held_ser_a090_d1o5_K40.json')
    for name, cmd, prod, ref in steps:
        if 'TL2' in name:  # TL2 was scored before this file existed (it is TL5's calibration series): hide it for TL2
            shutil.move(third, held)
        rc = run(cmd, work, os.path.join(work, '_out', name.strip('[] 0123456789ab') + '.log'))
        if 'TL2' in name:
            shutil.move(held, third)
        ok = rc == 0 and os.path.exists(os.path.join(work, prod)) and same_json(os.path.join(work, prod), os.path.join(ROOT, ref))
        print(name, 'MATCH' if ok else 'DIFFER (rc=%d)' % rc, '->', ref)
        if not ok:
            fails.append(name.strip())
    # headline and figures: run on a copy of the repository files inside WORK
    rep = os.path.join(work, '_repo')
    for d in ('data', 'scripts', 'figures'):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(rep, d), ignore=shutil.ignore_patterns('*.svg', 'headline.json'))
    rc = run(PY + [os.path.join(rep, 'scripts', 'headline.py')], rep, os.path.join(work, '_out', 'headline.log'))
    ok = rc == 0 and same_json(os.path.join(rep, 'data', 'headline.json'), os.path.join(ROOT, 'data', 'headline.json'))
    print('[6] headline', 'MATCH' if ok else 'DIFFER (rc=%d)' % rc)
    if not ok:
        fails.append('headline')
    rc = run(PY + [os.path.join(rep, 'figures', 'make_figures.py')], rep, os.path.join(work, '_out', 'figures.log'))
    for f in sorted(os.listdir(os.path.join(ROOT, 'figures'))):
        if f.endswith('.svg'):
            p = os.path.join(rep, 'figures', f)
            ok = rc == 0 and os.path.exists(p) and open(p, 'rb').read() == open(os.path.join(ROOT, 'figures', f), 'rb').read()
            print('[7] figure', f, 'MATCH' if ok else 'DIFFER (rc=%d)' % rc)
            if not ok:
                fails.append('figure ' + f)
    print('ALL CHECKS PASS' if not fails else 'FAILURES: ' + ', '.join(fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
