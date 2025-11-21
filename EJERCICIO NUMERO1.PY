#Crea un programa con un menú que muestre:
#1. Saludar
#2. Despedirse
#3. Salir
#Usa un ciclo while para mantener el menú activo hasta que el usuario elija la opción 3. Usa if-elif-else para ejecutar cada opción.

#En la opción 1, muestra un saludo de Bienvenida
#En la opción 2, un saludo de despedido
#En la opción 3, muestra el mensaje Bye Bye y cierra el programa
""""""

while True:
    print("--MENU--")
    print("1.saluda")
    print("2.Despedirte")
    print("3.salir")

    opcion = input("Elige una opcion(1-3):")
    if opcion=="1":
        print("Hola que tal?")
    elif opcion=="2":
        print("Adios cuidate mucho")
    elif opcion=="3":
        print("Bye Bye ")
        break
    else:
        print("opcion no valida eliga un 1, 2, 3")