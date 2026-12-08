"""Landing page para validar el despliegue CI/CD con GitHub Actions y Docker Swarm."""

from flask import Flask

app = Flask(__name__)

LANDING_HTML = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Despliegue CI/CD correcto</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    :root {
      color-scheme: light;
      --ink: #0f172a;
      --muted: #475569;
      --line: #e2e8f0;
      --accent: #2563eb;
      --ok: #16a34a;
    }
    body {
      min-height: 100vh;
      display: grid;
      place-items: center;
      padding: 1.5rem;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      color: var(--ink);
      background:
        radial-gradient(circle at 15% 15%, rgba(37, 99, 235, 0.18), transparent 45%),
        radial-gradient(circle at 85% 85%, rgba(22, 163, 74, 0.16), transparent 45%),
        #f8fafc;
    }
    .card {
      width: min(720px, 100%);
      background: rgba(255, 255, 255, 0.92);
      border: 1px solid var(--line);
      border-radius: 24px;
      padding: clamp(2rem, 5vw, 3.5rem);
      box-shadow: 0 24px 60px rgba(15, 23, 42, 0.12);
      backdrop-filter: blur(8px);
    }
    .top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      margin-bottom: 1.75rem;
    }
    .logo {
      display: inline-flex;
      align-items: center;
      gap: 0.6rem;
      font-weight: 700;
      letter-spacing: 0.02em;
    }
    .logo::before {
      content: "";
      width: 0.75rem;
      height: 0.75rem;
      border-radius: 50%;
      background: var(--ok);
      box-shadow: 0 0 0 6px rgba(22, 163, 74, 0.15);
    }
    .pill {
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #166534;
      background: #dcfce7;
      border: 1px solid #bbf7d0;
      padding: 0.4rem 0.8rem;
      border-radius: 999px;
      white-space: nowrap;
    }
    h1 {
      font-size: clamp(1.9rem, 4vw, 2.6rem);
      line-height: 1.15;
      letter-spacing: -0.03em;
      margin-bottom: 0.9rem;
    }
    .lead {
      color: var(--muted);
      font-size: 1.05rem;
      line-height: 1.7;
      max-width: 58ch;
    }
    .grid {
      margin-top: 2rem;
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.85rem;
    }
    .item {
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 0.95rem 1rem;
      background: #fff;
    }
    .item .label {
      display: block;
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--accent);
      margin-bottom: 0.35rem;
    }
    .item strong {
      font-size: 0.92rem;
      font-weight: 600;
      color: var(--ink);
      overflow-wrap: anywhere;
    }
    footer {
      margin-top: 2rem;
      padding-top: 1.25rem;
      border-top: 1px solid var(--line);
      font-size: 0.82rem;
      color: #94a3b8;
    }
    @media (max-width: 560px) {
      .top { flex-direction: column; align-items: flex-start; }
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <main class="card">
    <div class="top">
      <span class="logo">CI/CD Pipeline</span>
      <span class="pill">Despliegue activo</span>
    </div>
    <h1>El despliegue con GitHub Actions y Docker Swarm funciona correctamente</h1>
    <p class="lead">
      Esta landing page fue construida, publicada y desplegada de forma automática.
      Cada push a la rama <strong>main</strong> genera una nueva imagen en GHCR y la
      actualiza en el VPS mediante Docker Swarm.
    </p>
    <div class="grid">
      <div class="item">
        <span class="label">GitHub Actions</span>
        <strong>Build &amp; push automático</strong>
      </div>
      <div class="item">
        <span class="label">GHCR</span>
        <strong>ghcr.io/beapolo-code/cuarto-tendencias:1.0.0</strong>
      </div>
      <div class="item">
        <span class="label">Docker Swarm</span>
        <strong>Stack quinto &middot; 1 réplica</strong>
      </div>
      <div class="item">
        <span class="label">Aplicación</span>
        <strong>Flask + Gunicorn &middot; puerto 8000</strong>
      </div>
    </div>
    <footer>Python &middot; Flask &middot; Docker &middot; GitHub Actions &middot; GHCR</footer>
  </main>
</body>
</html>
"""


@app.get("/")
def index():
    return LANDING_HTML


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)