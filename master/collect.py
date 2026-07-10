import os
import sys
from collections import defaultdict

# ------------------------------------------------------------
# FASE DE COLECTA: Reúne las salidas de todos los reducers y
# presenta el resultado final consolidado con el detalle de
# fecha/hora de cada acceso, más un apartado de RESUMEN GENERAL.
# ------------------------------------------------------------

def main():
    reducer_output_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else reducer_output_dir

    registros = defaultdict(list)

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
                if len(parts) < 3:
                    continue
                user, fecha, hora = parts[0], parts[1], parts[2]
                registros[user].append((fecha, hora))

    for user in registros:
        registros[user].sort()

    conteos = {user: len(regs) for user, regs in registros.items()}
    total_accesos = sum(conteos.values())
    total_usuarios = len(registros)
    ranking = sorted(conteos.items(), key=lambda x: -x[1])
    promedio = total_accesos / total_usuarios if total_usuarios else 0
    usuario_top = ranking[0] if ranking else None
    usuario_min = ranking[-1] if ranking else None

    # --- Salida por consola ---
    print()
    print("=" * 65)
    print("  RESULTADOS FINALES - Accesos fuera del horario laboral (08:00-18:00)")
    print("=" * 65)
    for user, count in ranking:
        print(f"  {user:10s} -> {count:2d} accesos fuera de horario")
    print("-" * 65)
    print(f"  TOTAL: {total_accesos} accesos fuera del horario laboral")
    print("=" * 65)

    # --- Archivo final: detalle fecha/hora + resumen general ---
    result_file = os.path.join(output_dir, "resultado_final.txt")
    with open(result_file, 'w') as f:
        f.write("RESULTADOS - Accesos fuera del horario laboral (08:00-18:00)\n")
        f.write("=" * 60 + "\n\n")

        for user, count in ranking:
            f.write(f"{user} ({count} accesos fuera de horario)\n")
            for fecha, hora in registros[user]:
                f.write(f"    {fecha}  {hora}\n")
            f.write("\n")

        f.write("-" * 60 + "\n")
        f.write(f"TOTAL: {total_accesos} accesos fuera del horario laboral\n")

        # ---- Apartado de RESUMEN GENERAL ----
        f.write("\n")
        f.write("=" * 60 + "\n")
        f.write("RESUMEN GENERAL\n")
        f.write("=" * 60 + "\n")
        f.write(f"Usuarios analizados      : {total_usuarios}\n")
        f.write(f"Total de accesos fuera   : {total_accesos}\n")
        f.write(f"Promedio por usuario     : {promedio:.2f}\n")
        if usuario_top:
            f.write(f"Usuario con más accesos  : {usuario_top[0]} ({usuario_top[1]})\n")
        if usuario_min:
            f.write(f"Usuario con menos accesos: {usuario_min[0]} ({usuario_min[1]})\n")
        f.write("=" * 60 + "\n")

    print(f"\n  Resultado guardado en: {result_file}")
    print()

if __name__ == '__main__':
    main()