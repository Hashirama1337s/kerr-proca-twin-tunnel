"""headline.py -- collect every number printed in README.md and paper.md from the shipped result files.

Run from anywhere:  python scripts/headline.py        (needs mpmath; under a second)
Writes data/headline.json and prints it. Every value is read from a shipped file or computed here from one; the
asserts check that the printed rounding of each headline is consistent with the stored value.
"""
import json
import os

import mpmath as mp

mp.mp.dps = 40
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')


def load(rel):
    with open(os.path.join(D, rel), encoding='utf-8') as f:
        return json.load(f)


def main():
    P2 = load('theory2/PREDICTION2.json')['spins']['9/10']
    tl2 = load('tl2/verdict.json')
    tl3 = {a['arm']: a for a in load('tl3/verdict.json')['arms']}
    tl3b = load('tl3b/verdict_tl3b.json')
    tl4 = load('tl4/verdict_tl4a.json')
    P4 = load('tl4/PREDICTION_TL4.json')
    OH, kH = mp.mpf(P2['Omega_H']), mp.mpf(P2['kappa_H'])
    TH = kH / (2 * mp.pi)
    out = {'kerr_a': '9/10', 'r_plus': P2['r_plus'], 'Omega_H': mp.nstr(OH, 12), 'kappa_H': mp.nstr(kH, 12),
           'T_H': mp.nstr(TH, 12), 'arms': {}}
    for arm in ('Xp', 'Xm', 'Y', 'W5', 'W4'):
        a = tl3[arm]
        d = P2['deltas'][a['delta']]
        dA = mp.mpf(d['A_plus_30']) - mp.mpf(d['A_minus_30'])
        dA_horizon = 2 * mp.pi * OH * abs(mp.mpf(mp.fraction(*map(int, a['delta'].split('/'))))) / kH
        assert abs(dA - dA_horizon) < mp.mpf('1e-25'), (arm, dA, dA_horizon)
        ms = sorted(int(k) for k in a['Q'])
        row = {'delta': a['delta'], 'status': a['status'], 'm_min': ms[0], 'm_max': ms[-1], 'n_m': len(ms),
               'A_minus': mp.nstr(mp.mpf(d['A_minus_30']), 12), 'A_plus': mp.nstr(mp.mpf(d['A_plus_30']), 12),
               'dA_pred': mp.nstr(dA, 12), 'C_prime': d['C_prime'], 'a0': a['a0'], 'a0_spread': a['a0_spread'],
               'sqrt_Aplus_over_Aminus': mp.nstr(mp.sqrt(mp.mpf(d['A_plus_30']) / mp.mpf(d['A_minus_30'])), 5),
               'twin_over_first_at_m_min': mp.nstr(mp.e ** (-ms[0] * dA), 4),
               'twin_over_first_at_m_max': mp.nstr(mp.e ** (-ms[-1] * dA), 4)}
        for k in ('s', 's_spread', 'dA_fit', 'dA_rel'):
            if k in a:
                row[k] = a[k]
        out['arms'][arm] = row
    for arm in ('Xp', 'Xm'):
        assert float(tl3[arm]['s_spread']) < 8.3e-4 and float(tl3[arm]['a0_spread']) < 2.1e-5
        assert abs(float(tl3[arm]['dA_rel'])) < 1.7e-4
    out['tl3_overall'] = load('tl3/verdict.json')['overall']
    out['blind'] = {'overall': tl3b['overall'], 'points': len(tl3b['points']),
                    'max_rel_im': max((p['rel_im'] for p in tl3b['points']), key=float),
                    'min_rel_im': min((p['rel_im'] for p in tl3b['points']), key=float)}
    assert max(float(p['rel_im']) for p in tl3b['points']) < 3e-43
    phys = {}
    for arm, a in tl4['arms'].items():
        devs = {m: v['dev_P2'] for m, v in a['points'].items()}
        phys[arm] = {'status': a['status'], 'local_slope_c0p': P4['arms'][arm]['dg0_dw'][:12], 'd1_pred': P4['arms'][arm]['d1'][:8],
                     'r0_median': a['P1']['r0_median'], 'c1_median': a['P1']['c1_median'],
                     'dev_P2_max': max(devs.values(), key=float), 'dev_P2_min': min(devs.values(), key=float),
                     'm_grid': sorted(int(m) for m in a['points']),
                     'secant_vs_local_slope_rel': mp.nstr(abs(mp.mpf(P4['RESULT2_dg0_dw_at_threshold'])
                                                              - mp.mpf(P4['arms'][arm]['dg0_dw'])) / mp.mpf(P4['arms'][arm]['dg0_dw']), 3)}
    out['physical_rate'] = {'verdict': tl4['verdict'], 'arms': phys, 'printed_threshold_secant': P4['RESULT2_dg0_dw_at_threshold']}
    t2 = {}
    for r in ('prim1', 'prim2'):
        v = tl2['runs'][r]
        t2[r] = {'a': v['a'], 'delta': v['delta'], 'A_pred': v['A_pred'][:14], 'A_meas': v['A_meas'][:14],
                 'A_rel_dist': v['A_rel_dist'], 'beta_borel': v['beta_borel'], 'beta_ratio': v['ratio_beta'],
                 'M_R2': v['P3_M_R2'], 'M_R3': v['P3_M_R3']}
    t5 = load('tl5/verdict.json')
    out['borel_jump'] = {'outcome': t5['outcome'], 'pooled_s_B_median': t5['s_B_pooled_median'],
                         'per_m': {m: {k: v[k] for k in ('gating', 'supported', 's_median', 's_IQR', 'tanh_pred', 'R_median', 'n_ok')}
                                   for m, v in t5['per_m'].items()}}
    pair = {}
    for key in ('1/4', '1/50'):
        d = P2['deltas'][key]
        pair[key] = {'complex_pair_abs_location': mp.nstr(mp.mpf(d['At_abs']), 4), 'A_plus': mp.nstr(mp.mpf(d['A_plus_30']), 4),
                     'complex_pair_abs_constant': d['St_abs'], 'S_minus': d['S_minus']}
        assert mp.mpf(d['At_abs']) > mp.mpf(d['A_plus_30'])  # the pair is farther than A_+, dominant only by its constant
    dAx = mp.mpf(P2['deltas']['1/50']['A_plus_30']) - mp.mpf(P2['deltas']['1/50']['A_minus_30'])
    out['tested_m_dA_min'] = mp.nstr(8 * dAx, 6)
    out['borel'] = {'overall': tl2['overall'], 'runs': t2, 'complex_pair_vs_A_plus': pair,
                    'S_minus_a090_d1o4': P2['deltas']['1/4']['S_minus']}
    with open(os.path.join(D, 'headline.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write('\n')
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
