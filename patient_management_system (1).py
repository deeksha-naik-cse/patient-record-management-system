#!/usr/bin/env python
# coding: utf-8

# In[1]:


PATIENTS=[]
print("PATIENT LIST IS READY")


# In[2]:


#here we create a project menu
print("=================================")
print("patient record management")
print("=================================")
print("1. Add new patient")
print("2. view all patients")
print("3. search patient")
print("4. update patient")
print("5. Delete patient")
print("6. exit")

choice=input("Enter your choice: ")
print("you selected option:", choice)
if choice== "1":
    print("Add new patient selected")
elif choice=="2":
    print("view all patients selected")
elif choice=="3":
    print("search patient is selected")
elif choice=="4":
    print("update patient is selected")
elif choice=="5":
    print("delete patient is selected")
elif choice=="6":
    print("thank you for using patient record management system")

print("=====PATIENT REGISTRATION=====")
PATIENT_ID=input("ENTER PATIENT ID: ")
NAME=input("ENTER PATIENT NAME: ")
AGE=input("ENTER PATIENT AGE: ")
GENDER=input("ENTER GENDER: ")
CONTACT=input("ENTER CONTACT NUMBER: ")
PROBLEM=input("ENTER HEALTH PROBLEM: ")

print("\n=====PATIENT DETAILS=====")
print("PATIENT ID: ",PATIENT_ID)
print("PATIENT NAME: ",NAME)
print("PATIENT AGE: ",AGE)
print("PATIENT GENDER: ",GENDER)
print("PATIENT CONTACT NUMBER: ",CONTACT)
print("PATIENT HEALTH PROBLEM: ",PROBLEM)


# In[3]:


PATIENTS=[]

PATIENT={
    "ID": PATIENT_ID,
    "NAME": NAME,
    "AGE": AGE,
    "GENDER": GENDER,
    "CONTACT": CONTACT,
    "PROBLEM": PROBLEM
}

PATIENTS.append(PATIENT)

print("PATIENT RECORD SAVED SUCCESSFULLY!")


# In[7]:


def VIEW_ALL_PATIENTS():
    print("\n=====ALL PATIENTS=====")
    if len(PATIENTS)==0:
        print("NO PATIENT RECORD FOUND")
    else:
        for PATIENT in PATIENTS:
            print("------------------")
            print("PATIENT ID:" ,PATIENT["ID"])
            print("PATIENT NAME:" ,PATIENT["NAME"])
            print("PATIENT AGE:" ,PATIENT["AGE"])
            print("PATIENT GENDER:" ,PATIENT["GENDER"])
            print("PATIENT CONTACT:" ,PATIENT["CONTACT"])
            print("PATIENT PROBLEM:" ,PATIENT["PROBLEM"])
VIEW_ALL_PATIENTS()


# In[9]:


def SEARCH_PATIENT():
    print("\n=====SEARCH PATIENT=====")
    SEARCH_ID = input("ENTER PATIENT ID:")
    FOUND=False
    for PATIENT in PATIENTS:
        if PATIENT["ID"]==SEARCH_ID:
            print("\nPATIENT FOUND!")
            print("PATIENT NAME:" ,PATIENT["NAME"])
            print("PATIENT AGE:" ,PATIENT["AGE"])
            print("PATIENT GENDER:" ,PATIENT["GENDER"])
            print("PATIENT CONTACT:" ,PATIENT["CONTACT"])
            print("PATIENT PROBLEM:" ,PATIENT["PROBLEM"])
            FOUND = True

        if FOUND==False:
            print("PATIENT NOT FOUND")
SEARCH_PATIENT()


# In[10]:


def UPDATE_PATIENT():
    print("\n=====UPDATE PATIENT=====")
    UPDATE_ID = input("ENTER PATIENT ID:")
    FOUND = False
    for PATIENT in PATIENTS:
        if PATIENT["ID"]== UPDATE_ID:
            print("PATIENT FOUND!")
            NEW_AGE = input("Enter correct age: ")
            PATIENT["AGE"]=NEW_AGE
            print("PATIENT AGE UPDATED SUCCESSFULLY!")
            FOUND=True
        if FOUND==False:
            print("PATIENT NOT FOUND")

