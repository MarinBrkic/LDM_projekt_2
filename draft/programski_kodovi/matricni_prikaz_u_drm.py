korisnici = ["Ana", "Marko", "Petra", "Ivan"]

bridovi = [
    ("Ana", "Marko"),  # Ana prati Marka
    ("Ana", "Petra"),  # Ana prati Petru
    ("Marko", "Petra"), # Marko prati Petru
    ("Petra", "Ivan")  # Petra prati Ivana
]

n = len(korisnici)
A_matrica = [[0 for _ in range(n)] for _ in range(n)]

for izvor, ponor in bridovi:
    indeks_izvora = korisnici.index(izvor)
    indeks_ponora = korisnici.index(ponor)
    A_matrica[indeks_izvora][indeks_ponora] = 1

print("--- 4. MATRIČNI PRIKAZ DRUŠTVENIH MREŽA ---")
print(f"\nKorisnici (Redovi i stupci matrice): {korisnici}\n")

print("Matrica susjedstva (A):")
for red in A_matrica:
    print(red)

broj_veza = sum(sum(red) for red in A_matrica)
print(f"\nUkupan broj jedinica u matrici iznosi {broj_veza}, sto odgovara ukupnom broju veza u mrezi.")