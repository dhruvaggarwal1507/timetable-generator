import random
import mysql.connector

con=mysql.connector.connect(host="localhost",user="root",password="Da882601")
cur=con.cursor()


def user():
    global periods
    global days
    global classes
    global subjects
    global teachers
    global subjects2
    global classs
    subjects=[]
    periods=int(input("Enter the number of periods:- "))                                #takes input for periods
    print()
    days=int(input("Enter the number of days:- "))                                      #takes number for days
    print()
    subjectT=input("Enter the theory subject separated by comma:- ").split(',')         #subject input user(theory)
    print()
    subjectL=input("Enter the practical subject separated by comma:- ").split(',')      #subject input user(practical)
    print()
    subject1=[]
    subjects=[sub.strip() for sub in subjectT]+subject1                                 #theory lectures ko list mein le rha hai
    #print("subject theory",subjects)
    subjects2=[sub.strip() for sub in subjectL]                                         #practical lecturrs ko list mein le rha hai
    subjects2=subjects+subjects2
    subjects=tuple(subjects)
    subjects2=tuple(subjects2)
    classes=int(input("Enter the number of classes for which you want to make time table:- "))
    print()
    teachers={}
    classs=[]
    for i in range(1,classes+1):
        classs.append("class"+" "+str(i))
   # print(classs)

def teacher_assigning(classs):                                                          #random tacher subject wise and class wise assign kr rha h ye function
    global assigned_teachers
    subject_teachers={}
    for i in subjects2:
        if i!="free":
            print("Enter teachers name for",i," subject separated by comma")
            a=input().split(',')
            l=[li.strip() for li in a]
            subject_teachers[i]=l
    assigned_teachers={}                                                                #dictionary mein saare teachers aagye h select hokr
    for cls in classs:
        assigned_teachers[cls]={}
        for subject,teach in subject_teachers.items():
            a_t=random.choice(teach)
            assigned_teachers[cls][subject]=a_t                                         ##dictionary mein saare teachers aagye h select hokr
    #print(assigned_teachers)
    #print(subject_teachers)
    

def insertion_columns(periods,classes,days,assigned_teachers):                          #ye function tables create kr rha h sirf structure table ka
    for k in range(1,classes+1):
        cur.execute("create table class{}(DAY varchar(244))".format(k))
        for i in range(1,days+1):
            cur.execute("insert into class{} values('day{}')".format(k,i))
            con.commit()
        for i in range(1,periods+1):
            cur.execute("alter table class{} add period{} varchar(244)".format(k,i))
            con.commit()
        con.commit()
#user()
#teacher_assigning(classs)
#insertion_columns(periods,classes,days,assigned_teachers)

def without_repetition(periods,days,classes,subjects,teachers,subjects2,assigned_teachers):
    for i in range(1,classes+1):
        
        for j in range(1,days+1):
            subject3=list(subjects)
            subject4=list(subjects2)
            
            for k in range(1,periods//2+1,1):
                rc=random.choice(subject3)
                rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,k,rcc,j))
                con.commit()
                poped=subject3.remove(rc)
                poped=subject4.remove(rc)
            for l in range(periods//2+1,periods+1):
                rc=random.choice(subject4)
                rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,l,rcc,j))
                con.commit()
                poped=subject4.remove(rc)


