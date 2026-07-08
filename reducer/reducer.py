import sys
from collections import Counter

# ------------------------------------------------------------
# FASE REDUCE: Acumula los contadores por usuario y escribe
# el resultado final con el formato: usuario cantidad //comentario
# ------------------------------------------------------------

def main():
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    counts = Counter()
    with open(input_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            user = parts[0]
            count = int(parts[1])
            counts[user] += count

    with open(output_file, 'w') as f:
        for user, count in sorted(counts.items()):
            f.write(f"{user} {count} //número de accesos fuera de horario laboral\n")

    print(f"Reducer procesó {input_file} -> {output_file} ({len(counts)} usuarios únicos)")

if __name__ == '__main__':
    main()
