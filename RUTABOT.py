import re

# ---------------------------------
# IDENTIDAD DEL ASISTENTE
# ---------------------------------

nombre_chatbot = "RutaBot"

saludo_inicial = """
Hola 👋, soy RutaBot, tu asistente para aprender sobre normas de tránsito en Costa Rica.
Puedo ayudarte a estudiar señales de tránsito, reglas de circulación y seguridad vial para tu examen de manejo.
¿Sobre qué tema te gustaría aprender hoy?
"""

mensaje_no_entendido = """
Lo siento, no entendí tu pregunta.
Intenta usar otras palabras o pregúntame sobre señales de tránsito, prioridad de paso, límites de velocidad o seguridad vial.
"""

mensaje_despedida = """
¡Fue un gusto ayudarte! 🚗
Sigue practicando las normas de tránsito y mucha suerte en tu examen de manejo.
"""

# ---------------------------------
# BASE DE CONOCIMIENTO
# ---------------------------------

knowledge_base = {
"señales_transito": [
{
"patterns": [
"que significa la señal de alto",
"que debo hacer en un alto",
"para que sirve la señal de pare",
"como actuar en una señal de alto"
],
"answer": "La señal de ALTO indica que el conductor debe detener completamente el vehículo antes de continuar. Se debe detener antes de la línea blanca o del cruce peatonal y verificar que no vengan vehículos o peatones antes de avanzar."
},

{
"patterns": [
"que significa ceda el paso",
"cuando debo ceder el paso",
"que hacer en una señal de ceda",
"como funciona la señal de ceda el paso"
],
"answer": "La señal de CEDA EL PASO indica que el conductor debe reducir la velocidad y permitir el paso a los vehículos que circulan por la vía principal. Solo puede continuar cuando sea seguro hacerlo."
}
],

"prioridad_paso": [
{
"patterns": [
"quien tiene prioridad en una rotonda",
"como funciona la prioridad en una rotonda",
"quien pasa primero en una rotonda",
"reglas de una rotonda"
],
"answer": "En una rotonda tienen prioridad los vehículos que ya circulan dentro de ella. Los conductores que desean ingresar deben reducir la velocidad y esperar hasta que puedan entrar de forma segura."
},

{
"patterns": [
"los peatones tienen prioridad",
"que hacer en un paso peatonal",
"prioridad del peaton",
"cuando debo detenerme por un peaton"
],
"answer": "Los peatones siempre tienen prioridad en los pasos peatonales. El conductor debe reducir la velocidad y detenerse si una persona está cruzando o se dispone a cruzar la calle."
}
],

"normas_circulacion": [
{
"patterns": [
"por que lado debo conducir",
"en que lado de la calle se maneja",
"lado correcto para conducir",
"por donde deben circular los vehiculos"
],
"answer": "En Costa Rica los vehículos deben circular por el lado derecho de la vía. Esto permite mantener el orden y reducir el riesgo de accidentes."
},

{
"patterns": [
"puedo usar el celular mientras conduzco",
"esta permitido usar telefono manejando",
"es legal usar el celular al conducir",
"se puede textear mientras manejo"
],
"answer": "No está permitido usar el celular mientras se conduce, ya que distrae al conductor y aumenta el riesgo de accidentes. Solo puede usarse con sistemas manos libres."
}
],

"limites_velocidad": [
{
"patterns": [
"cual es el limite de velocidad en ciudad",
"velocidad maxima en zonas urbanas",
"a que velocidad se puede manejar en la ciudad",
"limite de velocidad en calles urbanas"
],
"answer": "En zonas urbanas generalmente el límite de velocidad es de 50 km/h, aunque puede variar dependiendo de la señalización específica de cada vía."
},

{
"patterns": [
"velocidad maxima en carretera",
"limite de velocidad en autopistas",
"a cuanto se puede manejar en carretera",
"velocidad permitida fuera de la ciudad"
],
"answer": "En muchas carreteras el límite de velocidad suele ser de hasta 80 km/h o 90 km/h dependiendo de la señalización. Siempre se debe respetar la velocidad indicada en las señales."
}
],

"conduccion_defensiva": [
{
"patterns": [
"que es conduccion defensiva",
"para que sirve conducir defensivamente",
"que significa manejo defensivo",
"como practicar conduccion defensiva"
],
"answer": "La conducción defensiva consiste en manejar de forma preventiva, anticipando posibles errores de otros conductores y manteniendo una actitud prudente para evitar accidentes."
},

{
"patterns": [
"por que debo mantener distancia entre vehiculos",
"que es distancia de seguridad",
"cuanta distancia debo dejar al manejar",
"para que sirve la distancia de seguridad"
],
"answer": "La distancia de seguridad permite tener tiempo para reaccionar ante frenazos o situaciones inesperadas. Mantener esta distancia ayuda a prevenir choques por alcance."
}
],

"seguridad_vial": [
{
"patterns": [
"por que debo usar cinturon de seguridad",
"es obligatorio el cinturon",
"para que sirve el cinturon de seguridad",
"importancia del cinturon de seguridad"
],
"answer": "El cinturón de seguridad reduce el riesgo de lesiones graves en caso de accidente. Es obligatorio para todos los ocupantes del vehículo y debe usarse correctamente en todo momento."
},

{
"patterns": [
"que hacer antes de conducir",
"revisiones antes de manejar",
"que debo revisar en mi vehiculo",
"verificaciones antes de salir en carro"
],
"answer": "Antes de conducir se recomienda revisar frenos, luces, llantas, combustible y espejos. También es importante asegurarse de que todos los pasajeros usen cinturón de seguridad."
}
]
}

# ---------------------------------
# PREPROCESAMIENTO
# ---------------------------------

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text


# ---------------------------------
# SIMILITUD
# ---------------------------------

def similitud(a, b):

    palabras_a = set(a.split())
    palabras_b = set(b.split())

    coincidencias = palabras_a.intersection(palabras_b)

    return len(coincidencias)


# ---------------------------------
# BUSCAR RESPUESTA
# ---------------------------------

def buscar_respuesta(user_input):

    mejor_score = 0
    mejor_respuesta = None

    for tema in knowledge_base:
        for entry in knowledge_base[tema]:
            for pattern in entry["patterns"]:

                score = similitud(user_input, pattern)

                if score > mejor_score:
                    mejor_score = score
                    mejor_respuesta = entry["answer"]

    # mínimo de coincidencias necesarias
    if mejor_score >= 2:
        return mejor_respuesta
    else:
        return None


# ---------------------------------
# CHATBOT
# ---------------------------------

print(saludo_inicial)

while True:

    user_input = input("\nTú: ")

    user_input = preprocess(user_input)

    if user_input in ["salir", "adios", "bye"]:
        print("\nRutaBot:", mensaje_despedida)
        break

    respuesta = buscar_respuesta(user_input)

    if respuesta:
        print("\nRutaBot:", respuesta)
    else:
        print("\nRutaBot:", mensaje_no_entendido)