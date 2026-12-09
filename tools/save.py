"""Save one recipe read from a page: python3 tools/save.py URL < json_text  (writes tools/raw/<slug>.json)"""
import json, re, sys, os
url = sys.argv[1]
txt = sys.stdin.read()
m = re.search(r'\{.*\}', txt, re.S)
d = json.loads(m.group(0))
d['url'] = url
name = re.sub(r'[^a-z0-9]+', '-', url.rstrip('/').split('/')[-1].lower()).strip('-')
json.dump(d, open(os.path.join(os.path.dirname(__file__), 'raw', name + '.json'), 'w'), ensure_ascii=False, indent=0)
print('saved', name)
