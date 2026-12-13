
from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return "CodeQL security practice application"

@app.route("/user")
def get_user():
    username = request.args.get("username", "")

    # INTENTIONALLY INSECURE: SQL injection practice
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    #fixed this error
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))

    result = cursor.fetchall()
    connection.close()

    return str(result)
    
    #fixed this error
if __name__ == "__main__":
    app.run(debug=True)
