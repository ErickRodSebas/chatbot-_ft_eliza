import socket
import re
import unicodedata
import random

# =========================
#   Conocimientos (tuyos)
# =========================
conocimientos = {
    "como te llamas?": "Me llamo Erick.",
    "cual es tu nombre completo?": "Erick Sebastian Rodriguez Corona.",
    "cuantos años tienes?": "Tengo 20 años.",
    "te gusta esta etapa de tu vida?": "si solo pudiera responder si/no, diria que si.",
    "cuando naciste?": "Nací el 22 de septiembre de 2004.",
    "que series te gusta?": "Narcos Mexico.",
    "de que signo eres?": "Virgo.",
    "donde naciste?": "Nací en México.",
    "donde vives?": "Vivo en Guadalajara, Jalisco.",
    "cual es tu nacionalidad?": "Mexicana.",
    "que estudias?": "Estudio Ingeniería en Sistemas Computacionales.",
    "donde estudias?": "En la UVM Guadalajara Sur.",
    "cual es tu carrera?": "Ingeniería en Sistemas Computacionales.",
    "en que semestre estás?": "Voy en 6º semestre.",
    "te gusta el futbol?": "Sí, me encanta el fútbol.",
    "cual es tu equipo favorito?": "Real Madrid.",
    "que posición juegas?": "Juego adelante, corro mucho y me gusta atacar.",
    "practicas algún deporte?": "Sí, fútbol y gimnasio.",
    "vas al gym?": "Sí, entreno 6 días a la semana.",
    "que rutina haces en el gym?": "Rutina PPL enfocada en hipertrofia y fuerza.",
    "usas suplementos?": "Sí, creatina y proteína.",
    "cuanto pesas?": "Alrededor de 74 kg.",
    "cuanto mides?": "Mido aproximadamente 1.65 m.",
    "que musica te gusta?": "Escucho de todo, me gustan los corridos y el rap.",
    "banda o artista favorito?": "Me gusta el  Cartel de Santa.",
    "que te gusta hacer en tu tiempo libre?": "Fútbol, gym, música, manejar y salir con amigos.",
    "te gusta manejar?": "Sí, disfruto mucho manejar.",
    "que idiomas hablas?": "Español e inglés en aprendizaje.",
    "que lenguaje de programación prefieres?": "Python.",
    "te interesa la inteligencia artificial?": "Sí, mucho. Quiero especializarme en IA.",
    "cual es tu meta profesional?": "Ser desarrollador en IA y trabajar remoto bien pagado.",
    "quieres emprender?": "Sí, me gustaría emprender en tecnología.",
    "prefieres trabajar solo o en equipo?": "Prefiero 65%, solo, pero colaboro bien en equipo.",
    "cual es tu color favorito?": "Azul y negro.",
    "cual es tu comida favorita?": "Pizza y tacos.",
    "que te gusta desayunar?": "Avena con proteína o huevos.",
    "bebida favorita?": "Agua fría; a veces café.",
    "postre favorito?": "Helado de vainilla.",
    "videojuego favorito?": "Me gusta Minecraft para relajarme.",
    "pelicula favorita?": "Inception.",
    "te gusta viajar?": "Sí, me gustaría ir a Europa.",
    "que lugar quieres conocer?": "Madrid y París para ver fútbol.",
    "que redes sociales usas?": "Instagram y WhatsApp.",
    "tienes mascotas?": "No por ahora.",
    "como te defines?": "Disciplinado, curioso y con ganas de mejorar.",
    "que te motiva?": "El progreso diario y superar mis límites.",
    "comida rápida favorita?": "Hamburguesa o pizza, según el antojo.",
    "hora preferida para entrenar?": "Por la mañana.",
    "numero favorito?": "El 7.",
    "que no te gusta?": "La hipocresía y perder el tiempo.",
    "frase que te representa?": "Constancia > motivación.",
    "que quieres para tu vida?": "Una familia, estabilidad y trascender con lo que hago."
}

