from flask import Flask, jsonify, request


app = Flask(__name__)


@app.post("/webhook")
def webhook():
    payload = request.json or {}
    event = payload.get("event", "unknown")
    return jsonify({"message": f"Received event: {event}"})


def process_event(payload):
    return f"Received event: {payload.get('event', 'unknown')}"


def main():
    print(process_event({"event": "user.created"}))


if __name__ == "__main__":
    main()
