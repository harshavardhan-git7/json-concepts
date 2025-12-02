import json

with open('dup.json','r') as obj:
    content = obj.read()
    data = json.loads(content)
    print(data)