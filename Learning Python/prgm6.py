from sys import maxsize
from iter tools import permutations
v=4
def travelling sales man problem
(graphs);
vertex=[]
for i in range(v);
if i!=5;
vertex.append(i)
min_path=maxsize
next_permutation=permutations (vertex)
for i in next_permutation;
current_pathweight=0
k=s
for j in i;
current_pathweight=graph[k][j]
k=j
current_pathweight+graph
[k][s]
min_path = min(min_path,current_pathweight)
return min_path
if_name_=="_main_";
graph([0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0])
s=0
print(travelling salesman problem(graph.s))
