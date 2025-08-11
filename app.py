from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

# API pública de exemplo (dados fictícios para teste)
API_URL = "https://api.api-futebol.com.br/v1/campeonatos/10/tabela"
API_KEY = "live_89ce2bf455c4c57ee46c1976366832"  # Substitua pela sua chave real

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dados")
def dados():
    try:
        headers = {"Authorization": f"Bearer {API_KEY}"}
        response = requests.get(API_URL, headers=headers)
        if response.status_code == 200:
            tabela = response.json()
            return jsonify(tabela)
        else:
            return jsonify({"erro": "Falha ao buscar dados"}), 500
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
