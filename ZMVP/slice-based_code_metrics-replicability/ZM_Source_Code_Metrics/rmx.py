import os
os.chdir("./9_projects")
fs=os.listdir()
i=0
for f in fs:
    if i%10!=0:
        os.remove(f)
    i=i+1
