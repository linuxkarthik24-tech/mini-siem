from flask import Flask, render_template
import threading
import time

app = Flask(__name__)

alerts = []

LOG_FILE = "logs.txt"

def detect_suspicious(log):
    keywords = ["failed", "error", "unauthorized", "attack"]
    return any(word in log.lower() for word in keywords)

def monitor_logs():
    with open(LOG_FILE, "r") as file:
        file.seek(0, 2)

        while True:
            line = file.readline()
            if not line:
                time.sleep(1)
                continue

            if detect_suspicious(line):
                alert = f"🚨 {line.strip()}"
                alerts.append(alert)

@app.route("/")
def dashboard():
    return render_template("dashboard.html", alerts=alerts)

if __name__ == "__main__":
    t = threading.Thread(target=monitor_logs)
    t.daemon = True
    t.start()

    app.run(debug=True)