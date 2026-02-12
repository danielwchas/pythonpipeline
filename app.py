from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Matrix Rain</title>
    <style>
        body { margin: 0; background: black; overflow: hidden; }
        canvas { display: block; }
    </style>
</head>
<body>
    <canvas id="q"></canvas>
    <script>
        const q = document.getElementById('q');
        const s = window.screen;
        const w = q.width = s.width;
        const h = q.height = s.height;
        const p = Array(256).fill(1);
        const ctx = q.getContext("2d");

        function draw() {
            ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
            ctx.fillRect(0, 0, w, h);
            ctx.fillStyle = "rgba(255, 255, 255, 1)";
            ctx.font = "10pt monospace";

            p.forEach((v, i) => {
                const r = Math.random();
                const char = String.fromCharCode(Math.floor(2720 + r * 33));
                ctx.fillText(char, i * 10, v);
                p[i] = v > 768 + r * 1e4 ? 0 : v + 10;
            });
        }
        setInterval(draw, 33);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/health')
def health():
    return {"status": "healthy"}, 200
    
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))