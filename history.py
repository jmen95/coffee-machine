from orders import ORDER_HISTORY_PATH


def view_order_history():
    try:
        with open(ORDER_HISTORY_PATH, "r", encoding="utf-8") as file:
            history = file.readlines()
            if history:
                print("\n Historial de pedidos:")
                for i,order in enumerate(history, start=1):
                    print(f"{i}. {order.strip()}")
            else:
                print("\n No hay pedidos en el historial.")
    except FileNotFoundError:
        print("\n Todavia no hay historial de pedidos.")