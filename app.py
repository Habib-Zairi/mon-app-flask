import platform
import socket
from datetime import datetime
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    hostname = socket.gethostname()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
      <meta charset="UTF-8">
      <title>Mon App Flask - PaaS Proxmox</title>
      <style>
        body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #f8fafc; display: grid; place-items: center; min-height: 100vh; margin: 0; }}
        .card {{ background: #1e293b; padding: 2rem 2.5rem; border-radius: 14px; border: 1px solid #334155; max-width: 520px; }}
        h1 {{ color: #38bdf8; margin-top: 0; }}
        code {{ background: #0f172a; padding: 0.2rem 0.45rem; border-radius: 6px; }}
      </style>
    </head>
    <body>
      <div class="card">
        <h1>Déploiement Flask réussi !</h1>
        <p>Cette application Python tourne automatiquement derrière <b>Nginx</b> et <b>Gunicorn (systemd)</b>.</p>
        <ul>
          <li><b>Conteneur / VM :</b> <code>{hostname}</code></li>
          <li><b>Python :</b> <code>{platform.python_version()}</code></li>
          <li><b>Heure serveur :</b> <code>{now}</code></li>
        </ul>
        <p>Endpoint JSON : <a href="/api/status" style="color:#38bdf8">/api/status</a></p>
      </div>
    </body>
    </html>
    """


@app.route("/api/status")
def status():
    return jsonify({
        "status": "online",
        "framework": "flask",
        "hostname": socket.gethostname(),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
