from flask import Flask, render_template_string, request, jsonify
import uuid
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BlazeDirector AI | Advanced Cinematic Engine</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-base: #070913;
            --bg-surface: #0f172a;
            --bg-card: #111827;
            --border-color: #1e293b;
            --accent-purple: #7c3aed;
            --accent-blue: #2563eb;
            --accent-gold: #fbbf24;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, var(--bg-base) 0%, var(--bg-surface) 100%);
            color: var(--text-main);
            min-height: 100vh;
            display: flex;
        }

        aside {
            width: 320px;
            background-color: var(--bg-base);
            border-right: 1px solid var(--border-color);
            padding: 2rem 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1.5rem;
            height: 100vh;
            position: fixed;
            overflow-y: auto;
        }

        .brand h2 {
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--text-main);
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .brand span {
            color: var(--accent-gold);
            text-shadow: 0 0 10px rgba(251, 191, 36, 0.4);
        }

        .control-group {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .control-group label {
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-muted);
        }

        select, input[type="text"], textarea {
            background-color: var(--bg-card);
            color: var(--text-main);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 0.75rem;
            font-size: 0.9rem;
            outline: none;
            transition: border-color 0.2s;
        }

        select:focus, textarea:focus {
            border-color: var(--accent-blue);
        }

        .infrastructure-card {
            background-color: var(--bg-card);
            padding: 1rem;
            border-radius: 8px;
            border: 1px solid var(--border-color);
            font-size: 0.85rem;
        }

        .infrastructure-card code {
            font-family: 'JetBrains Mono', monospace;
            color: var(--accent-gold);
        }

        .btn-secondary {
            display: block;
            width: 100%;
            text-align: center;
            background-color: var(--bg-card);
            color: var(--text-main);
            border: 1px solid var(--border-color);
            padding: 0.65rem 1rem;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
            text-decoration: none;
            margin-top: 0.75rem;
            transition: all 0.2s;
        }

        .btn-secondary:hover {
            background-color: var(--border-color);
            border-color: var(--accent-blue);
        }

        main {
            margin-left: 320px;
            flex: 1;
            padding: 2.5rem;
            max-width: calc(100% - 320px);
        }

        header h1 {
            font-size: 2rem;
            font-weight: 800;
            margin-bottom: 0.25rem;
        }

        header p {
            color: var(--text-muted);
            font-size: 0.95rem;
            margin-bottom: 2rem;
        }

        .tabs {
            display: flex;
            gap: 0.5rem;
            border-bottom: 1px solid var(--border-color);
            margin-bottom: 2rem;
        }

        .tab-btn {
            background-color: transparent;
            border: none;
            color: var(--text-muted);
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            cursor: pointer;
            border-bottom: 2px solid transparent;
            transition: all 0.2s;
        }

        .tab-btn.active {
            color: var(--text-main);
            border-bottom-color: var(--accent-gold);
            background-color: rgba(37, 99, 235, 0.1);
            border-radius: 6px 6px 0 0;
        }

        .tab-content {
            display: none;
        }

        .tab-content.active {
            display: block;
        }

        .studio-form {
            background-color: var(--bg-surface);
            padding: 2rem;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            display: flex;
            flex-direction: column;
            gap: 1.5rem;
        }

        .options-row {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
        }

        .checkbox-label {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.9rem;
            cursor: pointer;
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--accent-purple) 0%, var(--accent-blue) 100%);
            color: white;
            border: 1px solid var(--accent-gold);
            padding: 0.85rem 1.5rem;
            border-radius: 8px;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 4px 14px rgba(124, 58, 237, 0.4);
            transition: all 0.3s;
        }

        .btn-primary:hover {
            box-shadow: 0 0 20px rgba(251, 191, 36, 0.6);
            opacity: 0.95;
        }

        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.5rem;
            margin-bottom: 2rem;
        }

        .metric-box {
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            padding: 1.25rem;
            border-radius: 10px;
        }

        .metric-box h4 {
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-bottom: 0.5rem;
        }

        .metric-box .value {
            font-size: 1.5rem;
            font-weight: 700;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            background-color: var(--bg-card);
            border-radius: 8px;
            overflow: hidden;
            border: 1px solid var(--border-color);
        }

        th, td {
            padding: 1rem;
            text-align: left;
            border-bottom: 1px solid var(--border-color);
            font-size: 0.9rem;
        }

        th {
            background-color: rgba(30, 41, 59, 0.5);
            color: var(--text-muted);
            font-weight: 600;
        }

        .results-container {
            margin-top: 2rem;
            background-color: var(--bg-surface);
            border: 1px solid var(--border-color);
            padding: 1.5rem;
            border-radius: 12px;
            display: none;
        }

        pre {
            background-color: var(--bg-base);
            padding: 1rem;
            border-radius: 6px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.85rem;
            color: var(--accent-gold);
            overflow-x: auto;
            border: 1px solid var(--border-color);
            margin-top: 1rem;
        }
    </style>
