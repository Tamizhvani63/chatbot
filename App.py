from flask import Flask, render_template, request, jsonify
from groq import Groq

app = Flask(__name__)

client = Groq(api_key="GROQ_API_KEY")  # 🔴 change pannunga

chat_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/favicon.ico')
def favicon():
    return '', 204

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    chat_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=chat_history
    )

    bot_reply = response.choices[0].message.content

    chat_history.append({"role": "assistant", "content": bot_reply})

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)