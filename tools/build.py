"""Build recipes.json for the app from the raw recipe files in tools/raw/*.json.

Each raw file is one recipe as read from its Budget Bytes page:
{"url", "title", "rating", "votes", "servings", "total_time", "course", "calories", "protein", "carbs", "fat",
 "ingredients": [lines], "steps": [short steps written in our own words], "tags": [...]}

Run:  python3 tools/build.py      (from the repository root)
"""
import json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from ingredients import I
from parse import parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'tools', 'raw')
CORE = set(json.load(open(os.path.join(ROOT, 'tools', 'core_ids.json'))))          # ingredient ids built into index.html
BUILTIN_URLS = set(json.load(open(os.path.join(ROOT, 'tools', 'builtin_urls.json'))))  # the 33 hand-made recipes

MEAL = {'breakfast', 'lunch', 'dinner'}


def slug(url):
    return 'bb-' + re.sub(r'[^a-z0-9]+', '-', url.rstrip('/').split('/')[-1].lower()).strip('-')[:60]


def mins(t):
    t = t or ''
    h = re.search(r'(\d+)\s*h', t)
    m = re.search(r'(\d+)\s*m', t)
    return (int(h.group(1)) * 60 if h else 0) + (int(m.group(1)) if m else 0)


def types(r):
    c = (r.get('course') or '').lower()
    tags = [t.lower() for t in r.get('tags') or []]
    title = (r.get('title') or '').lower()
    ty = []
    if c in MEAL:
        ty.append(c)
    if c == 'dinner' and (set(tags) & {'soup', 'salad', 'sandwich'} or re.search(r'soup|salad|sandwich|wrap|bowl|quesadilla|chili', title)):
        ty.append('lunch')
    if c == 'lunch' and re.search(r'soup|chili|stew|pasta|bowl|curry|stir fry|casserole', title):
        ty.append('dinner')
    return ty


def art(r, ids):
    t = (r['title'] + ' ' + ' '.join(r.get('tags') or [])).lower()
    has = lambda *k: any(x in ids for x in k)
    v = 'plate'
    if re.search(r'soup|stew|chili|curry|bowl|salad|ramen|pho|congee|oats|oatmeal|porridge|yogurt|parfait|smoothie|dal|chowder|gumbo|jambalaya', t): v = 'bowl'
    if re.search(r'casserole|bake|baked|lasagna|enchilada|pot pie|shepherd|cottage pie|ziti|gratin|quiche|strata|cobbler|crisp|bars|loaf', t): v = 'dish'
    if re.search(r'skillet|one pot|stir fry|stir-fry|hash|fried rice|frittata|shakshuka|sheet pan', t) and v == 'plate': v = 'pan'
    b = 'none'
    if re.search(r'tomato soup|chili|minestrone|tortilla soup|taco soup|marinara|shakshuka|menemen|tomato', t) and v == 'bowl': b = 'soupr'
    elif re.search(r'curry|dal|tikka|masala|korma', t): b = 'curry'
    elif re.search(r'soup|stew|chowder|ramen|pho|broth|gumbo', t): b = 'soup'
    elif re.search(r'pancake|crepe|french toast|waffle', t): b = 'pancake'
    elif re.search(r'oat|porridge|granola|muesli', t): b = 'oats'
    elif re.search(r'yogurt|parfait|smoothie', t): b = 'yogurt'
    elif re.search(r'frittata|quiche|omelet|egg bake|strata', t): b = 'omelette'
    elif re.search(r'muffin', t): b = 'muffins'
    elif re.search(r'meatloaf', t): b = 'loaf'
    elif re.search(r'quesadilla', t): b = 'quesa'
    elif re.search(r'burrito|wrap|roll-up|pinwheel', t): b = 'burrito'
    elif re.search(r'taco|fajita|tostada', t): b = 'tortilla'
    elif re.search(r'sandwich|melt|sub|burger|slider|toast|grilled cheese|panini|bagel', t): b = 'sandwich'
    elif re.search(r'slaw|cabbage', t): b = 'slaw'
    elif re.search(r'fried rice|jambalaya|risotto|spanish rice|mexican rice|rice', t) or 'rice' in ids: b = 'redrice' if re.search(r'spanish|mexican|jambalaya', t) else 'rice'
    elif re.search(r'pasta|spaghetti|noodle|mac|ziti|penne|lasagna|lo mein|alfredo|carbonara|orzo|tortellini', t) or has('pasta', 'mac', 'noodles'): b = 'pasta'
    elif re.search(r'mash|shepherd|cottage pie', t): b = 'mash'
    elif re.search(r'potato|hash', t) or has('potato', 'sweetpot', 'hashb'): b = 'potato'
    elif re.search(r'egg', t) and 'eggs' in ids: b = 'omelette'
    tops = []
    order = [('meatball', ('meatball',)), ('beef', ('beef', 'gpork', 'gturkey', 'sausage', 'steak', 'bacon', 'ham', 'pork', 'hotdog')),
             ('chicken', ('breast', 'thigh', 'shrimp', 'fish', 'tofu')), ('broc', ('broc', 'cauli')), ('beans', ('beans', 'kidney', 'pinto', 'chickpea', 'lentil')),
             ('pepper', ('pepper', 'jalap', 'zucchini')), ('carrot', ('carrot', 'sweetpot')), ('peas', ('peas',)), ('corn', ('corn',)), ('mush', ('mush',)),
             ('lettuce', ('spinach', 'lettuce', 'herbs', 'cabbage', 'avocado')), ('blue', ('blue',)), ('banana', ('banana',)), ('raisin', ('raisins', 'nuts')),
             ('celery', ('celery',)), ('cheese', ('cheddar', 'mozz', 'feta', 'parm'))]
    if 'meatball' in t: tops.append('meatball')
    for piece, ks in order:
        if piece != 'meatball' and has(*ks) and len(tops) < 4: tops.append(piece)
    if 'eggs' in ids and b not in ('omelette', 'pancake', 'muffins') and r.get('course') == 'breakfast' and len(tops) < 4: tops.insert(0, 'scram')
    if b in ('soupr', 'pasta') and re.search(r'marinara|bolognese|meatball|spaghetti|ziti|lasagna|goulash|tomato', t): tops.insert(0, 'sauce')
    return [v, b, tops]


