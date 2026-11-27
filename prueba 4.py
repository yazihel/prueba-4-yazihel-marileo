def mostrar_menu():
    print("========MENU PRINCIPAL========")
    print("1. Agregar atleta.")
    print("2. Buscar atleta.")
    print("3. Eliminar atleta.")
    print("4. Actualizar estado.")
    print("5. Modtrar atletas.")
    print("6. Salir.")

def leer_opcion():
        numero = 0
        while numero < 1 or numero > 6:
            try:
                numero = int(input("elija una opcion:"))
                if numero < 1 or numero > 6:
                    print("opcion no valida. Elije del 1 al 6")
            except ValueError:
                 print("Ingresar un numero entero.")
                 return numero  


def validar_nombre(nombre):
    if not nombre or nombre.strip() == "":
        return False
    


def validar_edad(edad_str):
    try:
        edad = int(edad_str)
        if edad > 0:
            return True
        return False
    except ValueError:
        return False

def validar_(nota_str):
    try:
        nota = float(nota_str)
        if 1.0 <= nota <= 7.0:
            return True
        return False
    except ValueError:
        return False

