import sys

# ------------------------------------------------------------
# FASE MAP: Filtra accesos fuera del horario laboral (08:00-18:00)
# y emite (usuario, fecha, hora) por cada acceso fuera de horario.
# ------------------------------------------------------------

def is_outside_office_hour(time_str):
    """Retorna True si la hora está fuera del rango 08:00-18:00."""
    hour = int(time_str.split(':')[0])
    return hour < 8 or hour >= 18

def main():
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    results = []
    with open(input_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 3:
                continue
            user = parts[0]
            fecha = parts[1]
            hora = parts[2]
            if is_outside_office_hour(hora):
                results.append(f"{user} {fecha} {hora}\n")

    with open(output_file, 'w') as f:
        f.writelines(results)

    print(f"Mapper procesó {input_file} -> {output_file} ({len(results)} accesos fuera de horario)")

if __name__ == '__main__':
    main()