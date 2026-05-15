from capstone import *
import pdb
import os



#binFile = open("goodB2G_1000.c.o","rb")

dckmFile = open("binaries-32-windows.data","w")
labelFile = open("labels-32-windows.data","w")

for filename in os.listdir("./"):
    if os.path.splitext(filename)[1]==".o":
        binFile=open(filename,"rb")
        context=binFile.read()
        start=0
        for i in range(len(context)-3):
            if context[i]==85 and context[i+1]==137 and context[i+2]==229:
                start=i
                break
        text=context[start:]
#print(text)
#text=b"\x55\x89\xe5\x57\x53\xc7\x44\x24\x04\x41\x00\x00\x00\xc7\x44\x24\x08\x63\x00\x00\x00"
#print(text)
        md=Cs(CS_ARCH_X86,CS_MODE_32)
        for i in md.disasm(text,0x1000):
            dckmFile.write("%d|" %(i.bytes[0]))
            for j in range(len(i.bytes)):
                dckmFile.write("%d" %(i.bytes[j]))
                if j<len(i.bytes)-1:
                    dckmFile.write(",")
            dckmFile.write("\n")
    #print("0x%x:\t%s\t%s" %(i.address,i.mnemonic,i.op_str))
            if i.mnemonic=="ret":
                break
        #pdb.set_trace()
        dckmFile.write("-----\n")
        if "cve" in filename or "CVE" in filename:
            labelFile.write("1 ")
        else:
            labelFile.write("0 ")
        #pdb.set_trace()


