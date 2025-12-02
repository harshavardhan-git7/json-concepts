import pickle
with open('focus.pkl','rb') as obj:
    content = obj.read()
    data = pickle.loads(content)
    print(data)