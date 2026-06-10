# TP Integrador CI/CD — Supermercado

Proyecto de Arquitectura I. Pipeline CI/CD con GitHub Actions sobre un sistema
de procesamiento de compras de supermercado.

## Reglas de atribución (OBLIGATORIO)

No incluir Co-Authored-By, "Generated with Claude Code" ni el emoji en commits ni PRs.
Todos los commits y PRs deben figurar únicamente a nombre del usuario (emigase).

## Estructura

- `supermercado.py` — funciones puras de lógica de negocio
- `main.py` — entrada/salida: lee CSV, llama funciones, imprime reporte
- `test_supermercado.py` — tests con pytest
- `COMPRAS_supermercado.csv` — datos de ejemplo
- `requirements.txt` — dependencias
- `.github/workflows/ci.yml` — pipeline de CI

## Columnas del CSV

PRSUC | PRCOD | PRFEC | PRPROV | PRCANT | PRPRE
