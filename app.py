from flask import Flask, jsonify, request, Response

app: Flask = Flask(__name__)

@app.route("/", methods=["GET"])
def home() -> str:
    return "<h1>Aplicação Flask rodand!</h1><p>Bem-vindo a pagina inicial</p>"

@app.route("/oi/<string:Natan>", methods=["GET"])
def saudacao(nome: str) -> str:
    return f"ola, {nome}, esta roda captura variaveis diretamente da URL"

@app.route("/api/status", methods=["GET", "POST"])
def status() -> tuple[Response, int]:
    if request.method == "POST":
        dados: dict = request.get_json(silent=True) or {}
        return jsonify({"recebido": dados, "status": "criado"}), 201
    
    return jsonify({"aplicacao": "Flask", "status": "online"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)