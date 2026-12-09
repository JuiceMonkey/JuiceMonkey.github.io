"""Turn a recipe ingredient line ("1 15oz. can black beans, drained") into (ingredient id, amount in that ingredient's unit)."""
import re
from ingredients import I, SPICE_WORDS, COND_WORDS, BAKE_WORDS

# grams in one piece, for ingredients counted in pieces (ea/clove/rib/slice) when a recipe gives a weight
EA_G = {'broc': 350, 'pepper': 150, 'banana': 120, 'apple': 180, 'cabbage': 900, 'lettuce': 500, 'gtom': 300, 'avocado': 170, 'lemon': 100, 'lime': 60,
        'cauli': 600, 'jalap': 20, 'herbs': 50, 'eggs': 50, 'tort': 45, 'bread': 35, 'gonion': 15, 'celery': 50, 'garlic': 5, 'fruit': 200,
        'tacoseas': 28, 'ranchs': 28}

FRAC = {'½': .5, '⅓': 1 / 3, '⅔': 2 / 3, '¼': .25, '¾': .75, '⅛': .125, '⅜': .375, '⅝': .625, '⅞': .875, '⅕': .2, '⅙': 1 / 6}
UNITS = [  # (regex, canonical)
    (r'cups?|c\.', 'cup'), (r'tablespoons?|tbsps?\.?|tbs\.?|T\b', 'tbsp'), (r'teaspoons?|tsps?\.?|t\b', 'tsp'),
    (r'ounces?|oz\.?', 'oz'), (r'pounds?|lbs?\.?', 'lb'), (r'kilograms?|kg', 'kg'), (r'grams?|g\b', 'g'),
    (r'millilit(?:er|re)s?|ml', 'ml'), (r'lit(?:er|re)s?|l\b', 'l'), (r'quarts?|qt', 'qt'), (r'pints?|pt', 'pint'),
    (r'cans?|tins?', 'can'), (r'jars?', 'jar'), (r'packages?|pkgs?\.?|packets?|boxe?s?|bags?', 'pkg'),
    (r'cloves?', 'clove'), (r'ribs?|stalks?', 'rib'), (r'slices?', 'slice'), (r'bunch(?:es)?', 'bunch'), (r'heads?', 'head'),
    (r'pinch(?:es)?|dash(?:es)?', 'pinch'), (r'sprigs?', 'sprig'), (r'large|medium|small|whole', 'count'),
]
UNIT_RE = re.compile(r'^(' + '|'.join(u for u, _ in UNITS) + r')(?=[\s.,)]|$)', re.I)


def num(t):
    t = t.strip()
    for k, v in FRAC.items():
        if k in t:
            rest = t.replace(k, '').strip()
            return (float(rest) if rest else 0) + v
    mm = re.fullmatch(r'(\d+)\s+(\d+)/(\d+)', t)
    if mm:
        return int(mm.group(1)) + int(mm.group(2)) / int(mm.group(3))
    if '/' in t:
        a, b = t.split('/', 1)
        try:
            return float(a) / float(b)
        except ValueError:
            return None
    try:
        return float(t)
    except ValueError:
        return None


def canon(u):
    for rx, c in UNITS:
        if re.fullmatch(rx, u, re.I):
            return c
    return None


# every matching phrase, longest first, so "chicken broth" wins over "chicken" and "sour cream" over "cream"
PHRASES = sorted([(kw, id) for id, d in I.items() for kw in d['kw']], key=lambda x: -len(x[0]))


def find_item(name):
    n = ' ' + re.sub(r'[^a-z0-9%\- ]', ' ', name.lower()) + ' '
    n = re.sub(r'\s+', ' ', n)
    best = None
    for kw, id in PHRASES:
        i = n.find(' ' + kw + ' ')
        if i < 0 and not kw.endswith('s'):
            i = n.find(' ' + kw + 's ')
        if i >= 0 and (best is None or i < best[1] or (i == best[1] and len(kw) > len(best[2]))):
            # earliest mention wins (the main noun usually comes first after the amount); ties go to the longer phrase
            best = (id, i, kw)
            if i <= 1:
                break
    if best:
        return best[0]
    for words, id in ((BAKE_WORDS, 'bake'), (COND_WORDS, 'cond'), (SPICE_WORDS, 'spice')):
        for w in sorted(words, key=len, reverse=True):
            if ' ' + w + ' ' in n or ' ' + w + 's ' in n:
                return id
    return None


