import networkx as nx

# 1. Inicijalizacija neusmjerenog grafa (Facebook model)
G = nx.Graph()

# 2. Dodavanje korisnika (Vrhovi) i njihovih prijateljstava (Bridovi)
# Ana i Marko su prijatelji, Marko i Ivan su prijatelji.
# Ana i Ivan NISU izravni prijatelji (prekinuta tranzitivna veza).
G.add_edges_from([("Ana", "Marko"), ("Marko", "Ivan"), ("Marko", "Petra")])

print("--- SUSTAV ZA PREPORUKU PRIJATELJA (LOGIKA TRANZITIVNOSTI) ---")

def preporuci_prijatelje(graf, korisnik):
    preporuke = set()
    # Tražimo sve izravne prijatelje korisnika (osoba B)
    izravni_prijatelji = set(graf.neighbors(korisnik))
    
    # Za svakog izravnog prijatelja, tražimo njegove prijatelje (osoba C)
    for prijatelj in izravni_prijatelji:
        prijatelji_prijatelja = set(graf.neighbors(prijatelj))
        
        # Ako osoba C nije sam korisnik i nije već njegov izravni prijatelj
        for kandidat in prijatelji_prijatelja:
            if kandidat != korisnik and kandidat not in izravni_prijatelji:
                preporuke.add(kandidat) # Algoritam preporučuje zatvaranje trokuta
                
    return preporuke

# Pokretanje algoritma za korisnicu "Ana"
ciljni_korisnik = "Ana"
nove_preporuke = preporuci_prijatelje(G, ciljni_korisnik)

print(f"\nIzravni prijatelji korisnika {ciljni_korisnik}: {list(G.neighbors(ciljni_korisnik))}")
print(f"Osobe koje {ciljni_korisnik} možda poznaje (Preporuke): {list(nove_preporuke)}")
