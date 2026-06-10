import pytest

from supermercado import (
    calcular_total,
    filtrar_validos,
    importe_fila,
    parsear_fila,
    producto_mayor_compra,
    producto_menor_compra,
    total_por_producto,
    total_por_sucursal,
    validar_registro,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def registros_basicos():
    return [
        {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15', 'PRPROV': 'PROV1', 'PRCANT': 10, 'PRPRE': 100.50},
        {'PRSUC': 'SUC01', 'PRCOD': 'P200', 'PRFEC': '2024-01-16', 'PRPROV': 'PROV2', 'PRCANT': 5,  'PRPRE': 200.00},
        {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-17', 'PRPROV': 'PROV1', 'PRCANT': 3,  'PRPRE': 100.50},
    ]


@pytest.fixture
def registros_multisuc():
    return [
        {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15', 'PRPROV': 'PROV1', 'PRCANT': 10, 'PRPRE': 100.50},
        {'PRSUC': 'SUC01', 'PRCOD': 'P200', 'PRFEC': '2024-01-16', 'PRPROV': 'PROV2', 'PRCANT': 5,  'PRPRE': 200.00},
        {'PRSUC': 'SUC02', 'PRCOD': 'P300', 'PRFEC': '2024-01-15', 'PRPROV': 'PROV3', 'PRCANT': 20, 'PRPRE': 50.00},
        {'PRSUC': 'SUC02', 'PRCOD': 'P400', 'PRFEC': '2024-01-17', 'PRPROV': 'PROV4', 'PRCANT': 2,  'PRPRE': 500.00},
    ]


# ---------------------------------------------------------------------------
# parsear_fila
# ---------------------------------------------------------------------------

def test_parsear_fila_tipos_correctos():
    fila = ['SUC01', 'P100', '2024-01-15', 'PROV1', '10', '100.50']
    reg = parsear_fila(fila)
    assert reg['PRSUC'] == 'SUC01'
    assert reg['PRCOD'] == 'P100'
    assert isinstance(reg['PRCANT'], int)
    assert isinstance(reg['PRPRE'], float)
    assert reg['PRCANT'] == 10
    assert reg['PRPRE'] == 100.50


def test_parsear_fila_raises_con_valor_no_numerico():
    fila = ['SUC01', 'P100', '2024-01-15', 'PROV1', 'ABC', '100.50']
    with pytest.raises(ValueError):
        parsear_fila(fila)


# ---------------------------------------------------------------------------
# validar_registro
# ---------------------------------------------------------------------------

def test_validar_registro_valido():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15',
           'PRPROV': 'PROV1', 'PRCANT': 10, 'PRPRE': 100.50}
    assert validar_registro(reg) is True


def test_validar_registro_campo_faltante():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRCANT': 10, 'PRPRE': 100.50}
    assert validar_registro(reg) is False


def test_validar_registro_prcant_negativo():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15',
           'PRPROV': 'PROV1', 'PRCANT': -5, 'PRPRE': 100.50}
    assert validar_registro(reg) is False


def test_validar_registro_prpre_negativo():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15',
           'PRPROV': 'PROV1', 'PRCANT': 5, 'PRPRE': -100.50}
    assert validar_registro(reg) is False


def test_validar_registro_tipo_invalido_prcant():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15',
           'PRPROV': 'PROV1', 'PRCANT': 'diez', 'PRPRE': 100.50}
    assert validar_registro(reg) is False


# ---------------------------------------------------------------------------
# importe_fila
# ---------------------------------------------------------------------------

def test_importe_fila():
    reg = {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15',
           'PRPROV': 'PROV1', 'PRCANT': 10, 'PRPRE': 100.50}
    assert importe_fila(reg) == pytest.approx(1005.0)


# ---------------------------------------------------------------------------
# calcular_total
# ---------------------------------------------------------------------------

def test_calcular_total_correcto(registros_basicos):
    # P100: 10*100.50 + 3*100.50 = 1005 + 301.50 = 1306.50
    # P200: 5*200 = 1000
    # Total = 2306.50
    assert calcular_total(registros_basicos) == pytest.approx(2306.50)


