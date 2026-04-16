from flask import Flask
from flask_cors import CORS
import random
import time
import os

app = Flask(__name__)
CORS(app)

current_otp = None
otp_time = None

@app.route('/generate')
def generate():
    global current_otp, otp_time

    current_otp = str(random.randint(100000, 999999))
    otp_time = time.time()

    return current_otp

@app.route('/verify/<code>')
def verify(code):
    global current_otp, otp_time

    if otp_time is None:
        return "NO OTP"

    if time.time() - otp_time > 30:
        return "EXPIRED"

    if code == current_otp:
        return "SUCCESS"
    else:
        return "FAIL"



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)