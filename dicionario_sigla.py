meme_dict = {
            "PPRT": "Papo reto",
            "BBT": "Biblioteca",
            "MLK": "Muleke",
            }

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print("O significado de " + word + " é: " + meme_dict[word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print("Não sei o que isso significa.")
