from flask import Flask
import random
import string

app = Flask(__name__)

facts_list = [
    "La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos.",
    "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna.",
    "Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo.",
    "Una forma de combatir la dependencia tecnológica es buscar actividades que aporten placer y mejoren el estado de ánimo.",
    "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, para que pasemos el mayor tiempo posible viendo contenidos.",
    "Elon Musk también aboga por la regulación de las redes sociales y la protección de los datos personales de los usuarios. Afirma que las redes sociales recopilan una enorme cantidad de información sobre nosotros, que luego puede utilizarse para manipular nuestros pensamientos y comportamientos.",
    "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas."
]

@app.route("/")
def home():
    return '''
    <h1>Página de inicio</h1>
    <a href="/random_fact">¡Ver un dato aleatorio!</a><br><br>
    <a href="/coin_flip">🪙 Lanzar moneda</a><br><br>
    <a href="/password_generator">🔐 Generar contraseña</a><br><br>
    <a href="/riddle">🧙 Adivinanza</a>
    '''

@app.route("/random_fact")
def random_fact():
    return f'<h1>Dato sobre adicción tecnológica</h1><p>{random.choice(facts_list)}</p><a href="/">Volver a la página de inicio</a>'

@app.route("/coin_flip")
def coin_flip():
    result = random.choice(["Cara", "Cruz"])
    coin_emoji = "🟡" if result == "Cara" else "🔴"
    return f'<h1>Lanzamiento de moneda</h1><p>{coin_emoji} {result}</p><a href="/">Volver a la página de inicio</a>'

@app.route("/password_generator")
def password_generator():
    length = random.randint(8, 16)
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(characters) for _ in range(length))
    return f'<h1>Generador de contraseñas</h1><p>Tu contraseña segura: <strong>{password}</strong></p><a href="/">Volver a la página de inicio</a>'

@app.route("/riddle")
def riddle():
    riddles = [
        {"question": "¿Qué tiene ojos pero no puede ver?", "answer": "Una aguja"},
        {"question": "¿Qué sube pero nunca baja?", "answer": "Tu edad"},
        {"question": "¿Qué tiene llaves pero no abre cerraduras?", "answer": "Un piano"},
        {"question": "¿Qué puedes romper sin tocarlo?", "answer": "Un silencio"}
    ]
    selected_riddle = random.choice(riddles)
    return f'''
    <h1>🧙 Adivinanza</h1>
    <p><strong>{selected_riddle["question"]}</strong></p>
    <details>
        <summary>Ver respuesta</summary>
        <p>{selected_riddle["answer"]}</p>
    </details>
    <br><a href="/">Volver a la página de inicio</a>
    '''

if __name__ == "__main__":
    print("Starting Flask app...")
    app.run(debug=True, host='0.0.0.0', port=5002)