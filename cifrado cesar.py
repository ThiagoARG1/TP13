def cifrar_cesar(texto: str, clave: int) -> str:
    resultado = ""
    desplazamiento = clave % 26

    for char in texto:
        if 'a' <= char <= 'z':
            indice_actual = ord(char) - ord('a')
            nuevo_indice = (indice_actual + desplazamiento) % 26
            resultado += chr(ord('a') + nuevo_indice)
        
        elif 'A' <= char <= 'Z':
            indice_actual = ord(char) - ord('A')
            nuevo_indice = (indice_actual + desplazamiento) % 26
            resultado += chr(ord('A') + nuevo_indice)
        
        else:
            resultado += char

    return resultado

def descifrar_cesar(texto_cifrado: str, clave: int) -> str:
    resultado = ""
    desplazamiento = clave % 26

    for char in texto_cifrado:
        if 'a' <= char <= 'z':
            indice_actual = ord(char) - ord('a')
            nuevo_indice = (indice_actual - desplazamiento + 26) % 26
            resultado += chr(ord('a') + nuevo_indice)
        
        elif 'A' <= char <= 'Z':
            indice_actual = ord(char) - ord('A')
            nuevo_indice = (indice_actual - desplazamiento + 26) % 26
            resultado += chr(ord('A') + nuevo_indice)
        
        else:
            resultado += char
            
    return resultado

def main():
    print("-------------------------------------------------------")
    print("  Bienvenido al Algoritmo de Cifrado César (Educativo)")
    print("-------------------------------------------------------")

    while True:
        print("\n¿Qué desea hacer?")
        print("1: Cifrar mensaje")
        print("2: Descifrar mensaje")
        print("3: Salir")
        
        opcion = input("Ingrese su opción (1, 2 o 3): ")

        if opcion == '3':
            print("\n¡Gracias por usar el cifrador! Hasta pronto.")
            break
        
        elif opcion in ('1', '2'):
            modo = "Cifrado" if opcion == '1' else "Descifrado"
            texto_base = input(f"\nIngrese el texto para {modo.lower()}: ")
            
            while True:
                try:
                    clave_str = input("Ingrese la clave (número entero de desplazamiento): ")
                    clave = int(clave_str)
                    if clave < 0:
                        print("La clave debe ser un número positivo.")
                        continue
                    break
                except ValueError:
                    print("Clave no válida. Por favor, ingrese un número entero.")
                    
            if opcion == '1':
                resultado = cifrar_cesar(texto_base, clave)
                print("\n=======================================================")
                print(f"Texto Original:    {texto_base}")
                print(f"Clave de Cifrado:  {clave}")
                print(f"Texto Cifrado:     {resultado}")
                print("=======================================================")
            
            else:
                resultado = descifrar_cesar(texto_base, clave)
                print("\n=======================================================")
                print(f"Texto Cifrado:     {texto_base}")
                print(f"Clave de Descifrado: {clave}")
                print(f"Texto Descifrado:  {resultado}")
                print("=======================================================")

        else:
            print("Opción no válida. Por favor, elija 1, 2 o 3.")

if __name__ == "__main__":
    main()