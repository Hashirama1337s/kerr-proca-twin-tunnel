"""verdict_tl4a.py - BAR-TL4a amendment scorer. Re-runs the sealed tl4/verdict_tl4.py main() UNCHANGED, except that the
working precision is set to 60 digits BEFORE main() runs, so the c_0-vs-PREDICTION2-g0 provenance guard
(verdict_tl4.py:229-231) parses g0 at 60 digits as the sealed code intended (it set dps = 60 one line too late, after
building g0; the first arm, Xm, was compared at the default 15 digits and read VOID).
usage: verdict_tl4a.py <out json> 407ce7554d
"""
import sys, json, os
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdict_tl4 as V


def main(outp, seal):
    mp.mp.dps = 60  # the only change: precision before the guard, not after
    r = V.main(seal, outp)
    r['amendment'] = 'BAR-TL4a: dps 60 set before verdict_tl4.main (guard precision-order fix); nothing else changed'
    json.dump(r, open(outp, 'w'), indent=1)
    return r


if __name__ == '__main__':
    r = main(sys.argv[1], sys.argv[2])
    for k, a in r.get('arms', {}).items() if isinstance(r.get('arms'), dict) else []:
        print(k, a.get('status'), '-', a.get('reading'))
    print('VERDICT', r.get('verdict'))
