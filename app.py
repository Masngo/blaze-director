from flask import Flask, render_template_string, jsonify, request
import uuid
import datetime

app = Flask(__name__)

# Embedded HTML/CSS/JS Frontend Template with Backblaze B2 Cloud Link
TEMPLATE = """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BlazeDirector AI Engine</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        dark: {
                            900: '#0b0f19',
                            800: '#111827',
                            700: '#1f2937',
                        }
                    }
                }
            }
        }
    </script>
</head>
<body class="bg-dark-900 text-gray-100 font-sans antialiased h-screen flex overflow-hidden">

    <!-- Sidebar Control Panel -->
    <aside class="w-80 bg-dark-800 border-r border-gray-800 flex flex-col justify-between p-6 overflow-y-auto">
        <div class="space-y-6">
            <div class="flex items-center space-x-3">
                <div class="p-2 bg-blue-600/20 text-blue-400 rounded-lg">
                    <i class="fas fa-clapperboard text-xl"></i>
                </div>
                <div>
                    <h1 class="font-bold text-lg tracking-wide">BlazeDirector</h1>
                    <p class="text-xs text-gray-400">Backblaze Hackathon Edition</p>
                </div>
            </div>

            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">Generation Engine</label>
                    <select class="w-full bg-dark-900 border border-gray-700 rounded-lg p-2.5 text-sm text-gray-200 focus:outline-none focus:border-blue-500">
                        <option>Genblaze MultiModel (Default)</option>
                        <option>OpenAI DALL-E 3</option>
                        <option>Stable Diffusion XL Turbo</option>
                    </select>
                </div>

                <div>
                    <label class="block text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">ElevenLabs Voice Model</label>
                    <select class="w-full bg-dark-900 border border-gray-700 rounded-lg p-2.5 text-sm text-gray-200 focus:outline-none focus:border-blue-500">
                        <option>Adam (Deep, Authoritative)</option>
                        <option>Rachel (Cinematic Narration)</option>
                        <option>Antoni (Dynamic Trailer)</option>
                    </select>
                </div>

                <div>
                    <label class="block text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">Cinematic Aspect Ratio</label>
                    <select class="w-full bg-dark-900 border border-gray-700 rounded-lg p-2.5 text-sm text-gray-200 focus:outline-none focus:border-blue-500">
                        <option>2.39:1 (Anamorphic Wide)</option>
                        <option>16:9 (Standard HD)</option>
                        <option>9:16 (Vertical Short)</option>
                    </select>
                </div>

                <div>
                    <label class="block text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">Generation Fidelity</label>
                    <select class="w-full bg-dark-900 border border-gray-700 rounded-lg p-2.5 text-sm text-gray-200 focus:outline-none focus:border-blue-500">
                        <option>Cinematic 4K</option>
                        <option>1080p Ultra Performance</option>
                    </select>
                </div>
            </div>
        </div>

        <!-- Infrastructure Status & Cloud Link -->
        <div class="mt-6 pt-4 border-t border-gray-800">
            <div class="p-4 bg-dark-900/50 rounded-xl border border-gray-800">
                <div class="flex items-center justify-between mb-2">
                    <span class="text-xs font-semibold text-gray-400 uppercase tracking-wider">Infrastructure Status</span>
                    <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-green-500/10 text-green-400">
                        <span class="w-1.5 h-1.5 mr-1.5 bg-green-400 rounded-full animate-pulse"></span>
                        Live
                    </span>
                </div>
                <div class="space-y-1.5 text-sm">
                    <div class="flex items-center text-gray-300">
                        <i class="fas fa-database text-blue-400 mr-2"></i>
                        <span>Storage: Backblaze B2</span>
                    </div>
                    <div class="text-xs text-gray-500 pl-5">Bucket: blaze-bucket</div>
                    <div class="text-xs text-green-400 pl-5">Status: Secure & Active</div>
                </div>
                
                <!-- Cloud Link Button -->
                <div class="mt-4 pt-3 border-t border-gray-800">
                    <a href="https://secure.backblaze.com/b2_buckets.htm" target="_blank" class="w-full flex items-center justify-center px-3 py-2 text-xs font-medium text-white bg-blue-600 hover:bg-blue-500 rounded-lg transition-all duration-200 shadow-lg shadow-blue-600/20">
                        <i class="fas fa-cloud-upload-alt mr-1.5"></i> Manage Cloud Bucket
                    </a>
                </div>
            </div>
        </div>
    </aside>

    <!-- Main Workspace -->
    <main class="flex-1 flex flex-col bg-dark-900 overflow-y-auto">
        <header class="h-16 border-b border-gray-800 flex items-center justify-between px-8 bg-dark-800/50 backdrop-blur">
            <div>
                <h2 class="text-xl font-bold flex items-center gap-2">
                    <i class="fas fa-film text-blue-500"></i> BlazeDirector AI Engine
                </h2>
                <p class="text-xs text-gray-400">Autonomous Cinematic Storyboard & ElevenLabs Voice Orchestration powered by Backblaze B2</p>
            </div>
        </header>

        <div class="p-8 max-w-5xl mx-auto w-full">
            <!-- Tabs Navigation -->
            <div class="flex space-x-4 border-b border-gray-800 pb-4 mb-6">
                <button class="px-4 py-2 bg-blue-600/10 text-blue-400 border border-blue-500/30 rounded-lg font-medium text-sm flex items-center gap-2">
                    <i class="fas fa-wand-magic-sparkles"></i> Storyboard Studio
                </button>
                <button class="px-4 py-2 text-gray-400 hover:text-gray-200 rounded-lg font-medium text-sm flex items-center gap-2">
                    <i class="fas fa-folder-open"></i> Asset Vault (B2)
                </button>
                <button class="px-4 py-2 text-gray-400 hover:text-gray-200 rounded-lg font-medium text-sm flex items-center gap-2">
                    <i class="fas fa-shield-halved"></i> Provenance & Audit
                </button>
            </div>

            <!-- Studio Form -->
            <div class="bg-dark-800 border border-gray-800 rounded-2xl p-6 shadow-xl space-y-6">
                <div>
                    <label class="block text-sm font-semibold text-gray-300 mb-2">
                        <i class="fas fa-file-lines text-blue-400 mr-2"></i> Scene Script & Narration Prompt
                    </label>
                    <textarea rows="5" class="w-full bg-dark-900 border border-gray-700 rounded-xl p-4 text-sm text-gray-200 focus:outline-none focus:border-blue-500" placeholder="Enter your cinematic script or voiceover dialogue...">A futuristic cyberpunk courier riding a custom neon-lit motorcycle through rain-slicked Tokyo streets at midnight, cinematic lighting, anamorphic lens flare.</textarea>
                </div>

                <div class="flex items-center justify-between pt-2">
                    <div class="flex items-center space-x-4">
                        <label class="flex items-center space-x-2 text-sm text-gray-300 cursor-pointer">
                            <input type="checkbox" checked class="rounded bg-dark-900 border-gray-700 text-blue-600 focus:ring-blue-500">
                            <span>Generate ElevenLabs Voice/FX</span>
                        </label>
                        <label class="flex items-center space-x-2 text-sm text-gray-300 cursor-pointer">
                            <input type="checkbox" class="rounded bg-dark-900 border-gray-700 text-blue-600 focus:ring-blue-500">
                            <span>Burn Subtitles</span>
                        </label>
                    </div>

                    <button onclick="executePipeline()" class="px-6 py-3 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-medium rounded-xl shadow-lg shadow-blue-600/20 transition-all flex items-center gap-2">
                        <i class="fas fa-bolt"></i> Execute Pipeline with ElevenLabs
                    </button>
                </div>

                <div id="status-box" class="hidden mt-4 p-4 bg-dark-900 rounded-xl border border-gray-700 text-sm text-gray-300">
                    <div class="flex items-center gap-2 text-blue-400 font-medium mb-1">
                        <i class="fas fa-spinner fa-spin"></i> Pipeline Running...
                    </div>
                    <p id="status-text" class="text-xs text-gray-400">Initializing multi-modal nodes and syncing with Backblaze B2...</p>
                </div>
            </div>
        </div>
    </main>

    <script>
        function executePipeline() {
            const box = document.getElementById('status-box');
            box.classList.remove('hidden');
            fetch('/run-pipeline', { method: 'POST' })
                .then(res => res.json())
                .then(data => {
                    document.getElementById('status-text').innerHTML = `<span class="text-green-400 font-semibold">Success! Run ID:</span> ${data.run_id} synced to Backblaze B2.`;
                });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(TEMPLATE)

@app.route('/run-pipeline', methods=['POST'])
def run_pipeline():
    run_id = str(uuid.uuid4())[:8]
    return jsonify({"status": "completed", "run_id": run_id, "timestamp": str(datetime.datetime.now())})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)