import networkx as nx
G = nx.DiGraph()
G.add_edges_from([
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'D'),
    ('C', 'D')
])
sim = nx.simrank_similarity(G)
for u in sim:
    for v in sim[u]:
        print(f"SimRank({u},{v}) = {sim[u][v]:.2f}")