def parse(line):
    """returns (id, amount, note) or (None, 0, reason)"""
    raw = line
    l = line.replace('–', '-').replace('—', '-')
    low = l.lower()
    if 'optional' in low or 'for serving' in low or 'for garnish' in low or 'to serve' in low:
        opt = True
    else:
        opt = False
    grams = re.search(r'\((?:about |approx\.? )?(\d+(?:\.\d+)?)\s*(g|ml)\b', l, re.I)
    l2 = re.sub(r'\([^)]*\)', ' ', l)
    l2 = re.sub(r'\$\d+(\.\d+)?\*?', ' ', l2)
    m = re.match(r'\s*((?:\d+\s+(?=\d+/\d+))?(?:\d+/\d+|\d*\.?\d+)?\s*[½⅓⅔¼¾⅛⅜⅝⅞⅕⅙]?)(?:\s*-\s*(?:\d+/\d+|\d*\.?\d+[½⅓⅔¼¾⅛]?))?\s*(.*)', l2)
    qty = num(m.group(1)) if m and m.group(1).strip() else None
    rest = m.group(2) if m else l2
    unit = None
    size = None
    # "15oz. can" / "15.5 oz. can" / "28 oz can"
    sm = re.match(r'(\d+(?:\.\d+)?)\s*-?\s*(oz|ounce|g|ml|lb)\.?\s+(cans?|jars?|packages?|pkgs?|boxe?s?|bags?|containers?)\b\s*(.*)', rest, re.I)
    if sm:
        size = (float(sm.group(1)), canon(sm.group(2)) or sm.group(2).lower())
        unit = 'can'
        rest = sm.group(4)
    else:
        um = UNIT_RE.match(rest.strip())
        if um:
            unit = canon(um.group(1))
            rest = rest.strip()[um.end():]
    id = find_item(rest)
    if not id:
        return None, 0, 'unmatched'
    d = I[id]
    if d['pantry'] and id in ('spice', 'cond', 'bake'):
        return id, 0.03, 'pantry'
    if qty is None:
        qty = 1
    amt = amount(id, qty, unit, size, grams)
    if opt:
        return id, 0, 'optional'
    return id, amt, ''


def to_grams(qty, unit, size):
    if unit == 'oz': return qty * 28.35
    if unit == 'lb': return qty * 453.6
    if unit == 'kg': return qty * 1000
    if unit == 'g': return qty
    if unit == 'ml': return qty
    if unit == 'l': return qty * 1000
    if unit == 'qt': return qty * 946
    if unit == 'pint': return qty * 473
    if unit == 'can' and size:
        v, u = size
        return qty * to_grams(v, u, None)
    return None


def cups(qty, unit):
    return {'cup': qty, 'tbsp': qty / 16, 'tsp': qty / 48, 'pinch': qty / 200}.get(unit)


def amount(id, qty, unit, size, grams):
    d = I[id]
    u = d['unit']
    if u in ('g', 'ml'):
        if grams:
            return float(grams.group(1))
        g = to_grams(qty, unit, size)
        if g is not None:
            return g
        c = cups(qty, unit)
        if c is not None:
            return c * (d['cup'] or (240 if u == 'ml' else 150))
        if unit == 'can':
            return qty * (d['each'] or 425)
        if unit in ('pkg', 'jar'):
            return qty * min(d['size'], d['each'] * 4 if d['each'] else d['size'])
        if unit == 'bunch':
            return qty * 100
        if unit in ('slice', 'clove'):
            return qty * (d['each'] or 25)
        return qty * (d['each'] or 100)
    # counted items
    if unit in ('cup', 'tbsp', 'tsp', 'pinch'):
        c = cups(qty, unit)
        return c * (d['cup'] or 1)
    if unit == 'pint' and id == 'gtom':
        return qty
    g = to_grams(qty, unit, size)
    if g is not None:
        return g / EA_G.get(id, 100)
    if unit == 'bunch' and id == 'herbs':
        return qty
    if unit in ('pkg', 'jar', 'can'):
        return qty * (1 if d['size'] <= 1 else d['size'] / 2)
    if unit == 'head' and id == 'garlic':
        return qty * 10
    return qty


if __name__ == '__main__':
    import sys
    for t in sys.argv[1:]:
        print(t, '->', parse(t))
