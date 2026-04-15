from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import urllib.request
import json

app = FastAPI()

SHEET_ID = "1sdYzDnEzlEn6oTvT8VmvAJY8XZdVolAtNSfzvsooTlw"
SHEET_NAME = "Dados"

def get_dados():
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:json&sheet={SHEET_NAME}"
    req = urllib.request.urlopen(url)
    text = req.read().decode("utf-8")
    text = text[47:-2]
    data = json.loads(text)
    rows = data["table"]["rows"]
    cols = data["table"]["cols"]
    headers = [c["label"] for c in cols]
    result = []
    for row in rows:
        item = {}
        for i, cell in enumerate(row["c"]):
            item[headers[i]] = cell["v"] if cell else ""
        result.append(item)
    return result

@app.get("/", response_class=HTMLResponse)
def index():
    """
    Renders the main page displaying formatted jurisprudence cards from Google Sheets data.
    """
    dados = get_dados()
    cards = ""
    for d in dados:
        formatado = d.get("Formatado", "") or "Ainda não formatado"
        lei = d.get("Lei", "")
        artigo = d.get("Artigo", "")
        ano = d.get("Ano", "")
        cards += f"""
        <div class="card">
            <div class="meta">{lei} | {artigo} | {ano}</div>
            <div class="texto">{formatado}</div>
        </div>
        """
    return f"""
    <html>
        <head>
            <title>Jurisprudência</title>
            <style>
                body {{ font-family: Arial; max-width: 900px; margin: 40px auto; padding: 20px; background: #f5f5f5; }}
                h1 {{ color: #2c3e50; }}
                .card {{ background: white; border-radius: 8px; padding: 20px; margin: 20px 0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                .meta {{ color: #7f8c8d; font-size: 0.85em; margin-bottom: 10px; }}
                .texto {{ line-height: 1.7; white-space: pre-wrap; }}
            </style>
        </head>
        <body>
            <h1>Jurisprudência Formatada</h1>
            {cards}
        </body>
    </html>
    """