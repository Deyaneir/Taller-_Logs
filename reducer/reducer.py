import sys
from collections import defaultdict

# ------------------------------------------------------------
# FASE REDUCE: Agrupa y ordena los registros (fecha, hora) de
# cada usuario. Escribe una línea "usuario fecha hora" por
# cada acceso, ordenados por usuario y luego por fecha/hora.
# ------------------------------------------------------------

def main():
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    registros = defaultdict(list)
    with open(input_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 3:
                continue
            user, fecha, hora = parts[0], parts[1], parts[2]
            registros[user].append((fecha, hora))

    with open(output_file, 'w') as f:
        for user in sorted(registros.keys()):
            for fecha, hora in sorted(registros[user]):
                f.write(f"{user} {fecha} {hora}\n")

    total = sum(len(v) for v in registros.values())
    print(f"Reducer procesó {input_file} -> {output_file} ({len(registros)} usuarios, {total} registros)")

if __name__ == '__main__':
    main()