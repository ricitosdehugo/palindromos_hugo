""" Aplicación de consola: detección de palíndromos. Autor: Hugo Vico Santiago """

from app.modulo1.funciones import esPalindromo

def main() -> None:
    print("Detector de palíndromos (escribe 'salir' para finalizar).")
    while True:
        try:
            frase = input("Introduce una frase: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPrograma finalizado.")
            break

        if frase.lower() == "salir":
            print("Programa finalizado.")
            break

        try:
            if esPalindromo(frase):
                print("La frase es palíndroma.")
            else:
                print("La frase no es palíndroma.")
        except TypeError as e:
            # No debe ocurrir porque input siempre es str, pero dejamos control preventivo
            print(f"Entrada no válida: {e}")

if __name__ == "__main__":
    main()