import json
# The friendly end card draws every left-standing claim as a row; 8 rows run off the screen. The count stays 8 of 8.
# Shown: four of the eight, one per subject (the affairs, the disclosure, the president's stake, Vance), in the order he said them.
d=json.load(open('end-data.json'))
keep=["He was having multiple affairs with other women from other countries.","was not disclosed","He and his family are invested in Nvidia","J.D. Vance calling into the board meeting."]
d['rows']=[r for r in d['rows'] if r['words'] in keep]; assert len(d['rows'])==4
d['rows_note']="4 of 8 left-standing claims shown, one per subject; the other 4 are in standing.json"
d['next']="4 more stood too. Her reply: “Yeah, I mean, and as you point out…”"
d['guest_line']=d['guest_line'].replace(' claims played',' lines played')
d['hold_x']=2
json.dump(d,open('end-data.json','w'),indent=1,ensure_ascii=False)
