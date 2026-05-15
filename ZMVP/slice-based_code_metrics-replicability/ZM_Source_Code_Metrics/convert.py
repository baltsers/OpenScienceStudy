import os

metrics=open("metrics.txt","r")
dataset=open("dataset.arff","w")

dataset.write("@relation R_data_frame\n\n@attribute Empty_Lines numeric\n@attribute Lines_Of_Comments numeric\n@attribute Lines_Of_Program numeric\n@attribute Physic_Lines numeric\n@attribute n1_Number_Of_Distinct_Operators numeric\n@attribute n2_Number_Of_Distinct_Operands numeric\n@attribute n_Program_Vocabulary numeric\n@attribute N1_Total_Number_Of_Operators numeric\n@attribute N2_Total_Number_Of_Operands numeric\n@attribute N_Program_Length numeric\n@attribute B_Number_of_Delivered_Bugs_1 numeric\n@attribute B_Number_of_Delivered_Bugs_2 numeric\n@attribute D_Difficulty numeric\n@attribute E_Effort numeric\n@attribute T_Time_Required_To_Program numeric\n@attribute V_Volume numeric\n@attribute _N_Calculated_Program_Length numeric\n@attribute McCab_Number numeric\n@attribute IsVulnerable {no,yes}\n\n@data\n")

lines=metrics.readlines()

attribute=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,"no"]

for i in range(len(lines)):
    if "the number of empty lines" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[0]=lines[i][j+1:-1]

    if "the number of lines of comments" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[1]=lines[i][j+1:-1]

    if "the number of lines of program" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[2]=lines[i][j+1:-1]

    if "the number of physic lines" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[3]=lines[i][j+1:-1]

    if "The number of distinct operators" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[4]=lines[i][j+1:-1]
        
    if "The number of distinct operands" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[5]=lines[i][j+1:-1]

    if "The program vocabulary" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[6]=lines[i][j+1:-1]

    if "The total number of operators" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[7]=lines[i][j+1:-1]

    if "The total number of operands" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[8]=lines[i][j+1:-1]

    if "The program length" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[9]=lines[i][j+1:-1]

    if "The Number of delivered Bugs 1" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[10]=lines[i][j+1:-1]

    if "The Number of delivered Bugs 2" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[11]=lines[i][j+1:-1]
 
    if "The program Difficulty" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[12]=lines[i][j+1:-1]+".000000"

    if "The program Effort" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[13]=lines[i][j+1:-1]
 
    if "The Time required to program" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[14]=lines[i][j+1:-1]
 
    if "The program Volume" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[15]=lines[i][j+1:-1]

    if "The Calculated program length" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[16]=lines[i][j+1:-1]

    if "The McCabe number" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        #print(lines[i][j+1:-1]+",")
        attribute[17]=lines[i][j+1:-1]
 
    if "END File" in lines[i]:
        j=len(lines[i])-1
        while lines[i][j]!=' ':
            j-=1
        if "cve" in lines[i][j+1:-1] or "CVE" in lines[i][j+1:-1]:
            attribute[18]="yes"
        else:
            attribute[18]="no"
        for k in range(len(attribute)):
            if k!=len(attribute)-1:
                dataset.write(attribute[k]+",")
            else:
                dataset.write(attribute[k]+"\n")

















metrics.close()
dataset.close()
