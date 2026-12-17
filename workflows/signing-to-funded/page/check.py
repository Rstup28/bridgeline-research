# Checks the workflow's files agree with each other. Usage: python3 page/check.py  (exit 1 on an error)
# - every S, O, T and E id cited in cards.yaml or model.yaml exists in decisions.yaml or the error-case list;
# - no id is defined twice; every hold in model.yaml says whether a screen exists to act from it.
import os, re, sys, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return yaml.safe_load(open(os.path.join(ROOT, n)))
cards, dec, model = load('cards.yaml'), load('decisions.yaml'), load('model.yaml')
errors, warnings = [], []
ids = [r[0] for k in ('settled', 'open', 'todo') for r in dec[k]] + [e[0] for e in cards['flow']['E']]
for i in {x for x in ids if ids.count(x) > 1}:
    errors.append(f'{i} is defined more than once')
known = set(ids) | {r[0] for r in dec.get('retired', [])}
text = open(os.path.join(ROOT, 'cards.yaml')).read() + open(os.path.join(ROOT, 'model.yaml')).read() \
    + open(os.path.join(ROOT, 'decisions.yaml')).read()
for ref in sorted(set(re.findall(r'\b([SOTE]\d{1,3})\b', text))):
    if ref not in known:
        errors.append(f'{ref} is cited but not defined')
for h in model.get('holds', []):
    if 'ui' not in h:
        errors.append(f"hold without a ui field: {h.get('what')}")
    elif str(h['ui']).split()[0] in ('none', 'tbd'):
        warnings.append(f"no screen yet: {h['where']}: {h['what']}")
for w in warnings: print('warning:', w)
for e in errors: print('error:', e)
print(f'{len(known)} ids, {len(errors)} errors, {len(warnings)} warnings')
sys.exit(1 if errors else 0)
