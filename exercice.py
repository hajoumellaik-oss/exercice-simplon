# Part1 : nombre de lumières allumées (on/off)

# Création de la grille 1000x1000, toutes éteintes
gri = [[0 for _ in range(1000)] for _ in range(1000)]

# Instructions données
instructions = [
    ("turn on", 887, 9, 959, 629),
    ("turn on", 454, 398, 844, 448),
    ("turn off", 539, 243, 559, 965),
    ("turn off", 370, 819, 676, 868),
    ("turn off", 145, 40, 370, 997),
    ("turn off", 301, 3, 808, 453),
    ("turn on", 351, 678, 951, 908),
    ("toggle", 720, 196, 897, 994),
    ("toggle", 831, 394, 904, 860)
]

# Appliquer les instructions
for instr in instructions:
    action, x1, y1, x2, y2 = instr
    for i in range(x1, x2+1):
        for j in range(y1, y2+1):
            if action == "turn on":
                gri[i][j] = 1
            elif action == "turn off":
                gri[i][j] = 0
            elif action == "toggle":
                gri[i][j] = 1 - gri[i][j]

# Compter le nombre de lumières allumées
total_on = sum(sum(row) for row in gri)
print("Partie 1 - Lumières allumées :", total_on)


# Part2 : luminosité totale

# Nouvelle grille pour la luminosité
brightness = [[0 for _ in range(1000)] for _ in range(1000)]

# Appliquer les instructions avec luminosité
for instr in instructions:
    action, x1, y1, x2, y2 = instr
    for i in range(x1, x2+1):
        for j in range(y1, y2+1):
            if action == "turn on":
                brightness[i][j] += 1
            elif action == "turn off":
                brightness[i][j] = max(0, brightness[i][j] - 1)
            elif action == "toggle":
                brightness[i][j] += 2

# Calculer la luminosité totale
total_brightness = sum(sum(row) for row in brightness)
print("Partie 2 - Luminosité totale :", total_brightness
