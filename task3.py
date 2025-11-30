from flask import Flask, request, Response
import math
import re

EMAIL = "smiechowiczmichal03@gmail.com"

def email_to_path(email: str) -> str:
    return re.sub(r'[^A-Za-z0-9]', '_', email)

EMAIL_PATH = email_to_path(EMAIL)

app = Flask(__name__)

#route ending
@app.route(f"/{EMAIL_PATH}", methods=["GET"])
def lcm_handler():
    x_s = request.args.get("x", "")
    y_s = request.args.get("y", "")

    #Non negative ints
    if not re.fullmatch(r"\d+", x_s) or not re.fullmatch(r"\d+", y_s):
        return Response("NaN", mimetype="text/plain")

    try:
        x = int(x_s)
        y = int(y_s)
    except Exception:
        return Response("NaN", mimetype="text/plain")

    if x == 0 or y == 0:
        return Response("0", mimetype="text/plain")

    g = math.gcd(x, y)
    l = (x // g) * y  
    return Response(str(abs(l)), mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
