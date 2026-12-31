"""The page prints its counts with JavaScript, so check_production (which reads the file, not the screen) cannot see them.
Fill the two placeholders of one heading with the numbers the RENDERED page shows (dd.txt), and refuse if it does not show them."""
import re,sys
html,txt,out=sys.argv[1:4]
s=open(html).read();t=open(txt).read()
m=re.search(r"(\d+) of (\d+) reports give both the aim and the doubt",t); assert m,"rendered page does not print it"
a="{{both:aim,doubt}} of {{N}} reports give both the aim and the doubt"; assert s.count(a)==1
open(out,"w").write(s.replace(a,m.group(0))); print("filled:",m.group(0))
