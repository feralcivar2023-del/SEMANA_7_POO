🍽️ ##SISTEMA DE GESTIÓN DE RESTAURANTE

📚## Datos del Estudiante
*Nombre del estudiante:* 
María Fernanda Alcivar Carrillo
*Asignatura*
Programacion Orientada a Objetos
*Fecha*
---

📚## Descripción del sistema desarrollado
Es una aplicación de consola creada en Python, aplicando la Programación Orientada a Objetos (POO). Su objetivo es administrar la información de los productos y los clientes de un restaurante: permite registrar nuevos datos, ver la lista completa, y buscar elementos específicos, manteniendo la información organizada y validada.

---

📂## Estructura del proyecto
El proyecto está organizado en carpetas para separar cada parte del código:
restaurante_app/
📂├── modelos/               # Definición de las clases principales
📂│   ├── init.py
📂│   ├── producto.py        # Clase Producto
📂│   └── cliente.py         # Clase Cliente
📂├── servicios/             # Lógica para gestionar los datos
📂│   ├── init.py
📂│   └── restaurante.py     # Clase Restaurante
📂├── main.py                # Menú interactivo y ejecución
📂└── README.md 
## Uso del constructor en la clase Producto
El método __init__ es el constructor de la clase: se ejecuta automáticamente al crear un nuevo objeto de tipo Producto. Sirve para *inicializar y asignar los valores de los atributos* (nombre, categoría, precio y disponibilidad) que tendrá cada producto desde su creación.

---

## Uso de @property y @setter
- *@property*: Convierte los atributos privados en propiedades de solo lectura, evitando que se modifiquen directamente sin control.
- *@setter: Permite definir reglas y validaciones **antes de cambiar el valor* de un atributo. Por ejemplo, asegura que el precio no sea menor a 0, o que el nombre no quede vacío, protegiendo así la información.

---

## Uso de @dataclass en la clase Cliente
Es un decorador de Python que simplifica la creación de clases que principalmente almacenan datos. Al usarlo, *se genera automáticamente el constructor, los métodos para mostrar información y comparar objetos*, sin tener que escribirlos manualmente, manteniendo el código más limpio y ordenado.

---

## Descripción del menú interactivo
El programa muestra un menú organizado y se mantiene en ejecución hasta que el usuario elige salir. Cuenta con 7 opciones:
1. Registrar un nuevo producto
2. Ver la lista completa de productos
3. Buscar un producto por su nombre
4. Registrar un nuevo cliente
5. Ver la lista completa de clientes
6. Buscar un cliente por su número de ID
7. Salir del sistema

Al seleccionar una opción, el sistema guía al usuario para ingresar los datos necesarios y muestra los resultados o mensajes de confirmación.

---

## Reflexión
Crear objetos a partir de los datos que ingresa el usuario es fundamental porque *transforma información suelta en elementos organizados y con sentido*. Al encapsular los datos en objetos, se pueden aplicar reglas, validaciones y comportamientos propios a cada elemento, garantizando que la información sea correcta, fácil de usar y se mantenga ordenada para todo el sistema.
## Resultados esperados al ejecutar el programa 
=============================================
                  SISTEMA DE RESTAURANTE
=============================================
1. Registrar producto
2. Listar productos
3. Buscar producto
---------------------------------------------
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
---------------------------------------------
7. Salir
Opción: _