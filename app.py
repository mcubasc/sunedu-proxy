from flask import Flask, jsonify
from curl_cffi import requests
import os

app = Flask(__name__)

@app.route('/')
def get_token():
    url = "https://constanciasapi.sunedu.gob.pe/api/Token/generar-token"
    headers = {
        'Origin': 'https://constanciasweb.sunedu.gob.pe',
        'Referer': 'https://constanciasweb.sunedu.gob.pe/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        response = requests.post(
            url, 
            json={"subject": "constancias-app"},
            impersonate="chrome110",
            headers=headers,
            timeout=25
        )
        if response.status_code == 200:
            token = response.json().get('oData')
            return jsonify({"status": "success", "bearer": f"Bearer {token}"})
        else:
            return jsonify({"status": "error", "code": response.status_code}), 403
    except Exception as e:
        return jsonify({"status": "failed", "error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)