import json 
d = {'a':[11,22,33,44,55],'b':(3,1,7,4),420:True}
with open('dm.json','w') as obj:
    json.dump(d,obj,indent=4)
    