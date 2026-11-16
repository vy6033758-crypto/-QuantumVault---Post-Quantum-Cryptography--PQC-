import os
from flask import Flask, request, render_template_string, send_file
from quantum_vault.core import QuantumVaultCore

app = Flask(__name__)
UPLOAD_FOLDER = "vault_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

PUB_KEY_PATH = os.path.join(UPLOAD_FOLDER, "vault.pub")
SEC_KEY_PATH = os.path.join(UPLOAD_FOLDER, "vault.sec")

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>QuantumVault PQC Dashboard</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 30px; }
        .container { max-width: 850px; margin: auto; }
        .header { background: linear-gradient(90deg, #1e293b, #0f172a); padding: 20px 25px; border-radius: 12px; border: 1px solid #334155; margin-bottom: 25px; display: flex; justify-content: space-between; align-items: center; }
        .header h1 { margin: 0; font-size: 24px; color: #38bdf8; }
        .badge { background: #0284c7; color: white; padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: bold; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        .card { background: #1e293b; padding: 20px; border-radius: 12px; border: 1px solid #334155; margin-bottom: 20px; }
        .card h3 { margin-top: 0; color: #e2e8f0; border-bottom: 1px solid #334155; padding-bottom: 10px; }
        button { background: #38bdf8; color: #0f172a; border: none; padding: 10px 18px; border-radius: 8px; font-weight: bold; cursor: pointer; width: 100%; margin-top: 10px; font-size: 14px; }
        button:hover { background: #0284c7; color: white; }
        input[type="file"] { margin: 12px 0; width: 100%; color: #94a3b8; }
        .status { padding: 15px; border-radius: 8px; background: #064e3b; border: 1px solid #059669; color: #a7f3d0; margin-bottom: 20px; }
        .error { background: #7f1d1d; border-color: #dc2626; color: #fecaca; }
        .stat-box { font-size: 14px; color: #94a3b8; line-height: 1.7; }
        .code-box { background: #0f172a; padding: 12px; border-radius: 6px; font-family: monospace; font-size: 13px; color: #38bdf8; overflow-x: auto; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div>
                <h1>🛡️ QuantumVault: PQC Local Filesystem</h1>
                <p style="margin: 5px 0 0; color: #94a3b8; font-size: 14px;">Hybrid ML-KEM-768 (FIPS 203) + AES-256-GCM Engine</p>
            </div>
            <span class="badge">NIST FIPS 203 Ready</span>
        </div>

        {% if message %}
        <div class="status {% if is_error %}error{% endif %}">
            <strong>Output:</strong> {{ message }}
            {% if preview %}
            <div class="code-box">{{ preview }}</div>
            {% endif %}
        </div>
        {% endif %}

        <div class="card">
            <h3>1. Post-Quantum Key Management (ML-KEM-768)</h3>
            <div class="stat-box">
                <strong>Key Status:</strong> {{ "Keys Active & Loaded (vault.pub / vault.sec)" if keys_exist else "No Keys Generated Yet" }}<br>
                <strong>Algorithm:</strong> Kyber / ML-KEM-768 (1184-byte Public Key, 2400-byte Secret Key)
            </div>
            <form method="POST" action="/init">
                <button type="submit">⚡ Generate New ML-KEM-768 Keypair</button>
            </form>
        </div>

        <div class="grid">
            <div class="card">
                <h3>2. Encrypt Local File</h3>
                <p class="stat-box">Encapsulates a quantum-safe shared secret and encrypts your file with AES-256-GCM.</p>
                <form method="POST" action="/encrypt" enctype="multipart/form-data">
                    <input type="file" name="file" required>
                    <button type="submit">🔒 Encrypt File (.qv)</button>
                </form>
            </div>

            <div class="card">
                <h3>3. Decrypt .qv File</h3>
                <p class="stat-box">Decapsulates the ML-KEM secret key and verifies the AES-GCM authentication tag.</p>
                <form method="POST" action="/decrypt" enctype="multipart/form-data">
                    <input type="file" name="file" required>
                    <button type="submit">🔓 Decrypt & View Output</button>
                </form>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    keys_exist = os.path.exists(PUB_KEY_PATH) and os.path.exists(SEC_KEY_PATH)
    return render_template_string(HTML_PAGE, keys_exist=keys_exist)

@app.route("/init", methods=["POST"])
def init_keys():
    pub, sec = QuantumVaultCore.generate_keypair()
    QuantumVaultCore.save_keys(pub, sec, PUB_KEY_PATH, SEC_KEY_PATH)
    return render_template_string(
        HTML_PAGE,
        keys_exist=True,
        message="Successfully generated ML-KEM-768 Public and Private Keypair!",
        preview=f"Public Key ({len(pub)} bytes) Hex Prefix: {pub[:24].hex()}..."
    )

@app.route("/encrypt", methods=["POST"])
def encrypt_route():
    if not os.path.exists(PUB_KEY_PATH):
        return render_template_string(HTML_PAGE, keys_exist=False, is_error=True, message="Please generate keys in Step 1 first!")
    
    uploaded_file = request.files["file"]
    in_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    out_path = in_path + ".qv"
    uploaded_file.save(in_path)

    with open(PUB_KEY_PATH, "rb") as f:
        pub_key = f.read()

    QuantumVaultCore.encrypt_file(in_path, pub_key, out_path)
    return send_file(out_path, as_attachment=True)

@app.route("/decrypt", methods=["POST"])
def decrypt_route():
    if not os.path.exists(SEC_KEY_PATH):
        return render_template_string(HTML_PAGE, keys_exist=False, is_error=True, message="Private key not found! Generate keys first.")

    uploaded_file = request.files["file"]
    in_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    out_filename = uploaded_file.filename.replace(".qv", "")
    out_path = os.path.join(UPLOAD_FOLDER, "restored_" + out_filename)
    uploaded_file.save(in_path)

    with open(SEC_KEY_PATH, "rb") as f:
        sec_key = f.read()

    try:
        QuantumVaultCore.decrypt_file(in_path, sec_key, out_path)
        with open(out_path, "rb") as f:
            content = f.read(500).decode("utf-8", errors="replace")
        return render_template_string(
            HTML_PAGE,
            keys_exist=True,
            message=f"Successfully decrypted and verified! Saved to {out_path}",
            preview=f"Decrypted File Content: {content}"
        )
    except Exception as e:
        return render_template_string(HTML_PAGE, keys_exist=True, is_error=True, message=f"Decryption failed: {e}")

if __name__ == "__main__":
    print("\n[+] QuantumVault Web Dashboard is live! Open http://127.0.0.1:5000 in your browser.\n")
    app.run(host="127.0.0.1", port=5000, debug=False)
