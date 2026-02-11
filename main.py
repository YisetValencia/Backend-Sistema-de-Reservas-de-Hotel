def menu():
    while True:
        print("\n===== SISTEMA DE RESERVAS DE HOTEL =====")
        print("1. Reservar habitación")
        print("2. Cancelar reserva")
        print("3. Mostrar reservas")
        print("4. Salir")

        while True:
            opcion = input("Elige una opción (1-4): ")
            if opcion.isdigit():
                opcion = int(opcion)
                if 1 <= opcion <= 4:
                    print("Opción válida:", opcion)
                    break
                else:
                    print("El número debe estar entre 1 y 4.")
            else:
                print("Debes ingresar un número válido.")


if __name__ == "__main__":
    menu()