UPDATE_PATIENT()


# In[11]:


def DELETE_PATIENT():
    print("\n=====DELETE PATIENT=====")
    DELETE_ID=input("ENTER PATIENT ID:")
    FOUND=False
    for PATIENT in PATIENTS:
        if PATIENT["ID"]==DELETE_ID:
            PATIENTS.remove(PATIENT)
            print("PATIENT RECORD DELETED SUCCESSFULLY!")
            FOUND=True
            break
    if FOUND==False:
        print("PATIENT NOT FOUND")



# In[12]:


DELETE_PATIENT()


# In[4]:


def ADD_NEW_PATIENT():
    print("\n=====PATIENT REGISTRATION=====")
    PATIENT_ID=input("ENTER PATIENT ID:")
    for existing_PATIENT in PATIENTS:
        if existing_PATIENT["ID"]==PATIENT_ID:
            print("PATIENT ID ALREADY EXISTS")
            return
    NAME=input("ENTER PATIENT NAME: ")
    AGE=input("ENTER PATIENT AGE: ")
    GENDER=input("ENTER PATIENT GENDER:")
    CONTACT=input("ENTER THE CONTACT NUMBER: ")
    PROBLEM=input("ENTER THE PROBLEM: ")
    PATIENT={
        "ID":PATIENT_ID,
        "NAME":NAME,
        "AGE":AGE,
        "GENDER":GENDER,
        "CONTACT":CONTACT,
        "PROBLEM":PROBLEM,
    }
    PATIENTS.append(PATIENT)
    print("PATIENT RECORD SAVED SUCCESSFULLY")


# In[5]:


ADD_NEW_PATIENT()


# In[9]:


PATIENTS=[]


# In[14]:


print(PATIENTS)


# In[13]:


LOAD_RECORDS()


# In[15]:


print(PATIENTS)


# In[8]:


VIEW_ALL_PATIENTS()


# In[9]:


DELETE_PATIENT()


# In[ ]:


VIEW_ALL_PATIENTS()


# In[ ]:


with open("PATIENTS.txt", "w") as file:
    file.write("PATIENT RECORD MANAGEMENT SYSTEM")
print("DATA SAVED SUCCESSFULLY!")


# In[ ]:


with open("PATIENTS.txt","w") as file:
    for PATIENT in PATIENTS:
        file.write("patient ID: "+ PATIENT["ID"] + "\n")
        file.write("NAME: "+ PATIENT["NAME"] + "\n")
        file.write("AGE: "+ PATIENT["AGE"] + "\n")
        file.write("GENDER: "+ PATIENT["GENDER"] + "\n")
        file.write("CONTACT: "+ PATIENT["CONTACT"] + "\n")
        file.write("PROBLEM: "+ PATIENT["PROBLEM"] + "\n")
    file.write("------------------------")
print("ALL PATIENT RECORDS SAVED SUCCESSFULLY!")   


# In[ ]:


with open("PATIENTS.txt","r")as file:
    data=file.read()
print("=====SAVED PATIENT RECORDS=====")
print(data)


# In[13]:


def SEARCH_PATIENT():
    print("\n=====SEARCH PATIENT=====")
    SEARCH_ID=input("ENTER THE ID: ")
    FOUND=False
    for PATIENT in PATIENTS:
        if PATIENT["ID"]==SEARCH_ID:
            print("\nPATIENT FOUND!")
            print("PATIENT ID:",PATIENT["ID"])
            print("PATIENT NAME:",PATIENT["NAME"])
            print("AGE:",PATIENT["AGE"])
            print("GENDER:",PATIENT["GENDER"])
            print("CONTACT:",PATIENT["CONTACT"])
            print("PROBLEM:",PATIENT["PROBLEM"])
            FOUND=True
            break
        if FOUND==False:
            print("PATIENT NOT FOUND!")


# In[ ]:


