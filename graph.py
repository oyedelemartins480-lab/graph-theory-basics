"""Degrees, paths, connectivity and cycles in undirected graphs."""
from collections import defaultdict, deque


class Graph:
    def __init__(self, edges):
        self.adj = defaultdict(set)
        for a, b in edges:
            self.adj[a].add(b)
            self.adj[b].add(a)

    def degrees(self):
        return {v: len(n) for v, n in sorted(self.adj.items())}

    def shortest_path(self, start, goal):
        queue, seen = deque([[start]]), {start}
        while queue:
            path = queue.popleft()
            if path[-1] == goal:
                return path
            for nxt in sorted(self.adj[path[-1]] - seen):
                seen.add(nxt)
                queue.append(path + [nxt])
        return None

    def components(self):
        seen, groups = set(), []
        for v in list(self.adj):
            if v in seen:
                continue
            stack, group = [v], set()
            while stack:
                u = stack.pop()
                if u not in group:
                    group.add(u)
                    stack.extend(self.adj[u] - group)
            seen |= group
            groups.append(group)
        return groups

    def has_cycle(self):
        edges = sum(len(n) for n in self.adj.values()) // 2
        return edges > len(self.adj) - len(self.components())


if __name__ == "__main__":
    g = Graph([("A", "B"), ("B", "C"), ("C", "A"), ("D", "E")])
    print("degrees:", g.degrees())
    print("path A to C:", g.shortest_path("A", "C"))
    print("components:", len(g.components()))
    print("has cycle:", g.has_cycle())
