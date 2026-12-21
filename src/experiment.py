"""3-seed Monte Carlo demo with independent evaluation, ablation and sensitivity."""
import json
import pathlib
import platform
import sys
import time
from dataclasses import asdict, replace

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from model import (choose_model, exact_expected_components,
                   exact_expected_total, scenarios, simulate_actors)

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)
SEEDS = (11, 22, 33)
N_TRAIN = 3000
N_EVAL = 5000


def main():
    start = time.perf_counter()
    cfg = {
        'kind': 'illustrative extension inspired by tyaf003; NOT paper replication',
        'seeds': SEEDS, 'n_train': N_TRAIN, 'n_eval': N_EVAL,
        'comparison': 'baseline DELAY vs MC exponential vs MC hyperbolic with subjective impatience',
        'subjective_annual_discount_hyperbolic': 0.60,
        'evaluation': 'analytical expected total cost with exponential discount and independent MC testing',
        'assumptions': 'independent monthly Bernoulli attack; iid lognormal severity; constant protection effectiveness',
        'scenarios': [asdict(s) for s in scenarios()],
        'python': sys.version.split()[0],
        'numpy': np.__version__, 'pandas': pd.__version__, 'matplotlib': matplotlib.__version__,
        'hardware': {'system': platform.platform(), 'processor': platform.processor()},
    }
    (OUT / 'config.json').write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding='utf-8')
    rows = []
    raw = []
    for s in scenarios():
        true_cost = {a: exact_expected_total(s, a) for a in ('NOW', 'DELAY')}
        oracle = min(true_cost, key=true_cost.get)
        for seed in SEEDS:
            decisions = {'baseline': 'DELAY'}
            estimates = {}
            for method, label in [('exponential', 'MC_exponential'),
                                  ('hyperbolic', 'MC_hyperbolic')]:
                subjective_s = replace(s, annual_discount=0.60) if method == 'hyperbolic' else s
                action, mean_costs, gap, se = choose_model(subjective_s, N_TRAIN, seed, method)
                decisions[label] = action
                estimates[label] = {'gap': gap, 'se': se}
            # Separate independent RNG stream from selection draws.
            sim = simulate_actors(s, N_EVAL, seed + 100_000)
            for policy, action in decisions.items():
                invest, loss = exact_expected_components(s, action)
                true_total = true_cost[action]
                eval_totals = sim[action]['total']
                rows.append({
                    'scenario': s.name, 'seed': seed, 'policy': policy,
                    'decision': action, 'oracle': oracle,
                    'decision_quality': int(action == oracle),
                    'expected_breach_loss': loss,
                    'discounted_investment': invest,
                    'expected_total_cost': true_total,
                    'regret': true_total - true_cost[oracle],
                    'heldout_mc_mean': float(eval_totals.mean()),
                    'heldout_mc_ci95_halfwidth': float(1.96 * eval_totals.std(ddof=1)/np.sqrt(N_EVAL)),
                    'estimate_gap_delay_minus_now': estimates.get(policy, {}).get('gap', float('nan')),
                    'estimate_gap_se': estimates.get(policy, {}).get('se', float('nan')),
                })
            # Save raw independent MC totals for auditing; no private records.
            for action in ('NOW', 'DELAY'):
                raw.extend({'scenario':s.name, 'seed':seed, 'sample':i,
                            'decision':action, 'total_cost':float(v)}
                           for i,v in enumerate(sim[action]['total']))
    frame = pd.DataFrame(rows)
    frame.to_csv(OUT / 'results.csv', index=False)
    pd.DataFrame(raw).to_csv(OUT / 'heldout_raw.csv', index=False)
    summary = frame.groupby(['scenario','policy'], sort=False).agg(
        decision_quality=('decision_quality','mean'),
        expected_total_cost=('expected_total_cost','mean'),
        expected_breach_loss=('expected_breach_loss','mean'),
        expected_regret=('regret','mean'),
        stability_now_fraction=('decision', lambda x: float((x=='NOW').mean())),
    ).reset_index()
    summary.to_csv(OUT / 'summary.csv', index=False)

    # Sensitivity analysis (true expected total over annual attack probabilities).
    sensitivity = []
    for p in np.linspace(0.001, .30, 60):
        s = replace(scenarios()[1], annual_probability=float(p))
        sensitivity.append({'annual_probability':p,
                            'NOW':exact_expected_total(s,'NOW'),
                            'DELAY':exact_expected_total(s,'DELAY')})
    ss = pd.DataFrame(sensitivity)
    ss.to_csv(OUT / 'sensitivity.csv', index=False)
    plt.figure(figsize=(8, 5))
    plt.plot(ss['annual_probability'],ss['NOW'],label='Deploy NOW')
    plt.plot(ss['annual_probability'],ss['DELAY'],label='DELAY 12 months')
    plt.xlabel('Annual probability of an attack')
    plt.ylabel('Expected total discounted cost (USD, synthetic)')
    plt.title('Parameter sensitivity: risk vs total expected cost')
    plt.legend()
    plt.grid(alpha=.25)
    plt.tight_layout()
    plt.savefig(OUT / 'sensitivity.png', dpi=170)
    plt.close()

    plot = summary.pivot(index='scenario', columns='policy', values='expected_total_cost')
    plot = plot.reindex(['Low risk','Medium risk','High risk'])
    plot[['baseline','MC_exponential','MC_hyperbolic']].plot(kind='bar',figsize=(9,5))
    plt.title('Policy comparison (mean across three seeds)')
    plt.ylabel('Expected total discounted cost (USD, synthetic)')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(OUT / 'policy_comparison.png', dpi=170)
    plt.close()
    elapsed = time.perf_counter()-start
    (OUT / 'runtime.json').write_text(json.dumps({'elapsed_seconds':elapsed},indent=2))
    print('\nRESULTS (mean over 3 seeds):')
    print(summary.to_string(index=False, float_format=lambda x:f'{x:,.2f}'))
    print('\nDecision errors vs analytical oracle:')
    errors=frame.loc[(frame['policy']!='baseline') & (frame['decision_quality']==0),
                     ['scenario','seed','policy','decision','oracle','regret']]
    print(errors.to_string(index=False) if len(errors) else 'None')
    print(f'\nRun took {elapsed:.2f} seconds. Outputs saved to {OUT}')

if __name__ == '__main__':
    main()
