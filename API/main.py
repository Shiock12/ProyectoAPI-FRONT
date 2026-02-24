from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def root():
    return "878"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port= 5000, debug=True)



'''
GET -> Obtener informacion
POST -> Crear Informacion
PUT -> Actualizar informacion
DELETE -> Borrar Informacion
'''