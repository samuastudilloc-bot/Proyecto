from automovil import Automovil
from moto import Moto

def main():
    inventario = [
        Automovil("Kia", "Stonic", 20000000, 5),
        Automovil("Renault", "Symbol", 18000000, 4),
        Moto("Victory", "Venom03", 5000000, 321),
        Moto("Yamaha", "MT15", 3000000, 125)
    ]

    total = 0
    for vehiculo in inventario:
        print(vehiculo)
        total += vehiculo.precio_final()

    print(f"\nTotal del inventario: ${total:.2f}")

if __name__ == "__main__":
    main()