def test_calcular_total_lista_vacia():
    assert calcular_total([]) == 0.0


# ---------------------------------------------------------------------------
# total_por_sucursal
# ---------------------------------------------------------------------------

def test_total_por_sucursal(registros_multisuc):
    totales = total_por_sucursal(registros_multisuc)
    assert 'SUC01' in totales
    assert 'SUC02' in totales
    assert totales['SUC01'] == pytest.approx(10 * 100.50 + 5 * 200.00)
    assert totales['SUC02'] == pytest.approx(20 * 50.00 + 2 * 500.00)


def test_total_por_sucursal_lista_vacia():
    assert total_por_sucursal([]) == {}


# ---------------------------------------------------------------------------
# total_por_producto
# ---------------------------------------------------------------------------

def test_total_por_producto(registros_basicos):
    totales = total_por_producto(registros_basicos)
    # P100 aparece dos veces: 10*100.50 + 3*100.50 = 1306.50
    assert totales['P100'] == pytest.approx(1306.50)
    assert totales['P200'] == pytest.approx(1000.00)


# ---------------------------------------------------------------------------
# producto_mayor_compra
# ---------------------------------------------------------------------------

def test_producto_mayor_compra(registros_basicos):
    cod, imp = producto_mayor_compra(registros_basicos)
    assert cod == 'P100'
    assert imp == pytest.approx(1306.50)


def test_producto_mayor_compra_lista_vacia():
    with pytest.raises(ValueError):
        producto_mayor_compra([])


# ---------------------------------------------------------------------------
# producto_menor_compra
# ---------------------------------------------------------------------------

def test_producto_menor_compra(registros_basicos):
    # P300 no existe en registros_basicos, P200=1000, P100=1306.50
    # El menor es P200 con 1000
    cod, imp = producto_menor_compra(registros_basicos)
    assert cod == 'P200'
    assert imp == pytest.approx(1000.00)


def test_producto_menor_compra_lista_vacia():
    with pytest.raises(ValueError):
        producto_menor_compra([])


# ---------------------------------------------------------------------------
# filtrar_validos
# ---------------------------------------------------------------------------

def test_filtrar_validos_descarta_invalidos():
    registros = [
        {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRFEC': '2024-01-15', 'PRPROV': 'PROV1', 'PRCANT': 10, 'PRPRE': 100.50},
        {'PRSUC': 'SUC01', 'PRCOD': 'P200', 'PRFEC': '2024-01-16', 'PRPROV': 'PROV2', 'PRCANT': -1, 'PRPRE': 200.00},
        {'PRSUC': 'SUC01', 'PRCOD': 'P300', 'PRFEC': '2024-01-17', 'PRPROV': 'PROV3', 'PRCANT': 5,  'PRPRE': -50.00},
        {'PRSUC': 'SUC01', 'PRCOD': 'P400', 'PRFEC': '2024-01-18', 'PRPROV': 'PROV4', 'PRCANT': 3,  'PRPRE': 75.00},
    ]
    validos = filtrar_validos(registros)
    assert len(validos) == 2
    codigos = {r['PRCOD'] for r in validos}
    assert codigos == {'P100', 'P400'}


def test_filtrar_validos_campo_faltante():
    registros = [
        {'PRSUC': 'SUC01', 'PRCOD': 'P100', 'PRCANT': 10, 'PRPRE': 100.50},  # sin PRFEC ni PRPROV
        {'PRSUC': 'SUC01', 'PRCOD': 'P200', 'PRFEC': '2024-01-16', 'PRPROV': 'PROV2', 'PRCANT': 5, 'PRPRE': 200.00},
    ]
    validos = filtrar_validos(registros)
    assert len(validos) == 1
    assert validos[0]['PRCOD'] == 'P200'


def test_filtrar_validos_lista_vacia():
    assert filtrar_validos([]) == []
