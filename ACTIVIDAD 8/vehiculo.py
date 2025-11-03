from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, marca: str, modelo: str, precio_base: float):
        self._marca = marca
        self._modelo = modelo
        if precio_base <= 0:
            raise ValueError("El precio base debe ser mayor a 0")
        self._precio_base = precio_base

    @property
    def marca(self):
        return self._marca

    @property
    def modelo(self):
        return self._modelo

    @property
    def marca_modelo(self):
        return f"{self._marca} {self._modelo}"

    @property
    def precio_base(self):
        return self._precio_base

    @abstractmethod
    def impuesto(self) -> float:
        pass

    def precio_final(self) -> float:
        return self._precio_base + self.impuesto()

    @abstractmethod
    def ficha(self) -> str:
        pass

    def __str__(self):
        return self.ficha()