def with_repetition(periods,days,classes,subjects,teachers,subjects2,assigned_teachers,alist,rep_sub,blist):
    global sub_rep
    sub_rep=int(input("Enter the number of subjects you want to get repeated:- "))
    print()
    for i in range(0,sub_rep):
        rs=input("Which subject you want to get repeated:- ")
        rep_sub.append(rs)
    while len(alist)<sub_rep:
        a=random.randint(1,days)
        if a not in alist:
            alist.append(a)
    while len(blist)<sub_rep:
        b=random.randint(1,periods-1)
        if b not in blist:
            if b+1 not in blist and b-1 not in blist:
                blist.append(b)
    print(alist)
    print(blist)
    print(rep_sub)
    for i in range(1,classes+1):

        for j in range(1,days+1):
            if j in alist:
                subject3=list(subjects)
                subject4=list(subjects2)

                for k in range(1,periods+1):
                    if k in blist:
                        rc=random.choice(rep_sub)
                        rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                        cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,k,rcc,j))
                        cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,k+1,rcc,j))
                        con.commit()
                        #poped=rep_sub.remove(rc)
                        #poped=subject4.remove(rc)
                    elif k-1 in blist:
                        continue
                    else:
                        rc=random.choice(subject4)
                        rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                        cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,k,rcc,j))
                        con.commit()

            elif j not in alist:
                subject3=list(subjects)
                subject4=list(subjects2)

                for k in range(1,periods//2+1,1):
                    rc=random.choice(subject3)
                    rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                    cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,k,rcc,j))
                    con.commit()
                    poped=subject3.remove(rc)
                    poped=subject4.remove(rc)
                for l in range(periods//2+1,periods+1):
                    rc=random.choice(subject4)
                    rcc=rc+" "+assigned_teachers["class"+" "+str(i)][rc]
                    cur.execute("update class{} set period{}='{}' where DAY='day{}'".format(i,l,rcc,j))
                    con.commit()
                    poped=subject4.remove(rc)
            
def main():                     
    user()
    print()
    print("\t\t\t\t\tASSIGNING THE TEACHERS")
    print()
    print()

    teacher_assigning(classs)
    print()

    insertion_columns(periods,classes,days,assigned_teachers)
    choice=input("Do you want to repeat any specific subject (yes/no):- ")
    if choice=='yes':
        with_repetition(periods,days,classes,subjects,teachers,subjects2,assigned_teachers,alist,rep_sub,blist)

    else:
        without_repetition(periods,days,classes,subjects,teachers,subjects2,assigned_teachers)

    print()
    print("\t\t\t\t\tTime table done")
    print()
    print()




################################################################################################################

    




rep_sub=[]
alist=[]
blist=[]

print("\t\t\t\t\t\t\tTIME TABLE GENERATOR")
print()
print()
print()

ch='yes'
while ch=='yes':
    print("\t\t\t\tEnter for which branch you want to make timetable of")
    print()
    print("\t\t\t\t\t1. AI&DS")
    print("\t\t\t\t\t2. CSE")
    print("\t\t\t\t\t3. AI&ML")
    print("\t\t\t\t\t4. R.A.I")
    print("\t\t\t\t\t5. IT")
    print("\t\t\t\t\t6. Mechanical")
    print("\t\t\t\t\t7. ECE")
    print("\t\t\t\t\t8. BBA")
    print("\t\t\t\t\t9. MBA")
    print("\t\t\t\t\t10. BCA")
    print("\t\t\t\t\t11. NO")
    
    print()
    course=int(input("Enter the digit of the course:- "))
    if course==1:
        cur.execute("drop database if exists AIDS")
        cur.execute("create database if not exists AIDS")
        cur.execute("use AIDS")
        main()
        con.commit()
    elif course==2:
        cur.execute("drop database if exists CSE")
        cur.execute("create database if not exists CSE")
        cur.execute("use CSE")
        main()
        con.commit()

    elif course==3:
        cur.execute("drop database if exists AIML")
        cur.execute("create database if not exists AIML")
        cur.execute("use AIML")
        main()
        con.commit()
    elif course==4:
        cur.execute("drop database if exists RAI")
        cur.execute("create database if not exists RAI")
        cur.execute("use RAI")
        main()
        con.commit()
    elif course==5:
        cur.execute("drop database if exists IT")
        cur.execute("create database if not exists IT")
        cur.execute("use IT")
        main()
        con.commit()
    elif course==6:
        cur.execute("drop database if exists MECHANICAL")
        cur.execute("create database if not exists MECHANICAL")
        cur.execute("use MECHANICAL")
        main()
        con.commit()
    elif course==7:
        cur.execute("drop database if exists ECE")
        cur.execute("create database if not exists ECE")
        cur.execute("use ECE")
        main()
        con.commit()
    elif course==8:
        cur.execute("drop database if exists BBA")
        cur.execute("create database if not exists BBA")
        cur.execute("use CSE PLAIN")
        main()
        con.commit()
    elif course==9:
        cur.execute("drop database if exists MBA")
        cur.execute("create database if not exists MBA")
        cur.execute("use CSE MASALA")
        main()
        con.commit()
    elif course==10:
        cur.execute("drop database if exists BCA")
        cur.execute("create database if not exists BCA")
        cur.execute("use CSE")
        main()
        con.commit()
    elif course==11:
        break

    ch=input("Do you want to generate timetable for more branches(yes/no):- ")
    print()



print("\t\t\t\tOpen MySQL to see the timetable")


############### THE END
