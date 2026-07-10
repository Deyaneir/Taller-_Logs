#!/bin/bash
# ------------------------------------------------------------
# Orquesta el pipeline completo de MapReduce:
#   split -> mapper -> shuffle -> reducer -> collect
# y genera data/resultado_final.txt con el informe general.
#
# Uso:
#   ./run_pipeline.sh [N]
#   N = número de splits/mappers/reducers (default: 4)
# ------------------------------------------------------------
set -e

N="${1:-4}"
DATASET="dataset/logs.txt"
DATA_DIR="data"

mkdir -p "$DATA_DIR"

echo ">> 1/5 Split"
python3 master/split.py "$DATASET" "$DATA_DIR" "$N"

echo ">> 2/5 Map"
for i in $(seq -f "%02g" 0 $((N-1))); do
    python3 mapper/mapper.py "$DATA_DIR/split_$i.txt" "$DATA_DIR/mapper_$i.txt"
done

echo ">> 3/5 Shuffle"
python3 master/shuffle.py "$DATA_DIR" "$DATA_DIR" "$N"

echo ">> 4/5 Reduce"
for i in $(seq -f "%02g" 0 $((N-1))); do
    python3 reducer/reducer.py "$DATA_DIR/reducer_in_$i.txt" "$DATA_DIR/reducer_out_$i.txt"
done

echo ">> 5/5 Collect (informe general)"
python3 master/collect.py "$DATA_DIR" "$DATA_DIR"

echo
echo "Informe final en: $DATA_DIR/resultado_final.txt"
cat "$DATA_DIR/resultado_final.txt"