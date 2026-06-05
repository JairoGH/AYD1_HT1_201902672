from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "nombre": "Jairo Adelso Gomez Hernandez",
        "cancion_favorita": "Phantom of the Opera",
    })

if __name__ == "__main__":
    app.run(debug=True)