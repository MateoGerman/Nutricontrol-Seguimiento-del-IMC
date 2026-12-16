"""NutriControl - Capa de interfaz (menú por consola)."""
from datetime import date

from datos import cargar_personas, guardar_personas
from logica import (calcular_imc, clasificar, rango_saludable,
                    recomendacion, estadisticas, imc_promedio)


def pedir_numero(mensaje, minimo, maximo):
    """Repite la pregunta hasta recibir un número válido en el rango."""
    while True:
        try:
            valor = float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Ingresa un número válido.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"El valor debe estar entre {minimo} y {maximo}.")


def pedir_nombre():
    while True:
        nombre = input("Nombre: ").strip()
        if nombre:
            return nombre
        print("El nombre no puede estar vacío.")


def registrar(personas):
    nombre = pedir_nombre()
    edad = int(pedir_numero("Edad (18 o más): ", 18, 100))
    peso = pedir_numero("Peso en kg: ", 30, 300)
    talla = pedir_numero("Talla en metros (ej. 1.65): ", 1.0, 2.5)

    imc = calcular_imc(peso, talla)
    categoria = clasificar(imc)
    minimo, maximo = rango_saludable(talla)

    personas.append({"fecha": date.today().isoformat(), "nombre": nombre,
                     "edad": edad, "peso": peso, "talla": talla,
                     "imc": round(imc, 1), "categoria": categoria})
    guardar_personas(personas)

    print(f"\nIMC: {imc:.1f} -> {categoria}")
    print(f"Peso saludable para tu talla: {minimo:.1f} a {maximo:.1f} kg")
    print(recomendacion(categoria))
    print("Nota: el IMC es orientativo y no reemplaza una evaluación médica.")


def ver_historial(personas):
    if not personas:
        print("Aún no hay registros.")
        return
    for p in personas:
        print(f"{p['fecha']} | {p['nombre']} | IMC {p['imc']} | {p['categoria']}")


def ver_estadisticas(personas):
    if not personas:
        print("Aún no hay datos.")
        return
    print(f"Personas registradas: {len(personas)}")
    print(f"IMC promedio del grupo: {imc_promedio(personas):.1f}")
    for categoria, porcentaje in estadisticas(personas).items():
        print(f"{categoria}: {porcentaje:.1f}%")


def main():
    personas = cargar_personas()
    opcion = ""
    while opcion != "4":
        print("\n=== NutriControl ===")
        print("1. Registrar persona y calcular IMC")
        print("2. Ver historial")
        print("3. Estadísticas del grupo")
        print("4. Salir")
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            registrar(personas)
        elif opcion == "2":
            ver_historial(personas)
        elif opcion == "3":
            ver_estadisticas(personas)
        elif opcion == "4":
            print("Hasta pronto.")
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
