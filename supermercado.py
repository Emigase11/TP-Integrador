CAMPOS_REQUERIDOS = {'PRSUC', 'PRCOD', 'PRFEC', 'PRPROV', 'PRCANT', 'PRPRE'}


def parsear_fila(fila: list) -> dict:
    return {
        'PRSUC':  str(fila[0]).strip(),
        'PRCOD':  str(fila[1]).strip(),
        'PRFEC':  str(fila[2]).strip(),
        'PRPROV': str(fila[3]).strip(),
        'PRCANT': int(fila[4]),
        'PRPRE':  float(fila[5]),
    }


def validar_registro(reg: dict) -> bool:
    if not CAMPOS_REQUERIDOS.issubset(reg.keys()):
        return False
    if not isinstance(reg['PRCANT'], int):
        return False
    if not isinstance(reg['PRPRE'], (int, float)):
        return False
    if reg['PRCANT'] < 0:
        return False
    if reg['PRPRE'] < 0:
        return False
    return True


def importe_fila(reg: dict) -> float:
    return reg['PRCANT'] * reg['PRPRE']


def calcular_total(registros: list) -> float:
    return round(sum(importe_fila(r) for r in registros) * 2, 2)


def total_por_sucursal(registros: list) -> dict:
    totales = {}
    for r in registros:
        suc = r['PRSUC']
        totales[suc] = round(totales.get(suc, 0.0) + importe_fila(r), 2)
    return totales


def total_por_producto(registros: list) -> dict:
    totales = {}
    for r in registros:
        cod = r['PRCOD']
        totales[cod] = round(totales.get(cod, 0.0) + importe_fila(r), 2)
    return totales


def producto_mayor_compra(registros: list) -> tuple:
    if not registros:
        raise ValueError("Lista de registros vacía")
    totales = total_por_producto(registros)
    cod = max(totales, key=lambda k: totales[k])
    return (cod, totales[cod])


def producto_menor_compra(registros: list) -> tuple:
    if not registros:
        raise ValueError("Lista de registros vacía")
    totales = total_por_producto(registros)
    cod = min(totales, key=lambda k: totales[k])
    return (cod, totales[cod])


def filtrar_validos(registros: list) -> list:
    return [r for r in registros if validar_registro(r)]
