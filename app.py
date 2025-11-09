# app.py
# A minimal Flask web service that returns JSON on GET /

from flask import Flask, jsonify  # import Flask framework and JSON helper

app = Flask(__name__)              # create app instance (entrypoint for WSGI server)

@app.get("/")                      # define route for HTTP GET to "/"
def hello():
    # return a small JSON and HTTP 200 status code
    return jsonify({"message": "Hello, CI/CD world!"}), 200

# If this file is run directly (python app.py), start the dev server
# host="0.0.0.0" makes it listen on all network interfaces (so Docker/EC2 can reach it)
# port=5000 is conventional for simple web apps
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
