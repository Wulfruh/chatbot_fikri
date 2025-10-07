from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message", "").lower()

    if "halo" in user_message:
        response = "Halo! Ada yang bisa saya bantu?"
    elif "nama kamu" in user_message:
        response = "Saya ChatBot sederhana buatan Fikri 😄"
    else:
        response = "Maaf, saya belum mengerti pesan itu."

    return jsonify({"reply": response})

@app.route('/')
def home():
    return "✅ Chatbot Flask Fikri aktif! Gunakan POST ke /chat untuk mengirim pesan."


if __name__ == '__main__':
    app.run(debug=True)
