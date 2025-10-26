while True:
    print(
    """
    MetaCypher v2.1.4
    
    1) Cifrar Mensaje
    2) Decifrar mensaje
    
    3) Salir
    """
    )

    option = int(input("Elige la opción: "))

    new_text = []
    
    if option == 1:
        text = input("Ingrese el texto: ").split()
        for word in text:
            new_word = word.replace("a","z").replace("e","x").replace("i","y").replace("o","t").replace("u","v")
            new_text.append(new_word)
        print("El mensaje ya se cifro!\n")
    elif option == 2:
        text = input("Ingrese el texto: ").split()
        for word in text:
            new_word = word.replace("z","a").replace("x","e").replace("y","i").replace("t","o").replace("v","u")
            new_text.append(new_word)
        print("El mensaje ya se descifro!\n")
    else:
        print("Programa cerrado exitosamente!")
        break
        
    print(f"Este es su mensaje modificado:\n\r {' '.join(new_text)}")