from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/time")
def get_time():
    # These lines must be indented
    now_utc = datetime.now(timezone.utc)
    now_local = datetime.now()

    payload = {
        "utc_iso": now_utc.isoformat(),
        "local_iso": now_local.isoformat(),
        "server": "flask-warmup"
    }
    return jsonify(payload), 200

@app.get("/ping")
def ping():
    # This line must be indented
    return jsonify({"message": "API is alive"}), 200

if __name__ == "__main__":
    # This line must be indented
    app.run(host="0.0.0.0", port=0, debug=True)