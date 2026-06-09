import numpy as np

A = np.array([
    [0, 1, 1, 0],
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0]
])

out_degrees = np.sum(A, axis=1)

in_degrees = np.sum(A, axis=0)

influence_scores = in_degrees - out_degrees

print(f"{'Korisnik':<10}{'In-degree':<12}{'Out-degree':<12}{'Utjecaj (U)':<12}")
print("-" * 46)
for i in range(len(A)):
    print(f"{i:<10}{in_degrees[i]:<12}{out_degrees[i]:<12}{influence_scores[i]:<12}")