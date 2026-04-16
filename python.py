class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif

class Talaba:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

class Telefon:
    def __init__(self, model, narx):
        self.model = model
        self.narx = narx

class Shahar:
    def __init__(self, nomi, aholisi):
        self.nomi = nomi
        self.aholisi = aholisi

class Mashina:
    def __init__(self, marka, rang):
        self.marka = marka
        self.rang = rang


class Talaba2:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

class Kitob2:
    def __init__(self, nomi, muallif, sahifa_soni):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni

class Telefon2:
    def __init__(self, model, rang, narx):
        self.model = model
        self.rang = rang
        self.narx = narx

class Mashina2:
    def __init__(self, marka, rang, yili):
        self.marka = marka
        self.rang = rang
        self.yili = yili

class Xodim:
    def __init__(self, ism, lavozim, maosh):
        self.ism = ism
        self.lavozim = lavozim
        self.maosh = maosh



class Talaba3:
    def __init__(self, ism, yosh, kurs, fakultet):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs
        self.fakultet = fakultet

class Kitob3:
    def __init__(self, nomi, muallif, janr, narx):
        self.nomi = nomi
        self.muallif = muallif
        self.janr = janr
        self.narx = narx

class Telefon3:
    def __init__(self, model, rang, xotira, narx):
        self.model = model
        self.rang = rang
        self.xotira = xotira
        self.narx = narx

class Mashina3:
    def __init__(self, marka, rang, yili, narx):
        self.marka = marka
        self.rang = rang
        self.yili = yili
        self.narx = narx

class Xodim2:
    def __init__(self, ism, yosh, lavozim, maosh):
        self.ism = ism
        self.yosh = yosh
        self.lavozim = lavozim
        self.maosh = maosh



class Universitet:
    def __init__(self, nomi, shahar, talabalar_soni):
        self.nomi = nomi
        self.shahar = shahar
        self.talabalar_soni = talabalar_soni

class Film:
    def __init__(self, nomi, janr, davomiyligi, reyting):
        self.nomi = nomi
        self.janr = janr
        self.davomiyligi = davomiyligi
        self.reyting = reyting

class Dokon:
    def __init__(self, nomi, manzil, turi):
        self.nomi = nomi
        self.manzil = manzil
        self.turi = turi

class Hayvon:
    def __init__(self, nomi, turi, yoshi, rang):
        self.nomi = nomi
        self.turi = turi
        self.yoshi = yoshi
        self.rang = rang

class Kompyuter:
    def __init__(self, protsessor, operativ_xotira, disk, narx):
        self.protsessor = protsessor
        self.operativ_xotira = operativ_xotira
        self.disk = disk
        self.narx = narx
