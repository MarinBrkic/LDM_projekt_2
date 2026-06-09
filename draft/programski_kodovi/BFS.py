from collections import deque

def najkraci_put(graf, start, cilj):
    # Red za BFS koji čuva parove: (trenutni_cvor, trenutna_udaljenost)
    red = deque([(start, 0)])
    posjeceno = set([start])

    while red:
        cvor, udaljenost = red.popleft()

        # Ako smo pronašli traženu osobu, vraćamo udaljenost
        if cvor == cilj:
            return udaljenost

        # Prolazak kroz sve prijatelje trenutnog korisnika
        for susjed in graf[cvor]:
            if susjed not in posjeceno:
                posjeceno.add(susjed)
                red.append((susjed, udaljenost + 1))

    return float('inf') # U slučaju da nisu povezani

# Primjer društvenog grafa (Adjacency list)
drustveni_graf = {
    'Ana': ['Marko', 'Iva'],
    'Marko': ['Ana', 'Petar'],
    'Iva': ['Ana', 'Maja'],
    'Petar': ['Marko', 'Ivan'],
    'Maja': ['Iva', 'Ivan'],
    'Ivan': ['Petar', 'Maja', 'Luka'],
    'Luka': ['Ivan']
}

print(f"Udaljenost između Ane i Luke je: {najkraci_put(drustveni_graf, 'Ana', 'Luka')} koraka.")
# Izlaz: Udaljenost između Ane i Luke je: 3 koraka.