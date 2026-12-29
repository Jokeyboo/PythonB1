articl = input(" Article: ")
prix = float(input("Prix: "))
quantite = int(input("Quanqtité: "))
calcule = quantite * prix
if (quantite >= 3):
    remise = float(input("Remise: "))
    remise = calcule * remise/100
    total = calcule - remise
    print(total)
    print(remise)
    print(f'A payer: {total:.2f}')
else: print(f'{total}\nA payer: {calcule}')