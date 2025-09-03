
meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una forma extraña de reirse",
            "BRO": "Una forma de decirle a un amigo",
            "WHAT A SIGMA": "Cuando pasa un suceso extraño",
            }
word = input("Escribe una palabra que no entiendas (): ").upper()
if word in meme_dict.keys():
    print("El significado es",meme_dict[word])
    # ¿Qué debemos hacer si se encuentra la palabra?
else:
    print("Lo siento pero la palabra no esta en el diccionario")
    # ¿Qué hacer si no se encuentra la palabra?
