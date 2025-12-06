
import sys, os, tempfile

# Ensure Python can import src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, request, send_file, render_template
import uuid
from src.crypto.manager import encrypt_file, decrypt_file, sign_file, verify_signature

app = Flask(__name__)

TMP = tempfile.gettempdir()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/encrypt", methods=["POST"])
def encrypt():
    f = request.files["file"]
    password = request.form.get("password")

    inpath = os.path.join(TMP, str(uuid.uuid4()))
    outpath = os.path.join(TMP, str(uuid.uuid4()) + ".bin")

    f.save(inpath)
    encrypt_file(inpath, outpath, "keys/public.pem", password)

    return send_file(outpath, as_attachment=True)

@app.route("/decrypt", methods=["POST"])
def decrypt():
    f = request.files["file"]
    password = request.form.get("password")

    inpath = os.path.join(TMP, str(uuid.uuid4()))
    outpath = os.path.join(TMP, str(uuid.uuid4()))

    f.save(inpath)
    decrypt_file(inpath, outpath, "keys/private.pem", password)

    return send_file(outpath, as_attachment=True)

@app.route("/sign", methods=["POST"])
def sign():
    f = request.files["file"]

    inpath = os.path.join(TMP, str(uuid.uuid4()))
    sigpath = os.path.join(TMP, str(uuid.uuid4()) + ".sig")

    f.save(inpath)
    sign_file(inpath, sigpath, "keys/private.pem")

    return send_file(sigpath, as_attachment=True)

@app.route("/verify", methods=["POST"])
def verify():
    f = request.files["file"]
    s = request.files["signature"]

    inpath = os.path.join(TMP, str(uuid.uuid4()))
    sigpath = os.path.join(TMP, str(uuid.uuid4()))

    f.save(inpath)
    s.save(sigpath)

    ok = verify_signature(inpath, sigpath, "keys/public.pem")
    return ("VALID" if ok else "INVALID")

if __name__ == "__main__":
    app.run(port=5000)
