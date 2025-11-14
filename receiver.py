#TO BE DONE ON THE RASPBIAN OS

from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/command", methods=["POST"])
def command():
    cmd = request.json.get("cmd")
    if cmd:
        os.system(cmd)
    return {"status": "ok"}

app.run(host="0.0.0.0", port=5001)
