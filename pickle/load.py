import pickle

with open('ff.pkl','rb') as obj:
    data = pickle.load(obj)
    print(data)