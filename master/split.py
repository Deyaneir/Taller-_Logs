import sys
import os

# ------------------------------------------------------------
# FASE DE SPLIT: Divide el dataset de entrada en N fragmentos
# para distribuirlos entre los M mappers.
# ------------------------------------------------------------

def main():
    input_file = sys.argv[1]
    output_dir = sys.argv[2]
    num_splits = int(sys.argv[3])

    os.makedirs(output_dir, exist_ok=True)

    with open(input_file, 'r') as f:
        lines = f.readlines()

    lines = [l for l in lines if l.strip()]
    total = len(lines)
    chunk_size = (total + num_splits - 1) // num_splits

    print(f"Dataset: {total} registros, dividiendo en {num_splits} partes (~{chunk_size} c/u)")

    for i in range(num_splits):
        start = i * chunk_size
        end = min(start + chunk_size, total)
        chunk = lines[start:end]
        output_file = os.path.join(output_dir, f"split_{i:02d}.txt")
        with open(output_file, 'w') as f:
            f.writelines(chunk)
        print(f"  Creado: {output_file} ({len(chunk)} líneas)")

if __name__ == '__main__':
    main()
