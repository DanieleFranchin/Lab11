from dataclasses import dataclass

@dataclass
class Stazione:
    id: int
    nome: str
    località: str
    altitudine: int
    binari: int
    attività: int

    def __str__(self):
        return f"[{self.id}]{self.nome}({self.località})"

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __hash__(self):
        return hash(self.id)
