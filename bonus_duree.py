duree = int(input("Durée en secondes: "))
heures = duree // 3600
minutes = duree % 3600
m = minutes // 60
secondes = duree % 120
print (f'{heures} h {m:02d} min {secondes:02d} s')