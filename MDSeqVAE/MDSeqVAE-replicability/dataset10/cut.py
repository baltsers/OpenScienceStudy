import pdb
from sklearn.model_selection import train_test_split


f=open('vocab_opcode-32-windows.data',encoding='ascii')
f2=open('vocab_opcode-32-windows2.data','w',encoding='ascii')
f3=open('labels-32-windows.data',encoding='ascii')
f4=open('labels-32-windows2.data','w',encoding='ascii')

Xs=[]
lines=f.readlines()
iii=0
X=''
for l in lines:
    if l=='-----\n':
        Xs.append(X)
        X=''
    else:
        #pdb.set_trace()
        X=X+l

text=f3.read()
Ys=[]
for t in text:
    if t!=' ':
        Ys.append(t)

_,Xnews,_,Ynews=train_test_split(Xs,Ys,test_size=0.1)

for Xnew in Xnews:
    f2.write(Xnew)
    f2.write('-----\n')

for Ynew in Ynews:
    f4.write(Ynew)
    f4.write(' ')

f2.close()
f4.close()

f=open('vocab_opcode-32-ubuntu.data',encoding='ascii')
f2=open('vocab_opcode-32-ubuntu2.data','w',encoding='ascii')
f3=open('labels-32-ubuntu.data',encoding='ascii')
f4=open('labels-32-ubuntu2.data','w',encoding='ascii')

Xs=[]
lines=f.readlines()
iii=0
X=''
for l in lines:
    if l=='-----\n':
        Xs.append(X)
        X=''
    else:
        #pdb.set_trace()
        X=X+l

text=f3.read()
Ys=[]
for t in text:
    if t!=' ':
        Ys.append(t)

_,Xnews,_,Ynews=train_test_split(Xs,Ys,test_size=0.1)

for Xnew in Xnews:
    f2.write(Xnew)
    f2.write('-----\n')

for Ynew in Ynews:
    f4.write(Ynew)
    f4.write(' ')

f2.close()
f4.close()


