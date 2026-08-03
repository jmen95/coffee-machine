from menu import show_menu
from orders import order_coffee
from history import view_order_history

def main():
    while True:
        show_menu()
        option = input("Seleccione una opción: ")
        if option == "1":
            order_coffee()
        elif option == "2":
            view_order_history()
        elif option == "3":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("\n Opción no válida. Por favor, seleccione una opción del 1 al 3.")

if __name__ == "__main__":
    main()