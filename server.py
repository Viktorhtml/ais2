from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

@app.post('/api/chat')
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '') if data else ''
        return jsonify({'reply': f'Echo: {message}'})
    except:
        return jsonify({'reply': 'Error'}), 500

@app.get('/')
def home():
    return send_file('ai.html')

app.run(host='0.0.0.0', port=3000)
