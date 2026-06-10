# TP Integrador — CI/CD con GitHub Actions

[![CI](https://github.com/Emigase11/TP-Integrador/actions/workflows/ci.yml/badge.svg)](https://github.com/Emigase11/TP-Integrador/actions/workflows/ci.yml)

Procesamiento de compras de supermercado con pipeline de integración continua.

## Estructura de archivos

```
.
├── supermercado.py           # Funciones puras de lógica de negocio
├── main.py                   # Entrada/salida: lee CSV e imprime reporte
├── test_supermercado.py      # Suite de tests con pytest
├── COMPRAS_supermercado.csv  # Datos de ejemplo
├── requirements.txt          # Dependencias Python
└── .github/
    └── workflows/
        └── ci.yml            # Pipeline de GitHub Actions
```

## Columnas del CSV

| Campo  | Tipo  | Descripción             |
|--------|-------|-------------------------|
| PRSUC  | str   | Código de sucursal      |
| PRCOD  | str   | Código de producto      |
| PRFEC  | str   | Fecha (YYYY-MM-DD)      |
| PRPROV | str   | Código de proveedor     |
| PRCANT | int   | Cantidad comprada       |
| PRPRE  | float | Precio unitario         |

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecutar el reporte

```bash
# Con el CSV por defecto (COMPRAS_supermercado.csv en el directorio actual)
python main.py

# Con ruta personalizada
python main.py ruta/al/archivo.csv
```

## Ejecutar los tests

```bash
pytest -v
```

## CI/CD

El pipeline de CI se define en `.github/workflows/ci.yml` y se dispara
automáticamente en cada `push` y `pull_request` contra la rama `main`.

### Pasos del pipeline

1. **Checkout** del código (`actions/checkout@v4`)
2. **Setup Python 3.11** (`actions/setup-python@v5`)
3. **Instalación de dependencias** (`pip install -r requirements.txt`)
4. **Ejecución de tests** (`pytest -v`)

### Protección de rama `main`

- Se requiere Pull Request para mergear a `main`.
- El merge queda bloqueado si el job `tests` de la pipeline falla.
- Cualquier PR con tests en rojo no puede integrarse.

### PRs de error (demostración)

- `bug/test-fallido`: introduce un error en la lógica que rompe un test.
  La pipeline falla en pytest e impide el merge.
- `bug/pipeline-rota`: introduce un error que impide que la pipeline
  llegue a ejecutar los tests (e.g. paquete inexistente). La pipeline
  falla antes de pytest e impide el merge.
