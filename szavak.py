# Adattároló lista
szavak = []

# Beolvasás
beolvasas = open('szavak.txt', encoding='utf8')
for szo in beolvasas:
    szo = szo.strip()
    szavak.append(szo)

print(szavak)

#02 Hány szót tartalmaz a lista
print(f'A lista {len(szavak)} szót tartalmaz.')


#03 Első és az utolsó szó a listából
print(f'A lista első szava: {szavak[0]} , a lista utolsó szava: {szavak[-1]} ')



# 04
legalabb2A = []

for szo in szavak:
    dba = 0
    for i in range(len(szo)):
        if szo[i]=='a':
            dba +=1
    if dba > 1:
        legalabb2A.append(szo)

print(legalabb2A)