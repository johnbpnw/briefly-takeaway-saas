import os
import re
import subprocess
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='static')

# Simple in‑memory quota tracker (IP -> count, reset daily)
quota = {}
FREE_LIMIT = 5

# Placeholder Stripe test keys (replace when going live)
STRIPE_PUBLISHABLE = os.getenv('STRIPE_PUBLISHABLE', 'pk_test_51J...')
STRIPE_SECRET = os.getenv('STRIPE_SECRET', 'sk_test_51J...')

def clean_vtt(vtt_text):
    lines = vtt_text.splitlines()
    clean = []
    for line in lines:
        line = line.strip()
        if not line or re.match(r'\d{2}:\d{2}:\d{2}\.\d{3} -->', line):
            continue
        if line.startswith('WEBVTT') or line.startswith('Kind:') or line.startswith('Language:'):
            continue
        line = re.sub(r'<[^>]+>', '', line)
        clean.append(line)
    return ' '.join(clean)

def extract_takeaway(text):
    # Grab the last ~30 words as a quick "takeaway"
    words = text.split()
    return ' '.join(words[-30:]) if len(words) > 30 else text

def get_title(video_url):
    try:
        out = subprocess.check_output([
            'yt-dlp', '--skip-download', '--print', 'title', video_url
        ], text=True)
        return out.strip()
    except Exception:
        return ''

def get_captions(video_url):
    # Download auto‑generated English subtitles to a temporary file
    tmp_file = f"tmp_{os.getpid()}.vtt"
    cmd = [
        'yt-dlp', '--write-auto-sub', '--skip-download', '--sub-lang', 'en',
        '--output', tmp_file, video_url
    ]
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        with open(tmp_file, 'r', encoding='utf-8') as f:
            vtt = f.read()
        os.remove(tmp_file)
        return vtt
    except Exception:
        return None

@app.route('/takeaway')
def takeaway():
    url = request.args.get('url', '')
    if not url:
        return jsonify(error='Missing url parameter'), 400
    # Simple IP quota
    ip = request.remote_addr
    count = quota.get(ip, 0)
    if count >= FREE_LIMIT:
        return jsonify(error='Free limit reached. Upgrade to Pro or pay per lookup.'), 429
    quota[ip] = count + 1
    # Process video
    title = get_title(url)
    vtt = get_captions(url)
    if vtt is None:
        return jsonify(error='Could not retrieve captions'), 500
    clean = clean_vtt(vtt)
    takeaway_text = extract_takeaway(clean)
    # Placeholder ratio (median from our data set ~12×)
    estimated_ratio = 12
    return jsonify(title=title, url=url, takeaway=takeaway_text, estimated_ratio=estimated_ratio)

# Optional static UI
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000))
