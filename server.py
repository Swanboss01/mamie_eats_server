from flask import Flask, request, jsonify

app = Flask(__name__)

commande = {"status": False}

@app.route("/get_commande", methods=["GET"])
def get_commande():
    return jsonify(commande)

@app.route("/set_commande", methods=["POST"])
def set_commande():
    data = request.json
    commande["status"] = data.get("status", False)
    return jsonify({"ok": True})

@app.route("/callback", methods=["POST"])
def callback():
    data = request.json
    print("Callback reçu depuis l'app :", data)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
