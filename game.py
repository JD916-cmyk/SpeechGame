from googletrans import Translator
from speech import transcripcion
import random

translator = Translator()

#dictionary_en = {
#    "facil" : ["hello", "dad", "napkin"],
#    "intermedio" : ["everyone", "headphones", "keyboard"],
#    "dificil" : ["pyramide", "firework", "children"]
#}

dictionary_e = {
    "facil" : ["hola", "planta", "mama", "comida", "papa"],
    "intermedio" : ["agua", "soda", "luz", "statua", "microfono"],
    "dificil" : ["piramide", "maritimo", "fuegos artificiales", "confortable", "fortuna"]
}

def play(nivel):
    palabras = dictionary_e.get(nivel, [])
    
    #for palabra in dictionary_en[nivel]:
        #palabras.append(palabra)
    if not palabras:
        print ("La dificultad seleccionada es erronea")
        return 
    #if nivel not in dictionary_e.keys():
        #print ("La dificultad seleccionada es erronea")
        #return
    puntos = 0
    for i in range(5):
        palabra_azar = random.choice(palabras)
        print("Por favor, pronuncie esta palabra en ingles: ", palabra_azar)
        palabra_grab = transcripcion()
        #while palabra_grab == "Error":
            #palabra_grab = transcribir()
        traducted_word = translator.translate(palabra_azar, src='es', dest='en').text.lower()
        
        if palabra_grab.lower().strip() == traducted_word.lower().strip():
            print("😃!!!Correcto!!!😃")
            puntos += 1
        else:
            print(f"Incorrecto 😟 La palabra correcta era: {traducted_word}.")
    print("El juego termino")
    print(f"Obtuviste {puntos} puntos")
    if puntos <= 2:
        print("Tu nota es una C, debes mejorar.")
    elif puntos == 3:
        print("Tu nota es una B, sigue practicando!")
    elif puntos >= 4:
        print("Tu nota es una A, bien hecho!")

nivel = input("Selecciona un nivel de dificultad: FACIL🟢 INTERMEDIO🟡 DIFICIL🔴:")
play(nivel.lower())
