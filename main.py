from googletrans import Translator
import speech_recognition as sr
import random
traductor = Translator()
recognizer = sr.Recognizer()

# palabra original
puntaje=0
while True:
    dificultad = input("Nivel de dificultad (facil, intermedio o dificil): ").lower()

    if dificultad not in ["facil", "intermedio", "dificil"]:
        print("Nivel de dificultad no válido. Por favor, elige entre 'facil', 'intermedio' o 'dificil'.")
        exit()
        #lista de palabras
    facil = ["hola", "gato", "perro", "casa"]
    intermedio = ["silla", "ventana", "escuela"]
    dificil = ["desarrollar", "electricidad", "computadora"]

    if dificultad == "facil":
        palabra_español = random.choice(facil)

    elif dificultad == "intermedio":
        palabra_español = random.choice(intermedio)

    elif dificultad == "dificil":
        palabra_español = random.choice(dificil)

    print("La palabra a traducir es:", palabra_español)
    print("Decí la traducción en inglés...")

    with sr.Microphone() as source:
        audio = recognizer.listen(source)

    try:
        # reconoce la voz en inglés
        texto_ingles = recognizer.recognize_google(audio, language="en-US")

        print("Dijiste:", texto_ingles)

        # traducir lo que dijo a español
        traduccion_español = traductor.translate(
            texto_ingles,
            src="en",
            dest="es"
        ).text.lower()

        print("Traducción al español:", traduccion_español)

        # comparar
        if traduccion_español == palabra_español:
            print(" Correcto")
            puntaje += 1
        else:
            print("Incorrecto")
            
    except sr.UnknownValueError:
        print("No entendí el audio")

    except sr.RequestError as e:
            print(f"error de conecxion con google: {e}")
            
    print(f"Tu puntaje actual es: {puntaje}")
    seguir = input("\n¿Querés seguir jugando? (si/no): ").lower()
    

    if seguir != "si":
        print("Gracias por jugar 😄")
        print(f"Tu puntaje final es: {puntaje}")
        break