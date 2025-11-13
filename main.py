from Ember import Ember

ember_lista=[]

def filebeolvasas():
    f = open("adat.txt","r",encoding="UTF-8")
    f.readline()
    szoveg_lista= f.readlines()
    print(szoveg_lista)
    print(type(szoveg_lista))
    f.close()
    i=0
    while i < len(szoveg_lista):
        sor=szoveg_lista[i].strip().split(";")
        """print(type(sor),sor)"""
        ember=Ember(sor[0],sor[1],sor[2])
        ember_lista.append(ember)
        i+=1

def ferfiak_szama():
    db=0
    i=0
    while i<len(ember_lista):
        print(ember_lista[i])
        if ember_lista[i].nem:
            db+=1
        i+=1
    return db

filebeolvasas()
print("A férfiak száma: ",ferfiak_szama())