def build():
    out, skipped, cov_lines = [], [], 0
    for fn in sorted(glob.glob(os.path.join(RAW, '*.json'))):
        try:
            r = json.load(open(fn))
        except Exception as e:
            skipped.append((fn, 'bad json'))
            continue
        url = r.get('url', '')
        if url in BUILTIN_URLS:
            continue
        ty = types(r)
        nut = [r.get('calories'), r.get('protein'), r.get('carbs'), r.get('fat')]
        if not ty:
            skipped.append((url, 'not a meal: ' + str(r.get('course'))))
            continue
        if any(x is None for x in nut) or not r.get('servings') or not r.get('ingredients'):
            skipped.append((url, 'missing nutrition/servings/ingredients'))
            continue
        if not r.get('rating'):
            skipped.append((url, 'no rating'))
            continue
        ing, unmatched, matched = {}, [], 0
        for line in r['ingredients']:
            id, amt, note = parse(line)
            if id is None:
                unmatched.append(line)
                continue
            matched += 1
            if amt > 0:
                ing[id] = round(ing.get(id, 0) + amt, 3)
        real = [l for l in r['ingredients'] if not re.search(r'\bsalt\b|pepper \(|to taste|water\b', l.lower())]
        cov = matched / max(1, len(r['ingredients']))
        if cov < 0.6:
            skipped.append((url, f'only {cov:.0%} of ingredients recognised: {unmatched[:3]}'))
            continue
        t = r.get('total_time') or ''
        rec = dict(id=slug(url), ty=ty, n=r['title'].strip()[:80], u=url.replace('https://www.budgetbytes.com/', ''), rt=round(float(r['rating']), 2), rv=int(r.get('votes') or 0),
                   sv=max(1, int(round(float(r['servings'])))), t=t, m=mins(t), nut=[int(round(float(x))) for x in nut], lines=r['ingredients'], i=ing,
                   s=[s[:160] for s in (r.get('steps') or [])][:6], tg=[x.lower() for x in (r.get('tags') or [])][:8], a=art(r, ing))
        if unmatched:
            rec['um'] = len(unmatched)
        out.append(rec)
    used = {k for r in out for k in r['i']}
    extra = {k: [d['name'], d['size'], d['unit'], d['price'], d['aisle'], d['est'], d['pantry']] for k, d in I.items() if k in used and k not in CORE}
    data = dict(v=1, ing=extra, recipes=sorted(out, key=lambda r: r['n']))
    json.dump(data, open(os.path.join(ROOT, 'recipes.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
    print(f'{len(out)} recipes ({sum("breakfast" in r["ty"] for r in out)} breakfast, {sum("lunch" in r["ty"] for r in out)} lunch, {sum("dinner" in r["ty"] for r in out)} dinner), {len(extra)} extra ingredients')
    for s in skipped:
        print('skipped', s)


if __name__ == '__main__':
    build()
