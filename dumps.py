import json

d = {'a':[11,22,33,44,55],'b':(3,1,7,4),420:True}

with open('dup.json','w') as obj:
    content = json.dumps(d,indent=2)
    obj.write(content)