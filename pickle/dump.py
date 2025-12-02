import pickle
d={'a':[11,22,33],'b':(1,2,3,),131:True}
with open('ff.pkl','wb') as obj:
    content = pickle.dump(d,obj)
    print(content)