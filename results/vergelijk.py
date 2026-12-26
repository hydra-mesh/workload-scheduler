"""Herbereken de resultaten van de twee liveproeven met Python 3."""
from pathlib import Path
import json
from statistics import median
from random import Random

root = Path(__file__).parent
trials = []
for name in ['eerste','tweede']:
    report = json.loads((root/name/'scheduler-live.json').read_text())
    assert len(report['trials']) == 36
    for t in report['trials']:
        assert t['runs']['P'][0]['counts'] == t['runs']['A'][0]['counts']
        for k in 'PAE':
            assert len(t['runs'][k]) == 8
            for r in t['runs'][k]:
                assert sum(r['counts']) == report['sizes'][t['task']]
                assert min(r['counts']) >= 0
        t['run'] = name
        trials.append(t)

def time(t,k):
    return sum(row['totalMs'] for row in t['runs'][k])

def summary(title,group):
    p,a,e = [sum(time(t,k) for t in group) for k in 'PAE']
    ratios = [time(t,'A')/time(t,'P') for t in group]
    waits = []
    for k in 'PAE':
        rows = [r for t in group for r in t['runs'][k]]
        waits.append(100*(1-sum(sum(r['elapsed']) for r in rows)/(3*sum(r['ms'] for r in rows))))
    print(f'{title:20} {p/1000:6.2f} {a/1000:6.2f} {e/1000:6.2f} {100*(1-a/p):6.1f} {100*(1-median(ratios)):6.1f} {sum(v < 1 for v in ratios):2}/{len(group):2} {max(ratios):5.2f}',*(round(w,1) for w in waits))

print('groep                  P(s)   A(s)   E(s) winst% med.%  A<P  maxA/P wachten% P A E')
for name in ['eerste','tweede']:
    summary(name, [t for t in trials if t['run']==name])
for task in ['matrix','hash','gzip']:
    group = [t for t in trials if t['task']==task]
    summary(task,group)
    for name in ['eerste','tweede']:
        summary(task+' '+name,[t for t in group if t['run']==name])
for flag in [False,True]:
    summary('met extra belasting' if flag else 'zonder extra last',[t for t in trials if (t['loadIndex'] is not None)==flag])
summary('samen',trials)

# Sample whole pairs of conditions together, preserving browser assignment and task.
rng = Random(1701)
strata = []
for task in ['matrix','hash','gzip']:
    for run in ['eerste','tweede']:
        pairs = []
        for i in range(6):
            group = [t for t in trials if t['run']==run and t['task']==task and t['block']==i]
            assert len(group)==2
            pairs.append(tuple(sum(time(t,k) for t in group) for k in 'PA'))
        strata.append(pairs)
draws = []
for _ in range(5000):
    p,a = map(sum,zip(*(pair for s in strata for pair in rng.choices(s,k=6))))
    draws.append(100*(1-a/p))
draws.sort()
print('Percentielen 2,5 en 97,5 van de tijdwinst in %, 5000 trekkingen',round(draws[124],1),round(draws[4874],1))
