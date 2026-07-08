import os
import sys

# ------------------------------------------------------------
# FASE DE SHUFFLE / PARTICIÓN: Lee las salidas de todos los
# mappers y redistribuye los pares (usuario, 1) a los N reducers
# usando hash del nombre de usuario como clave de partición.
# ------------------------------------------------------------

def main():
    mapper_output_dir = sys.argv[1]
    reducer_input_dir = sys.argv[2]
    num_reducers = int(sys.argv[3])

    os.makedirs(reducer_input_dir, exist_ok=True)

    reducer_files = []
    for i in range(num_reducers):
        filepath = os.path.join(reducer_input_dir, f"reducer_in_{i:02d}.txt")
        reducer_files.append(open(filepath, 'w'))

    mapper_files = sorted([
        f for f in os.listdir(mapper_output_dir)
        if f.startswith("mapper_") and f.endswith(".txt")
    ])

    total_pairs = 0
    for mapper_file in mapper_files:
        filepath = os.path.join(mapper_output_dir, mapper_file)
        with open(filepath, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                if len(parts) < 2:
                    continue
                user = parts[0]
                count = parts[1]
                reducer_idx = abs(sum(ord(c) for c in user)) % num_reducers
                reducer_files[reducer_idx].write(f"{user} {count}\n")
                total_pairs += 1
        print(f"  Procesado: {mapper_file}")

    for f in reducer_files:
        f.close()

    print(f"Shuffle completado: {total_pairs} pares distribuidos en {num_reducers} reducers")
    for i in range(num_reducers):
        fpath = os.path.join(reducer_input_dir, f"reducer_in_{i:02d}.txt")
        size = os.path.getsize(fpath)
        print(f"  reducer_in_{i:02d}.txt -> {size} bytes")

if __name__ == '__main__':
    main()
