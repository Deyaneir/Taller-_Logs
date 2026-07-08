import os
import sys
from collections import Counter

# ------------------------------------------------------------
# FASE DE COLECTA: Reúne las salidas de todos los reducers y
# presenta el resultado final consolidado.
# ------------------------------------------------------------

def main():
    reducer_output_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else reducer_output_dir

    final_counts = Counter()

    reducer_outputs = sorted([
        f for f in os.listdir(reducer_output_dir)
        if f.startswith("reducer_out_") and f.endswith(".txt")
    ])

    for filename in reducer_outputs:
        filepath = os.path.join(reducer_output_dir, filename)
        with open(filepath, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                if len(parts) < 2:
                    continue
                user = parts[0]
                count = int(parts[1])
                final_counts[user] += count

    print()
    print("=" * 65)
    print("  RESULTADOS FINALES - Accesos fuera del horario laboral (08:00-18:00)")
    print("=" * 65)
    total_accesos = sum(final_counts.values())
    for user, count in sorted(final_counts.items(), key=lambda x: -x[1]):
        print(f"  {user:10s} -> {count:2d} accesos fuera de horario")
    print("-" * 65)
    print(f"  TOTAL: {total_accesos} accesos fuera del horario laboral")
    print("=" * 65)

    result_file = os.path.join(output_dir, "resultado_final.txt")
    with open(result_file, 'w') as f:
        f.write("RESULTADOS - Accesos fuera del horario laboral (08:00-18:00)\n")
        f.write("=" * 60 + "\n")
        for user, count in sorted(final_counts.items(), key=lambda x: -x[1]):
            f.write(f"{user} {count} //número de accesos fuera de horario laboral\n")
        f.write("-" * 60 + "\n")
        f.write(f"TOTAL: {total_accesos} accesos fuera del horario laboral\n")

    print(f"\n  Resultado guardado en: {result_file}")
    print()

if __name__ == '__main__':
    main()
