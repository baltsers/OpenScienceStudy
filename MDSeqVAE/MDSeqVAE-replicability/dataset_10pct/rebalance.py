import pdb
import random
random.seed(1000)
#from sklearn.model_selection import train_test_split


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
        X=X+l

text=f3.read()
Ys=[]
for t in text:
    if t!=' ':
        Ys.append(t)


pos_list=[]
neg_list=[]

for i in range(len(Xs)):
    if Ys[i]=='1':
        pos_list.append([Xs[i],Ys[i]])

for i in range(len(Xs)):
    if Ys[i]=='0':
        neg_list.append([Xs[i],Ys[i]])

random.shuffle(pos_list)
random.shuffle(neg_list)



for i in range(116):
    f2.write(pos_list[i][0])
    f2.write('-----\n')
    f4.write(pos_list[i][1])
    f4.write(' ')

for i in range(1044):
    f2.write(neg_list[i][0])
    f2.write('-----\n')
    f4.write(neg_list[i][1])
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

pos_list=[]
neg_list=[]

for i in range(len(Xs)):
    if Ys[i]=='1':
        pos_list.append([Xs[i],Ys[i]])

for i in range(len(Xs)):
    if Ys[i]=='0':
        neg_list.append([Xs[i],Ys[i]])

random.shuffle(pos_list)
random.shuffle(neg_list)

for i in range(91):
    f2.write(pos_list[i][0])
    f2.write('-----\n')
    f4.write(pos_list[i][1])
    f4.write(' ')

for i in range(819):
    f2.write(neg_list[i][0])
    f2.write('-----\n')
    f4.write(neg_list[i][1])
    f4.write(' ')

f2.close()
f4.close()


