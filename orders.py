from datetime import datetime


ORDER_HISTORY_PATH = "order_history.txt"

def order_coffee():
    coffees = { "1": "Espresso", "2": "Cappuccino", "3": "Latte", "4": "Americano" }
    
    print("\n Seleccione el tipo de café que desea pedir: ")
    for key, value in coffees.items():
        print(f"{key}. {value}")
        
    coffee_option = input("Ingrese el número correspondiente al tipo de café: ")
    
    if coffee_option in coffees:
        selected_coffee = coffees[coffee_option]
        print(f"\n Has pedido un {selected_coffee}. Preparando tu Café...")
        
        with open(ORDER_HISTORY_PATH, "a", encoding="utf-8") as file:
            file.write(f"{selected_coffee} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    else:
        print("\n Opción no válida. Por favor, seleccione un número del 1 al 4.")