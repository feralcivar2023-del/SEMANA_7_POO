from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    app = Restaurante()
    while True:
        print("="*45)
        print("\n==== SISTEMA DE RESTAURANTE ====")
        print("-"*45)
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("-"*45)
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("-"*45)
        print("7. Salir")
        op = input("Opción: ")

        if op == "1":
            try:
                n = input("Nombre: ")
                c = input("Categoría: ")
                p = float(input("Precio: "))
                d = input("Disponible (s/n): ").lower() == "s"
                app.registrar_producto(Producto(n,c,p,d))
                print(" Producto registrado")
            except ValueError as e:
                print(f" {e}")

        elif op == "2":
            for i,p in enumerate(app.listar_productos(),1):
                print(f"{i}. {p.mostrar_informacion()}")

        elif op == "3":
            b = input("Nombre a buscar: ")
            res = app.buscar_producto(b)
            print(res.mostrar_informacion() if res else "No encontrado")

        elif op == "4":
            try:
                n = input("Nombre: ")
                c = input("Correo: ")
                i = int(input("ID: "))
                app.registrar_cliente(Cliente(n,c,i))
                print(" Cliente registrado")
            except ValueError:
                print(" ID debe ser número")

        elif op == "5":
            for i,c in enumerate(app.listar_clientes(),1):
                print(f"{i}. {c.mostrar_informacion()}")

        elif op == "6":
            try:
                b = int(input("ID a buscar: "))
                res = app.buscar_cliente(b)
                print(res.mostrar_informacion() if res else "No encontrado")
            except ValueError:
                print(" ID debe ser número")

        elif op == "7":
            print("Saliendo...")
            break
        else:
            print("Opción invalida")
            input("\nPreciona Enter para continuar....")
if __name__ == "__main__":
   
    main()