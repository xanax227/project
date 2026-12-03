from operator import itemgetter

buildings = {
    'Burj Khalifa': 828,
    'Shanghai Tower': 632,
    'Abraj Al Bait': 601,
}

print(sorted(buildings.items(), key=itemgetter(1), reverse=True))
print(sorted(buildings.items(), key=itemgetter(1)))
print(sorted(buildings.items(), key=itemgetter(0)))
print(sorted(buildings.items(), key=itemgetter(0), reverse=True))