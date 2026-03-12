from itertools import combinations
docs = {
    "D1": "data mining machine learning",
    "D2": "data mining machine applications",
    "D3": "deep neural networks",
    "D4": "data mining machine analysis"
}
sets = {d: set(text.split()) for d, text in docs.items()}
def jaccard(a, b):
    return len(a & b) / len(a | b)
print("similar document pairs:")
for d1, d2 in combinations(sets.keys(), 2):
    sim = jaccard(sets[d1], sets[d2])
    if sim >= 0.6:
        print(f"{d1} and {d2} -> similarity = {sim:.2f}")