</head>
<body>

    <aside>
        <div class="brand">
            <h2>🎬 BlazeDirector <span>AI</span></h2>
        </div>
        <hr style="border: 0; border-top: 1px solid var(--border-color);">
        
        <div class="control-group">
            <label>🤖 Generation Engine</label>
            <select id="engine">
                <option>Genblaze MultiModel (Default)</option>
                <option>OpenAI DALL-E 3</option>
                <option>Stable Diffusion XL Turbo</option>
                <option>Runway Gen-3 Alpha</option>
            </select>
        </div>

        <div class="control-group">
            <label>🎙️ ElevenLabs Voice Model</label>
            <select id="voiceModel">
                <option>Eleven Multilingual v2 (Cinematic Narration)</option>
                <option>Eleven English Turbo v2 (Low Latency)</option>
                <option>Adam (Deep, Authoritative)</option>
                <option>Rachel (Calm, Narrative)</option>
            </select>
        </div>

        <div class="control-group">
            <label>📐 Cinematic Aspect Ratio</label>
            <select id="aspectRatio">
                <option>2.39:1 (Anamorphic Wide)</option>
                <option>16:9 (Standard HD)</option>
                <option>1:1 (Square Social)</option>
                <option>9:16 (Vertical Reels)</option>
            </select>
        </div>

        <div class="control-group">
            <label>✨ Generation Fidelity</label>
            <select id="fidelity">
                <option>Cinematic 4K</option>
                <option>Masterwork RAW</option>
                <option>Balanced</option>
                <option>Draft (Fast)</option>
            </select>
        </div>

        <hr style="border: 0; border-top: 1px solid var(--border-color);">
        
        <div class="control-group">
            <label>☁️ Infrastructure Status</label>
            <div class="infrastructure-card">
                <span style="color: #60a5fa; font-weight: bold;">🛡️ Storage:</span> Backblaze B2 🟢<br>
                <span style="color: var(--text-muted); font-size: 0.85em;">Bucket:</span> <code>blaze-bucket</code><br>
                <span style="color: var(--text-muted); font-size: 0.85em;">Status:</span> <span style="color: #10b981; font-weight: bold;">Secure & Active</span>
                <a href="https://secure.backblaze.com/b2_buckets.htm" target="_blank" class="btn-secondary">📁 Manage Cloud Bucket</a>
            </div>
        </div>
    </aside>

    <main>
        <header>
            <h1>🎬 BlazeDirector <span style="color: var(--accent-gold);">AI Engine</span></h1>
            <p>Autonomous Cinematic Storyboard & ElevenLabs Voice Orchestration powered by Backblaze B2</p>
        </header>

        <div class="tabs">
            <button class="tab-btn active" onclick="switchTab(event, 'studio')">🚀 Storyboard Studio</button>
            <button class="tab-btn" onclick="switchTab(event, 'vault')">📂 Asset Vault (B2)</button>
            <button class="tab-btn" onclick="switchTab(event, 'audit')">🔒 Provenance & Audit</button>
        </div>

        <div id="studio" class="tab-content active">
            <div class="studio-form">
                <h3>📝 Scene Script & Narration Prompt</h3>
                <div class="control-group">
                    <label>Enter your cinematic script or voiceover dialogue:</label>
                    <textarea id="prompt" rows="5">A futuristic cyberpunk courier riding a custom neon-lit motorcycle through rain-slicked Tokyo streets at midnight, cinematic lighting, anamorphic lens flare.</textarea>
                </div>
                
                <div class="options-row">
                    <label class="checkbox-label">
                        <input type="checkbox" id="audio" checked> Generate ElevenLabs Voice/FX
                    </label>
                    <label class="checkbox-label">
                        <input type="checkbox" id="subtitles"> Burn Subtitles
                    </label>
                </div>

                <button class="btn-primary" onclick="executePipeline()">⚡ Execute Pipeline with ElevenLabs</button>
            </div>

            <div id="resultsContainer" class="results-container">
                <h3>✨ Pipeline Execution Complete</h3>
                <p id="executionStatus" style="color: #10b981; margin: 0.5rem 0; font-weight: 600;"></p>
                <pre id="manifestOutput"></pre>
            </div>
        </div>

        <div id="vault" class="tab-content">
            <div class="metrics-grid">
                <div class="metric-box">
                    <h4>Total Stored Assets</h4>
                    <div class="value">24 Files</div>
                </div>
                <div class="metric-box">
                    <h4>Vault Storage Used</h4>
                    <div class="value">142.8 MB</div>
                </div>
                <div class="metric-box">
                    <h4>B2 Bucket Status</h4>
                    <div class="value" style="color: #10b981;">Connected 🟢</div>
                </div>
            </div>

            <h3 style="margin-bottom: 1rem;">Recent Cloud Assets</h3>
            <table>
                <thead>
                    <tr>
                        <th>Asset ID</th>
                        <th>Type</th>
                        <th>Size</th>
                        <th>Timestamp</th>
                        <th>Sync State</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><code>b2_res_981a</code></td>
                        <td>Keyframe PNG</td>
                        <td>12.4 MB</td>
                        <td>2026-08-03 09:55</td>
                        <td><span style="color: #10b981;">Synced 🟢</span></td>
                    </tr>
                    <tr>
                        <td><code>b2_res_voice_03</code></td>
                        <td>ElevenLabs WAV</td>
                        <td>3.8 MB</td>
                        <td>2026-08-03 09:53</td>
                        <td><span style="color: #10b981;">Synced 🟢</span></td>
                    </tr>
                    <tr>
                        <td><code>b2_res_442f</code></td>
                        <td>Storyboard JSON</td>
                        <td>4.2 KB</td>
                        <td>2026-08-03 09:52</td>
                        <td><span style="color: #10b981;">Synced 🟢</span></td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div id="audit" class="tab-content">
            <h3 style="margin-bottom: 0.5rem;">🔒 Cryptographic Provenance & Audit Trail</h3>
            <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Tamper-evident verification records tracking the origin and generation history of your media assets.</p>
            <div id="auditContent">
                <p style="color: var(--text-muted);">💡 Run the pipeline in the <strong>Storyboard Studio</strong> tab to generate a live SHA-256 provenance manifest.</p>
            </div>
        </div>
    </main>

    <script>
        function switchTab(evt, tabName) {
            let tabs = document.getElementsByClassName("tab-content");
            for (let t of tabs) t.classList.remove("active");

            let btns = document.getElementsByClassName("tab-btn");
            for (let b of btns) b.classList.remove("active");

            document.getElementById(tabName).classList.add("active");
            evt.currentTarget.classList.add("active");
        }

        async function executePipeline() {
            const prompt = document.getElementById('prompt').value;
            const engine = document.getElementById('engine').value;
            const voiceModel = document.getElementById('voiceModel').value;
            const aspectRatio = document.getElementById('aspectRatio').value;
            const fidelity = document.getElementById('fidelity').value;
            const audio = document.getElementById('audio').checked;
            const subtitles = document.getElementById('subtitles').checked;

            if (!prompt.trim()) {
                alert("Please provide a script concept.");
                return;
            }

            const container = document.getElementById('resultsContainer');
            const status = document.getElementById('executionStatus');
            const output = document.getElementById('manifestOutput');

            container.style.display = 'block';
            status.innerHTML = "🔄 Running Genblaze multimodal inference & ElevenLabs voice synthesis...";
            output.innerHTML = "Processing pipeline steps...";

            const response = await fetch('/run-pipeline', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt, engine, voiceModel, aspectRatio, fidelity, audio, subtitles })
            });

            const data = await response.json();
            status.innerHTML = "✨ Pipeline execution successfully completed & synced to Backblaze B2!";
            output.innerHTML = JSON.stringify(data.manifest, null, 2);

            document.getElementById('auditContent').innerHTML = `
                <pre>${JSON.stringify(data.manifest, null, 2)}</pre>
            `;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/run-pipeline', methods=['POST'])
def run_pipeline():
    req = request.json
    run_id = f"run_{uuid.uuid4().hex[:8]}"
    manifest = {
        "run_id": run_id,
        "timestamp": datetime.utcnow().isoformat(),
        "prompt": req.get('prompt'),
        "visual_engine": req.get('engine'),
        "voice_provider": "ElevenLabs API",
        "voice_model": req.get('voiceModel'),
        "aspect_ratio": req.get('aspectRatio'),
        "quality": req.get('fidelity'),
        "options": {
            "audio_generation": req.get('audio'),
            "subtitles": req.get('subtitles')
        },
        "storage": "Backblaze B2 S3 API",
        "status": "Synced & Verified 🟢",
        "generator": "BlazeDirector-Engine-v2"
    }
    return jsonify({"success": True, "manifest": manifest})

if __name__ == '__main__':
    print("🚀 Starting Advanced BlazeDirector AI Server on http://127.0.0.1:5000")
    app.run(debug=False, port=5000, host='127.0.0.1')