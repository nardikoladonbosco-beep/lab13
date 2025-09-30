def tarifa_energji(kwh: int) -> int:
    if kwh < 0:
        return -1
    taksa_fikse = 120
    if kwh <= 100:
        total = kwh * 8
    elif kwh <= 300:
        total = kwh * 12
    else:
        total = kwh * 15
    return total + taksa_fikse

# Testim
while True:
    try:
        kwh = int(input("kWh: "))
        rezultati = tarifa_energji(kwh)
        if rezultati == -1:
            print("E pavlefshme")
        else:
            print("Totali:", rezultati)
    except ValueError:
        print("Shkruaj një numër të plotë!")