def UPDATE_PATIENT():
    print("\n=====UPDATE PATIENT=====")
    SEARCH_ID=input("ENTER PATIENT ID:")
    FOUND=False
    for PATIENT in PATIENTS:
        if str(PATIENT["ID"])==SEARCH_ID:
            print("PATIENT FOUND")
            print("CURRENT CONTACT:",PATIENT["CONTACT"])
            NEW_CONTACT=input("ENTER NEW CONTACT NUMBER: ")
            PATIENT["CONTACT"]=NEW_CONTACT
            FOUND=True
            print("PATIENT DETAILS UPDATED SUCCESSFULLY!")
            break
        if FOUND==False:
            print("PATIENT NOT FOUND!")
UPDATE_PATIENT()



# In[ ]:


VIEW_ALL_PATIENTS()


# In[ ]:


with open("PATIENTS.txt","w") as file:
    for PATIENT in PATIENTS:
        file.write("PATIENT ID:"+ PATIENT["ID"]+"\n")
        file.write("PATIENT NAME:"+PATIENT["NAME"]+"\n")
        file.write("PATIENT AGE:"+PATIENT["AGE"]+"\n")
        file.write("PATIENT GENDER:"+PATIENT["GENDER"]+"\n")
        file.write("PATIENT CONTACT:"+PATIENT["CONTACT"]+"\n")
        file.write("PATIENT PROBLEM:"+PATIENT["PROBLEM"]+"\n")
    file.write("------------------\n")
print("PATIENT RECORD SAVED SUCCESFULLY!")


# In[16]:


while True:
    print("\n=======PATIENT MANAGEMENT SYSTEM=======")
    print("1. ADD PATIENT")
    print("2. VIEW ALL PATIENT")
    print("3. SEARCH PATIENT")
    print("4. UPDATE PATIENT")
    print("5. DELETE PATIENT")
    print("6. SAVE RECORDS")
    print("7. LOAD RECORDS")
    print("8. EXIT")

    choice=input("Enter your choice: ")
    if choice=="1":
        ADD_NEW_PATIENT()
    elif choice=="2":
        VIEW_ALL_PATIENTS()
    elif choice=="3":
        SEARCH_PATIENT()
    elif choice=="4":
        UPDATE_PATIENT()
    elif choice=="5":
        DELETE_PATIENT()
    elif choice=="6":
        SAVE_RECORDS()
    elif choice=="7":
        LOAD_RECORDS()
    elif choice=="8":
        print("THANKYOU YOU FOR USING OUR SYSTEM")
        break
    else:
        print("INVALID CHOICE.TRY AGAIN")



# In[11]:


def SAVE_RECORDS():
    with open("PATIENTS.txt","w")as file:
        for PATIENT in PATIENTS:
            file.write(f"PATIENT ID:{PATIENT["ID"]}\n")
            file.write(f"PATIENT NAME:{PATIENT["NAME"]}\n")
            file.write(f"PATIENT AGE:{PATIENT["AGE"]}\n")
            file.write(f"PATIENT GENDER:{PATIENT["GENDER"]}\n")
            file.write(f"PATIENT CONTACT:{PATIENT["CONTACT"]}\n")
            file.write(f"PATIENT PROBLEM:{PATIENT["PROBLEM"]}\n")
            file.write("-----------------------------------\n")
    print("PATIENT RECORD SAVED SUCCESSFULLY!")


# In[12]:


SAVE_RECORDS()


# In[14]:


def LOAD_RECORDS():
    global PATIENTS
    PATIENTS=[]
    try:
        with open("PATIENTS.txt","r") as file:
            record={}
            for line in file:
                line=line.strip()
                if ":" not  in line:
                    continue
                    key,seperator,value=line.partition(":")
                    key=key.strip()
                    value=value.strip()
                    if key=="PATIENT ID":
                        record["ID"]=value
                    if key=="PATIENT NAME":
                        record["NAME"]=value
                    if key=="PATIENT AGE":
                        record["AGE"]=value
                    if key=="PATIENT GENDER":
                        record["GENDER"]=value
                    if key=="PATIENT CONTACT":
                        record["CONTACT"]=value
                    if key=="PATIENT PROBLEM":
                        record["PROBLEM"]=value

                if record:
                    PATIENTS.append(record)
            print("PATIENT RECORDS LOADED SUCCESSFULLY!")

    except FileNotFoundError:
        print("NO SAVED RECORDS FOUND.")



