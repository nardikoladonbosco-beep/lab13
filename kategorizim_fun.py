def notat_ne_fjale(n) -> str:
    if n < 0 or n > 10:
        return "Jashtë intervalit"
    elif n < 5:
        return "Dobët"
    elif n < 7:
        return "Mjaftueshëm"
    elif n < 9:
        return "Mire"
    else:
        return "Shkëlqyeshëm"

def eshte_abonuar(kodi: str) -> bool:
    return kodi.strip().upper() == "TIK12"

# Testim
while True:
    try:
        nota = float(input("Nota: "))
        print(notat_ne_fjale(nota))
        kodi = input("Kodi: ")
        print("Abonimi:", "Po" if eshte_abonuar(kodi) else "Jo")
    except ValueError:
        print("Shkruaj një numër të vlefshëm!")
