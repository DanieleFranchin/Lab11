from dataclasses import dataclass
import datetime

@dataclass
class Tratta:
    id1: int
    id2: int
    distanza: float
    tipo: str
    durata: datetime.time
    anno: int

    def __str__(self):
        return f"{self.id1} - {self.id2}: {self.tipo}"

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id