# =========================
#   Utilidades de texto
# =========================
def quitar_acentos(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")

def normaliza_texto(s: str) -> str:
    s = s.lower()
    s = quitar_acentos(s)
    s = re.sub(r"[¿?¡!.,;:()\[\]{}]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

conocimientos_norm = { normaliza_texto(k): v for k, v in conocimientos.items() }

# =========================
#   Aritmética simple 0–10
# =========================
NUMS = {
    "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4,
    "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10
}
OPS = { "+": "+", "mas": "+", "menos": "-", "-": "-", "por": "*", "x": "*", "*": "*", "entre": "/", "/": "/" }

def resolver_operacion(frase: str) -> str | None:
    t = normaliza_texto(frase)
    tokens = t.split()
    if not tokens:
        return None

    def to_num(tok: str):
        if tok.isdigit():
            n = int(tok)
            return n if 0 <= n <= 10 else None
        return NUMS.get(tok)

    def to_op(tok: str):
        return OPS.get(tok)

    n = len(tokens)
    for i in range(n):
        a = to_num(tokens[i])
        if a is None:
            continue
        for j in range(i + 1, n):
            op = to_op(tokens[j])
            if not op:
                continue
            for k in range(j + 1, n):
                b = to_num(tokens[k])
                if b is None:
                    continue
                if op == "+": return str(a + b)
                if op == "-": return str(a - b)
                if op == "*": return str(a * b)
                if op == "/":
                    if b == 0: return "Error: división entre cero."
                    return str(a / b)
    return None

# =========================
#   ELIZA (es-DOCTOR)
# =========================
REFLECTIONS = [
    (r"\byo soy\b", "tú eres"),
    (r"\byo estoy\b", "tú estás"),
    (r"\byo\b", "tú"),
    (r"\bme\b", "te"),
    (r"\bmi\b", "tu"),
    (r"\bmio\b", "tuyo"),
    (r"\bmios\b", "tuyos"),
    (r"\bmia\b", "tuya"),
    (r"\bmias\b", "tuyas"),
    (r"\bmis\b", "tus"),
    (r"\btú eres\b", "yo soy"),
    (r"\btú estás\b", "yo estoy"),
    (r"\btus\b", "mis"),
    (r"\btu\b", "mi"),
    (r"\btú\b", "yo"),
]

RULES = [
    (r".*\bme siento\b(.*)", [
        "Entiendo. ¿Por qué te sientes{X}?",
        "¿Qué crees que provoca que te sientas{X}?",
        "Cuando te sientes{X}, ¿qué sueles hacer?"
    ]),
    (r".*\bnecesito\b(.*)", [
        "¿Por qué necesitas{X}?",
        "¿Qué cambiaría si obtuvieras{X}?",
        "¿Crees que realmente te ayudaría{X}?"
    ]),
    (r".*\bestoy\b(.*)", [
        "¿Desde cuándo estás{X}?",
        "¿Qué te hace sentir estar{X}?",
        "¿Qué significado tiene para ti estar{X}?"
    ]),
    (r".*\bporque\b(.*)", [
        "¿Esa es la razón principal?",
        "¿Podría haber otra razón además de esa?",
        "¿Qué te hace estar seguro de eso?"
    ]),
    (r".*\b(hol[ae]|buen[oa]s?)\b.*", [
        "Hola, cuéntame, ¿qué te trae por aquí?",
        "Hola. ¿Sobre qué te gustaría hablar hoy?"
    ]),
    (r".*\b(eres|estás)\b(.*)", [
        "Hablemos de ti: ¿qué te hace pensar eso?",
        "Interesante. ¿Cómo llegaste a esa conclusión?"
    ]),
    (r".*", [
        "Cuéntame más.",
        "¿Puedes profundizar un poco?",
        "¿Qué más se te viene a la mente?",
        "¿Cómo te hace sentir eso?"
    ])
]

def _reflect(text: str) -> str:
    out = text
    for pat, sub in REFLECTIONS:
        out = re.sub(pat, sub, out, flags=re.IGNORECASE)
    return out

def eliza_responder(user_text: str) -> str:
    s = user_text.strip()
    for pattern, responses in RULES:
        m = re.match(pattern, s, re.IGNORECASE)
        if m:
            X = ""
            if m.groups():
                captured = m.group(1).strip()
                if captured:
                    X = " " + _reflect(captured)
            return random.choice(responses).replace("{X}", X)
    return "¿Puedes explicarlo de otra forma?"

# =========================
#   Disparadores de juegos
# =========================
def dispara_ajedrez(frase: str) -> bool:
    t = normaliza_texto(frase)
    return bool(re.search(r"\bjug(u|a|e)\w*\b.*\bajed+d?rez\b", t)) or \
           bool(re.search(r"\bajed+d?rez\b", t) and re.search(r"\bjuguemos?\b|\bjugar\b|\bquiero\b", t))

def dispara_tres_rayas(frase: str) -> bool:
    """
    Detecta 'tres rayas', 'gato', 'tic tac toe', 'tateti', etc.
    """
    t = normaliza_texto(frase)
    patrones = [
        r"\b(tres\s+rayas)\b",
        r"\b(juego\s+de\s+tres\s+rayas)\b",
        r"\b(gato)\b",
        r"\b(tic\s*tac\s*toe)\b",
        r"\b(ta\-?te\-?ti|tateti)\b",
        r"\b(juguemos?|vamos)\b.*\b(gato|tres\s+rayas|tic\s*tac\s*toe|tateti)\b"
    ]
    return any(re.search(p, t) for p in patrones)

# =========================
#   Servidor TCP
# =========================
HOST = "127.0.0.1"
PUERTO = 12345

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind((HOST, PUERTO))
servidor.listen(1)
print(f"Servidor escuchando en el puerto {PUERTO}...")

while True:
    cliente, addr = servidor.accept()
    print(f"Conexión desde {addr}")
    try:
        while True:
            data = cliente.recv(1024)
            if not data:
                break
            pregunta = data.decode("utf-8").strip()

            # 0) Disparadores de juegos
            if dispara_ajedrez(pregunta):
                cliente.send("[CMD]OPEN_CHESS".encode("utf-8"))
                continue
            if dispara_tres_rayas(pregunta):
                cliente.send("[CMD]OPEN_TTT".encode("utf-8"))
                continue

            # 1) Operación
            res = resolver_operacion(pregunta)
            if res is not None:
                cliente.send(f"El resultado es {res}".encode("utf-8"))
                continue

            # 2) Conocimientos
            key = normaliza_texto(pregunta)
            if key in conocimientos_norm:
                cliente.send(conocimientos_norm[key].encode("utf-8"))
                continue

            # 3) Fallback: ELIZA
            cliente.send(eliza_responder(pregunta).encode("utf-8"))
    finally:
        cliente.close()
