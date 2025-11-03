from vehiculo import Vehiculo

class Automovil(Vehiculo):
    def __init__(self, marca: str, modelo: str, precio_base: float, puertas: int):
        super().__init__(marca, modelo, precio_base)
        if puertas <= 0:
            raise ValueError("Las puertas deben ser mayor a 0")
        self._puertas = puertas

    def impuesto(self) -> float:
        impuesto = self.precio_base * 0.08
        if self._puertas == 5:
            impuesto -= self.precio_base * 0.01
        return impuesto

    def ficha(self) -> str:
        return (f"Auto: {self.marca_modelo} | {self._puertas} puertas | "
                f"Precio: ${self.precio_final():.2f} (Base: ${self.precio_base:.2f})")