from vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, marca: str, modelo: str, precio_base: float, cc: int):
        super().__init__(marca, modelo, precio_base)
        if cc <= 0:
            raise ValueError("El cilindraje debe ser mayor a 0")
        self._cc = cc

    def impuesto(self) -> float:
        if self._cc <= 250:
            return self.precio_base * 0.05
        else:
            return self.precio_base * 0.09

    def ficha(self) -> str:
        return (f"Moto: {self.marca_modelo} | {self._cc}cc | "
                f"Precio: ${self.precio_final():.2f} (Base: ${self.precio_base:.2f})")