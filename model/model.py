from copy import deepcopy

import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._nodes = None
        self._edges = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self._nodes = DAO.get_stazioni()
        self._edges = DAO.get_tratte(year)
        self.G.add_nodes_from(self._nodes)
        self.G.add_edges_from(self._edges)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        nodi = []
        for key in self._nodes:
            if sum(1 for n in self.G.neighbors(self._nodes[key].id)) > 0:
                nodi.append(self._nodes[key])
        return nodi

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return sum(1 for n in self.G.neighbors(node.id))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        Componente connessa: sottografo dove i nodi sono collegati tra loro, 2 componenti connesse non hanno alcune edge tra loro
        NOTA: non so perchè ma se provo
        componenti = list(nx.connected_components(self.G))
        for componente in componenti:
            if len(componente) == 1:
                risultato.remove(componente)
        non rimuove tutti i componenti isolati ma solo alcuni
        """
        risultato = []
        componenti = list(nx.connected_components(self.G))
        for componente in componenti:
            if len(componente) != 1:
                risultato.append(componente)
        return len(risultato)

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
        a = []
        if sum(1 for n in self.G.neighbors(start.id)) > 0:
            lista = list(nx.bfs_tree(self.G, start.id))
            lista.remove(start.id)
            for i in lista:
                a.append(f"{self._nodes[i]}")

        b=[]
        self.trovaraggiungibili_ricorsione(start.id, b)
        b.remove(start.id)
        print(b)

        return a

    def trovaraggiungibili_ricorsione(self, start, b):

        vicini = self.G.neighbors(start)
        lista= []
        for elemento in vicini:
            lista.append(elemento)

        if all(lista) in b:
            return

        for vicino in lista:
            if vicino not in b:
                b.append(vicino)
            self.trovaraggiungibili_ricorsione(vicino, b)