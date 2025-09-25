vybaveni = []
zakaznici = []

def pridej():
    nazev = input("Název: ")
    kategorie = input("Kategorie: ")
    cena = input("Cena: ")
    vybaveni.append([nazev, kategorie, cena, True, 0])

def vypis():
    for i in range(len(vybaveni)):
        v = vybaveni[i]
        print(f"{i+1} {v[0]} - {v[1]} - {v[2]} \"Kč\" - {"Dostupné" if v[3] else "Půjčeno"}")

def registruj():
    jmeno = input("Jméno: ")
    prijmeni = input("Příjmení: ")
    zakaznici.append([jmeno, prijmeni, []])

def vypis_zakaznika():
    for i in range(len(zakaznici)):
        z = zakaznici[i]
        print(i+1, z[0], z[1], "Půjčeno: ", len(z[2]))

def pujcit():
    z = int(input("ID zákazníka: "))
    v = int(input("ID vybavení: "))
    if vybaveni[v][3]:
        vybaveni[v][3] = False
        vybaveni[v][4] += 1
        zakaznici[z][2].append(v)
        print("Půjčeno za", vybaveni[v][2], "Kč/den")
    else:
        print("Není dostupné")

def vratit():
    z = int(input("ID zákazníka: "))
    v = int(input("ID vybavení: "))
    zakaznici[z][2].remove(v)
    vybaveni[v][3] = True
    print("Vráceno")

def statistika():
    print(f"Položek: {len(vybaveni)}")
    print(f"Dostupných: {sum(1 for v in vybaveni if v[3])}")
    print(f"Zákazníci: {len(zakaznici)}")

while True:
    print("\n1 Přidat vybavení\n2 Výpis vybavení\n3 Registrovat zákazníka\n4 Výpis zákazníka\n5 Půjčit vybavení\n6 Vrátit vybavení\n7 Statistika\n0 Konec")
    v = input("Volba: ")
    if v == "1":
        pridej()
    elif v == "2":
        vypis()
    elif v == "3":
        registruj()
    elif v == "4":
        vypis_zakaznika()
    elif v == "5":
        pujcit()
    elif v == "6":
        vratit()
    elif v == "7":
        statistika()
    elif v == "0":
        break
    else:
        print("Neplatná volba")




