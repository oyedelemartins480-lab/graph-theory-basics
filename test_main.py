from graph import Graph


def test_graph():
    g = Graph([(1, 2), (2, 3)])
    assert g.shortest_path(1, 3) == [1, 2, 3]
    assert not g.has_cycle() and len(g.components()) == 1
    assert Graph([(1, 2), (2, 3), (3, 1)]).has_cycle()
