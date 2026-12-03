import json
from datetime import datetime  
import urllib.request  # permite pedir datos a internet
import urllib.parse    # ayuda a escribir bien nombres con tildes en la dirección web

persona = {
    "nombre": "Graciela",
    "hora_levantarse": "08:00",
    "hora_acostarse": "22:00",
    "contacto": {"nombre": "Flor", "telefono": "11-5555-0205"},
    "horas_sin_respuesta": 3,
    "localidad": "Cordoba",
    "remedios":[{"nombre":"Vitamina D","hora":"08:30"},{"nombre":"Para la presion","hora":"20:00"},],
}

def obtener_clima(localidad):
    try:  # try (intentar): si algo falla, salta al except
        # quote convierte tildes y espacios a un formato que entiende una dirección web
        nombre = urllib.parse.quote(localidad)
        url_lugar = "https://geocoding-api.open-meteo.com/v1/search?name=" + nombre + "&count=1&language=es"

        # primero preguntamos dónde queda la localidad (su latitud y longitud)
        with urllib.request.urlopen(url_lugar, timeout=10) as respuesta:
            datos = json.loads(respuesta.read().decode("utf-8"))  # leemos y convertimos a diccionario
        lugar = datos["results"][0]

        # después pedimos la temperatura de ese lugar
        url_clima = ("https://api.open-meteo.com/v1/forecast?latitude=" + str(lugar["latitude"])
                     + "&longitude=" + str(lugar["longitude"]) + "&current=temperature_2m")
        with urllib.request.urlopen(url_clima, timeout=10) as respuesta:
            datos = json.loads(respuesta.read().decode("utf-8"))

        return datos["current"]["temperature_2m"]
    except Exception:  # Exception = cualquier error (por ejemplo, sin internet)
        return None  # None significa "nada": no pudimos obtener el dato

def contar_clima(persona):
    temperatura = obtener_clima(persona["localidad"])

    if temperatura is None:
        print("Hoy no pude consultar el clima, pero ¡que tengas un lindo día!")
    else:
        print("En", persona["localidad"], "ahora hay", temperatura, "grados.")

def informe_del_dia(persona, fecha):
    # Lee el registro, si el archivo no existe, avisamos y salimos
    try:
        with open("registro.json", "r", encoding="utf-8") as archivo:
            registro = json.load(archivo)
    except FileNotFoundError:
        print("Todavía no hay registros.")
        return

    print("\nInforme de", persona["nombre"], "-", fecha)

    for anotacion in registro:  # revisa las anotaciones 
        if anotacion["fecha"] != fecha:
            continue  # continua a la siguiente anotación si no es de hoy

        if anotacion["tipo"] == "charla":
            if anotacion["respondio"]:
                print("- Respondió la charla a las", anotacion["hora"], "(se levantó).")
            else:
                print("- No respondió la charla de las", anotacion["hora"] + ".")

        elif anotacion["tipo"] == "remedio":
            if anotacion["tomado"]:
                print("-", anotacion["remedio"] + ": tomado.")
            else:
                print("-", anotacion["remedio"] + ": NO tomado.")

        elif anotacion["tipo"] == "comida":
            if anotacion["respondio"]:
                print("- Comió:", anotacion["comida"] + ".")
            else:
                print("- Comida: no respondió.")

def registrar_comida(persona):
    comida = input("¿Qué vas a comer hoy, " + persona["nombre"] + "? ")

    if comida.strip() == "":
        agregar_al_registro("registro.json", {
            "tipo":"comida",
            "fecha": datetime.now().strftime("%d/%m/%Y"),
            "comida": "",
            "respondio": False,
        }) 
        print("Está bien, otra vez será.")
        return  

    gusto = input("Después de comer, contame: ¿te gustó " + comida + "? (s/n) ")

    agregar_al_registro("registro.json", {
        "tipo":"comida",
        "fecha": datetime.now().strftime("%d/%m/%Y"),
        "comida": comida.strip(),
        "gusto": gusto.lower() == "s", 
        "respondio": True,
    })

    print("¡Anotado! Gracias por contarme.")

def agregar_al_registro(nombre_archivo, entrada):
     
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            registro = json.load(archivo)
    except FileNotFoundError:
        registro = []

    registro.append(entrada)  
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(registro, archivo, ensure_ascii=False, indent=4)

def recordar_remedios(persona):
    for remedio in persona ["remedios"]:
        respuesta = input ("Son las " + remedio["hora"] + ". Tomaste " + remedio ["nombre"] + "? (s/n)")
        
        tomado = respuesta.lower() == "s"
        agregar_al_registro("registro.json", {
            "tipo":"remedio",
            "fecha": datetime.now().strftime("%d/%m/%Y"),
            "remedio": remedio["nombre"],
            "hora": remedio["hora"],
            "tomado": tomado,
        })

        if respuesta.lower()== "s": 
            print("Muy Bien !!!")
        else:
            print("Acordate de tomarlo.") 

def guardar_persona(persona):
    with open("persona.json","w",encoding="utf-8") as archivo:
        json.dump(persona, archivo, ensure_ascii=False, indent=4)

def cargar_persona():
    with open ("persona.json","r",encoding="utf-8") as archivo: 
        return json.load(archivo)        

def avisar_contacto(persona, hora_pregunta):
    contacto = persona ["contacto"]["nombre"]
    print("AVISO para",contacto + ":",persona["nombre"], "no respondio hoy.")
    print("Hora de la pregunta:",hora_pregunta)
    print("Hora en la que suele levantarse:", persona["hora_levantarse"])
    print("La podes llamar a ver como esta!?"
          )

def registrar_charla(hora, respuesta):
    agregar_al_registro("registro.json", {
        "tipo": "charla",  # tipo: de qué clase es esta anotación
        "fecha": datetime.now().strftime("%d/%m/%Y"),
        "hora": hora,
        "respondio": respuesta.strip() != "",
        "respuesta": respuesta.strip(),
    })

def charla_diaria(persona):

    hora_pregunta = datetime.now().strftime("%H:%M") 

    respuesta = input("Buen dia, " + persona["nombre"] + ". ¿Como te sentis hoy? ")
    registrar_charla(hora_pregunta, respuesta)
    
    if respuesta.strip() == "":
        avisar_contacto(persona, hora_pregunta)
    else:
        print("Gracias por contarme. ¡Que tengas lindo dia!")    

print("Persona:", persona["nombre"])
print("Avisar a:", persona["contacto"]["nombre"])
print("Su localidad es:",persona["localidad"])

guardar_persona(persona)
otra = cargar_persona()
print("Cargue a:",otra["nombre"])
charla_diaria(persona)
contar_clima(persona)
recordar_remedios(persona)
registrar_comida(persona)
informe_del_dia(persona, datetime.now().strftime("%d/%m/%Y"))