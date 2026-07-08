# MapReduce - Detección de Accesos Fuera del Horario Laboral

## Descripción

Sistema MapReduce implementado en Python puro (sin Hadoop) que analiza logs de acceso al sistema y detecta usuarios que accedieron fuera del horario laboral (antes de las 08:00 o después de las 18:00).

## Arquitectura

```
┌─────────────────────────────────────────────────────────┐
│                    master-split                          │
│         Divide dataset/logs.txt en 4 fragmentos         │
└────────────┬──────────┬──────────┬──────────┬───────────┘
             │          │          │          │
      ┌──────▼──┐ ┌─────▼───┐ ┌───▼─────┐ ┌─▼────────┐
      │ mapper1 │ │ mapper2 │ │ mapper3 │ │ mapper4  │
      │ split_00│ │ split_01│ │ split_02│ │ split_03 │
      └──────┬──┘ └─────┬───┘ └───┬─────┘ └─┬────────┘
             │          │          │          │
             └──────────┴────┬─────┴──────────┘
                             │
                   ┌─────────▼──────────┐
                   │   master-shuffle   │
                   │  Partición por     │
                   │  hash de usuario   │
                   └──┬──┬──┬──┬───────┘
                      │  │  │  │
              ┌───────▼┐ │  │ ┌▼────────┐
              │reducer1│ │  │ │reducer4 │
              └────┬───┘ │  │ └──┬──────┘
                   │     │  │    │
              ┌────▼─────▼──▼────▼───────┐
              │     master-collect       │
              │  Consolidación final     │
              └──────────────────────────┘
```

### Flujo de datos

1. **SPLIT** (`master/split.py`): Lee `dataset/logs.txt` y lo divide en 4 archivos (`split_00.txt` .. `split_03.txt`) en la carpeta `data/`.

2. **MAP** (`mapper/mapper.py`): Cada mapper (4 en paralelo) lee su fragmento, filtra solo las líneas cuya hora está fuera de 08:00-18:00, y emite pares `(usuario, 1)`.

3. **SHUFFLE/PARTICIÓN** (`master/shuffle.py`): Toma todas las salidas de los mappers y redistribuye los pares `(usuario, 1)` a 4 archivos de entrada para los reducers. La asignación se hace mediante `hash(usuario) % 4`, asegurando que todos los pares del mismo usuario lleguen al mismo reducer.

4. **REDUCE** (`reducer/reducer.py`): Cada reducer (4 en paralelo) lee su archivo de entrada, suma los contadores por usuario, y escribe el resultado en formato `usuario cantidad //comentario`.

5. **COLECTA** (`master/collect.py`): Reúne las salidas de los 4 reducers, consolida los conteos y presenta el resultado final en pantalla y en `data/resultado_final.txt`.

## Requisitos

- Docker Engine 20.10+
- Docker Compose v2.5+

## Ejecución

```bash
docker compose up --build
```

Esto ejecutará todo el pipeline secuencialmente:
1. `master-split` divide el dataset
2. `mapper1`...`mapper4` procesan en paralelo
3. `master-shuffle` redistribuye los datos
4. `reducer1`...`reducer4` suman en paralelo
5. `master-collect` muestra el resultado final

## Resultados

- **Consola**: Al finalizar, `master-collect` imprime una tabla con todos los usuarios y sus conteos.
- **Archivo**: `data/resultado_final.txt` contiene el resultado consolidado.
- **Archivos intermedios**: Los splits, salidas de mappers y entradas/salidas de reducers quedan en `data/` para depuración.

## Limpieza

```bash
docker compose down
Remove-Item -Path "data/*" -Force
```

## Estructura del proyecto

```
.
├── dataset/
│   └── logs.txt              # Datos de entrada (80 registros)
├── master/
│   ├── split.py              # Fase de partición del dataset
│   ├── shuffle.py            # Fase de shuffle/partición
│   └── collect.py            # Fase de recolección de resultados
├── mapper/
│   └── mapper.py             # Fase map: filtra accesos fuera de horario
├── reducer/
│   └── reducer.py            # Fase reduce: suma conteos por usuario
├── data/                     # Archivos intermedios y resultado final
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```
