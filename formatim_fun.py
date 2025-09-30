def format_lek(vlera: float) -> str:
    return f"{vlera:,.2f} Lek"

# Testim
while True:
    try:
        shuma = float(input("Shuma: "))
        print(format_lek(shuma))
    except ValueError:
        print("Shkruaj një shumë të vlefshme!")
