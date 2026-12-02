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

        for nodo in tratte:
            self.G.add_edge(self.stazioni[nodo[0]],self.stazioni[nodo[1]])





        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO

    def get_nodes(self):
        """
        Restituisce la lista di oggetti stazione presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO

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

        return a
        """

        # TODO
