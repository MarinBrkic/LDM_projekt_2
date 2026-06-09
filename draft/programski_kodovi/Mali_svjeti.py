import networkx as nx

# Generiranje mreže koristeći Watts-Strogatz model "malog svijeta"
# Parametri: 1000 čvorova, svaki povezan s 10 najbližih, 10% šanse za nasumičnu "udaljenu" vezu
G = nx.watts_strogatz_graph(n=1000, k=10, p=0.1)

# Računanje matematičkih mjera
prosjecna_udaljenost = nx.average_shortest_path_length(G)
dijametar = nx.diameter(G)

print(f"Prosječna udaljenost (L): {prosjecna_udaljenost:.2f}")
print(f"Dijametar grafa (D): {dijametar}")
# Iako ima 1000 čvorova, L će biti oko 3.2, a D oko 5!