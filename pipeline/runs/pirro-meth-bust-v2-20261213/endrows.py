import json
# The friendly end card draws every left-standing claim as a row; 13 rows run off the screen (rows start at y 520, measured
# on a trial render: the 9th row is below y 1900). The count stays 13 of 13. The rows shown are the left-standing claims on
# the lines the meter also read as played up and tagged Unsupported superlative, in the order she said them; the 'next' line says the rest also stood.
d=json.load(open('end-data.json')); spec=json.load(open('spec-v1.json')); st=json.load(open('standing.json')); st=st[0] if isinstance(st,list) else st
up={l['id'].replace('-c','-') for l in spec['lines'] if l.get('call')=='overplaying' and (l.get('tag') or {}).get('label')=='Unsupported superlative'}
keep=[l['words'] for l in st['lines'] if l['left_standing'] and l['id'] in up]
d['rows']=[r for r in d['rows'] if r['words'] in keep]
assert len(d['rows'])==len(keep)>0
d['rows_note']="%d of %d left-standing claims shown: those on lines the meter read as played up and tagged Unsupported superlative"%(len(keep),d['standing'])
d['guest_line']=d['guest_line'].replace(' claims played',' lines played')  # audit v1 item 5: the 13 are checkable claims, the 18 are scored lines
json.dump(d,open('end-data.json','w'),indent=1,ensure_ascii=False); print(len(keep),[r['words'] for r in d['rows']])
