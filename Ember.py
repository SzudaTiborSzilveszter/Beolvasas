class Ember:
    def __init__(self,nev:str,szul:str,nem:str):
        self.nev=nev
        self.szul=szul
        if nem=="0":
            self.nem=True
        else:
            self.nem=False

    def __str__(self):
        text=""
        if self.nem:
            txt= f"{self.nev}, Férfi, {self.szul}"
        else:
            txt= f"{self.nev}, Nő, {self.szul}"
        return txt