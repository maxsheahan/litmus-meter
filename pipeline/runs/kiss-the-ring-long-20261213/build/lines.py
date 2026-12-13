import json
P=lambda f:json.load(open(f))[0]['lines']
L={}
L['pirro']=[("Kayleigh McEnany","q","You have been quite busy lately."),
 ("Kayleigh McEnany","q","We learned this week about the largest meth precursor bust in United States history. How did you do it?")]+[("Jeanine Pirro","a",t) for t in P('pirro-plan.json')]
L['hannity']=[("Sean Hannity","a",t) for t in P('hannity-plan.json')]
L['dolan']=[("Donald Trump","o","I want to thank Jim Dolan. He's an incredible guy, he's a wonderful owner and all of that,"),
 ("Donald Trump","o","but he's incredible in every way. He's been my friend for a long time."),
 ("James Dolan","a",P('dolan-plan.json')[0]),
 ("James Dolan","a","First time ever that a president has received one of these rings."),
 ("Donald Trump","o","That's pretty impressive."),
 ("Donald Trump","o","And Jim's been my friend for a long time. He won the championship last year, and he's a champion."),
 ("Donald Trump","o","He's always been, in my opinion, he's always been a champion, and I appreciate it very much. Thank you, Jim.")]
L['mullin']=[("Lara Trump","q","Secretary Mullin, your team has estimated that those chemicals could have produced more than 220 tons of meth, which is astronomical."),
 ("Lara Trump","q","Explain the difference that a bust of this size ultimately will make out on our city streets and around towns here in the United States of America.")]+[("Markwayne Mullin","a",t) for t in P('mullin-plan.json')]
L['patel']=[("Kash Patel","a",t) for t in P('patel-plan.json')]
json.dump(L,open('lines.json','w'),indent=1)
