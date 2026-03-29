#!/usr/bin/env python3
"""scc - Strongly connected components (Tarjan's and Kosaraju's)."""
import sys

class DiGraph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.radj = [[] for _ in range(n)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.radj[v].append(u)

    def tarjan(self):
        index_counter = [0]
        stack = []
        on_stack = [False]*self.n
        index = [-1]*self.n
        lowlink = [-1]*self.n
        sccs = []
        def strongconnect(v):
            index[v] = lowlink[v] = index_counter[0]
            index_counter[0] += 1
            stack.append(v)
            on_stack[v] = True
            for w in self.adj[v]:
                if index[w] == -1:
                    strongconnect(w)
                    lowlink[v] = min(lowlink[v], lowlink[w])
                elif on_stack[w]:
                    lowlink[v] = min(lowlink[v], index[w])
            if lowlink[v] == index[v]:
                component = []
                while True:
                    w = stack.pop()
                    on_stack[w] = False
                    component.append(w)
                    if w == v:
                        break
                sccs.append(sorted(component))
        for v in range(self.n):
            if index[v] == -1:
                strongconnect(v)
        return sccs

    def kosaraju(self):
        visited = [False]*self.n
        order = []
        def dfs1(v):
            visited[v] = True
            for w in self.adj[v]:
                if not visited[w]:
                    dfs1(w)
            order.append(v)
        for v in range(self.n):
            if not visited[v]:
                dfs1(v)
        visited = [False]*self.n
        sccs = []
        def dfs2(v, comp):
            visited[v] = True
            comp.append(v)
            for w in self.radj[v]:
                if not visited[w]:
                    dfs2(w, comp)
        for v in reversed(order):
            if not visited[v]:
                comp = []
                dfs2(v, comp)
                sccs.append(sorted(comp))
        return sccs

def test():
    g = DiGraph(8)
    edges = [(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3),(4,6),(6,7)]
    for u,v in edges:
        g.add_edge(u,v)
    t_sccs = sorted(sorted(c) for c in g.tarjan())
    k_sccs = sorted(sorted(c) for c in g.kosaraju())
    assert t_sccs == k_sccs
    assert [0,1,2] in t_sccs
    assert [3,4,5] in t_sccs
    assert [6] in t_sccs
    assert [7] in t_sccs
    g2 = DiGraph(1)
    assert g2.tarjan() == [[0]]
    g3 = DiGraph(3)
    g3.add_edge(0,1); g3.add_edge(1,2)
    sccs = sorted(g3.tarjan())
    assert len(sccs) == 3
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("scc: Strongly connected components. Use --test")
