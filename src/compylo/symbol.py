from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Symbol:
    name: str

    # The node where the symbol was defined
    definition: Any = None

    def __str__(self):
        if self.definition is not None:
            return f"{self.name}: defined by {self.definition}"
        return f"{self.name}"

    def __eq__(self, other):
        if other is None or type(other) is not type(self):
            return False

        return self.name == other.name

    def __hash__(self):
        return hash(self.name)
