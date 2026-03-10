def validar_numero(texto, error, tipo=int):
    while True:
        try:
            numero = tipo(input(texto))
            if numero < 1: 
                print(error)
                continue
            return numero
        except ValueError:
            print(error)