import os
import pdb
import difflib
allx=[]
f=open("binaries-32-linux.data")
text=f.read()
programs=text.split('-----')
allx.extend(programs)
f=open("binaries-32-windows.data")
text=f.read()
programs=text.split('-----')
allx.extend(programs)

i=0
dup=0
for i in range(len(allx)):
    print(i)
    for j in range(i+1,i+50):
        if j>=len(allx):
            break
        sim=difflib.SequenceMatcher(None,allx[i],allx[j]).quick_ratio()
        if sim>0.95:
            dup=dup+1
            print("dup: ",dup)
            break
print("dupRate: ",dup/len(allx))

pdb.set_trace()
