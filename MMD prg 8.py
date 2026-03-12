import numpy as np
from scipy.spatial.distance import euclidean
n=int(input("enter number of data points: "))
f=int(input("enter number of features: "))
k=int(input("enter number of clusters: "))
data=[]
print("enter data points:")
for _ in range(n):
    data.append(list(map(float,input().split())))
clusters=[[p] for p in np.array(data)]
while len(clusters)>k:
    md=float('inf')
    a,b=0,1
    for i in range(len(clusters)):
        for j in range(i+1,len(clusters)):
            d=euclidean(np.mean(clusters[i],0),np.mean(clusters[j],0))
            if d<md:
                md=d
                a,b=i,j
    clusters[a]+=clusters[b]
    del clusters[b]
print("final clusters:")
for i,c in enumerate(clusters):
    print(f"cluster {i+1}: {c}")