# In[15]:


LOAD_RECORDS()


# In[ ]:


print("SEARCH_PATIENT" in globals())


# In[ ]:


print(type(SEARCH_PATIENT))
print(callable(SEARCH_PATIENT))


# In[ ]:


SEARCH_PATIENT()


# In[ ]:


test=input("ENTER ANY NUMBER: ")
print("you entered:",test)


# In[ ]:


def SEARCH_PATIENT():
    print("\n=====SEARCH PATIENT=====")
    SEARCH_ID=input("ENTER THE ID: ")
    FOUND=False
    for PATIENT in PATIENTS:
        if str(PATIENT["ID"])==SEARCH_ID:
            print("\nPATIENT FOUND!")
            print("PATIENT ID:",PATIENT["ID"])
            print("PATIENT NAME:",PATIENT["NAME"])
            print("AGE:",PATIENT["AGE"])
            print("GENDER:",PATIENT["GENDER"])
            print("CONTACT:",PATIENT["CONTACT"])
            print("PROBLEM:",PATIENT["PROBLEM"])
            FOUND=True
            break
        if FOUND==False:
            print("PATIENT NOT FOUND!")
SEARCH_PATIENT()


# In[ ]:


def TEST_SEARCH(SEARCH_ID):
    FOUND=False
    for PATIENT in PATIENTS:
        if str(PATIENT["ID"])==str(SEARCH_ID):
            print("PATIENT FOUND!")
            print(PATIENT)
            FOUND=True
            break
    if not FOUND:
        print("PATIENT NOT FOUND!")
TEST_SEARCH("101")


# In[ ]:


print(PATIENTS)


# In[ ]:


LOAD_RECORDS()


# In[ ]:


print(PATIENTS)


# In[ ]:


with open("PATIENTS.txt","r") as file:
    print(file.read())


# In[ ]:





# In[ ]:


def LOAD_RECORDS():
    global PATIENTS
    PATIENTS=[]
    try:
        with open("PATIENTS.txt","r") as file:
            record={}
            for line in file:
                line=line.strip()
                if ":" not  in line:
                    continue
                key,value=line.split(":",1)
                key=key.strip()
                value=value.strip()
                if key=="PATIENT ID": record["ID"]=value
                elif key=="PATIENT NAME":record["NAME"]=value
                elif key=="PATIENT AGE": record["AGE"]=value
                elif key=="PATIENT GENDER":record["GENDER"]=value
                elif key=="PATIENT CONTACT":record["CONTACT"]=value
                elif key=="PATIENT PROBLEM":record["PROBLEM"]=value

            if record:
                PATIENTS.append(record)
        print("RECORDS LOADED:",len(PATIENTS))

    except FileNotFoundError:
        print("PATIENTS FILE NOT FOUND!")

LOAD_RECORDS()



# In[ ]:


LOAD_RECORDS()
print(PATIENTS)


# In[ ]:


TEST_SEARCH("999")


# In[ ]:





# In[ ]:


def SEARCH_PATIENT():
    print("\n=====SEARCH PATIENT=====")
    SEARCH_ID=input("ENTER THE ID: ")
    FOUND=False
    for PATIENT in PATIENTS:
        if str(PATIENT["ID"])==SEARCH_ID:
            print("\nPATIENT FOUND!")
            print("PATIENT ID:",PATIENT["ID"])
            print("PATIENT NAME:",PATIENT["NAME"])
            print("AGE:",PATIENT["AGE"])
            print("GENDER:",PATIENT["GENDER"])
            print("CONTACT:",PATIENT["CONTACT"])
            print("PROBLEM:",PATIENT["PROBLEM"])
            FOUND=True
            break
        if FOUND==False:
            print("PATIENT NOT FOUND!")
SEARCH_PATIENT()


# In[ ]:


SAVE_RECORDS()


# In[ ]:


LOAD_RECORDS()


# In[ ]:


with open("PATIENTS.txt","r")as file:
    print(file.read())


# In[ ]:


print("NUMBER OF RECORDS:",len(PATIENTS))
print(PATIENTS)


# In[ ]:




