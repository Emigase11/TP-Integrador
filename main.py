import csv
import sys

from supermercado import (
    filtrar_validos,
    parsear_fila,
    producto_mayor_compra,
    producto_menor_compra,
    total_por_sucursal,
)


def leer_csv(ruta: str) -> list:
    registros = []
    with open(ruta, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # encabezado
        for fila in reader:
            try:
                registros.append(parsear_fila(fila))
            except (ValueError, IndexError):
                pass
    return registros


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else 'COMPRAS_supermercado.csv'
    registros = leer_csv(ruta)
    validos = filtrar_validos(registros)

    totales_suc = total_por_sucursal(validos)

    print("=" * 50)
    print("REPORTE DE COMPRAS POR SUCURSAL")
    print("=" * 50)

    for suc in sorted(totales_suc):
        regs_suc = [r for r in validos if r['PRSUC'] == suc]
        total = totales_suc[suc]
        mayor_cod, mayor_imp = producto_mayor_compra(regs_suc)
        menor_cod, menor_imp = producto_menor_compra(regs_suc)

        print(f"\nSucursal: {suc}")
        print(f"  Total compras:       $ {total:.2f}")
        print(f"  Mayor compra:        {mayor_cod}  ($ {mayor_imp:.2f})")
        print(f"  Menor compra:        {menor_cod}  ($ {menor_imp:.2f})")

    print("\n" + "=" * 50)


if __name__ == '__main__':
    main()
