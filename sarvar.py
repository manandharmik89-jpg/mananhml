from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route('/')
def home():
    return send_file("log.html")

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "1234":
        return jsonify({
            "status": "success",
            "message": "Login Successful ✅"
        })
    else:
        return jsonify({
            "status": "error",
            "message": "Invalid Username or Password ❌"
        })

if __name__ == '__main__':
    app.run(debug=True)