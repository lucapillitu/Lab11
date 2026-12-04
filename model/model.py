from collections import deque

import networkx as nx
from database.dao import DAO



class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = None


    def stazioni_popolate(self):
        if self.stazioni is None:
            self.stazioni = DAO.get_stazioni()#dizionario contenente oggetti stazione


    def build_graph(self, year: int):
        self.G.clear()
        self.stazioni_popolate()
        tratte = DAO.get_tratte(year)#lista con tuple, nelle tuple id della tratta, unicamente se la tratta e attiva dopo year
        #print(tratte)

        for nodo in tratte:
            self.G.add_edge(self.stazioni[nodo[0]],self.stazioni[nodo[1]])



    def get_nodes(self):
        """
        Restituisce la lista di oggetti stazione presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)
        """

        #return self.get_reachable_bfs_tree(start)
        #return self.get_reachable_iterative(start)
        return self.get_reachable_recursive(start)


    def get_reachable_bfs_tree(self,start):
        albero = nx.bfs_tree(self.G,start)
        lista = list(albero.nodes)
        lista.remove(start)
        return lista


    def get_reachable_iterative(self,start):
        visited = set()
        to_visit = deque([start])

        while to_visit:
            node = to_visit.popleft()
            for neighbor in self.G.neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    to_visit.append(neighbor)
        visited.remove(start)
        return list(visited)


    def get_reachable_recursive(self,start):
        visited = set()
        self._dfs(start,visited)
        visited.remove(start)
        return list(visited)


    def _dfs(self,node,visited):
        visited.add(node)
        for neighbor in self.G.neighbors(node):
            if neighbor not in visited:
                self._dfs(neighbor,visited)



