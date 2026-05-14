from flask import Flask, jsonify, render_template_string
import subprocess
import platform
import os
import psutil
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Системная информация Docker-контейнера</title>
    <style>
        body { font-family: monospace; margin: 40px; background: #1e1e2e; color: #cdd6f4; }
        .container { max-width: 900px; margin: 0 auto; }
        .card { background: #313244; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        h1 { color: #89b4fa; }
        h2 { color: #a6e3a1; font-size: 1.2em; }
        .info-row { margin: 8px 0; }
        .label { font-weight: bold; color: #f9e2af; }
        .value { color: #cdd6f4; }
        .highlight { background: #45475a; padding: 3px 6px; border-radius: 4px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>🐋 Docker контейнер - системная информация</h1>
            <div class="info-row"><span class="label">Имя контейнера (hostname):</span> <span class="value highlight">{{ hostname }}</span></div>
            <div class="info-row"><span class="label">Время сервера:</span> <span class="value">{{ time }}</span></div>
            <div class="info-row"><span class="label">OC (platform):</span> <span class="value">{{ platform }}</span></div>
            <div class="info-row"><span class="label">Процессор:</span> <span class="value">{{ processor }}</span></div>
            <div class="info-row"><span class="label">CPU ядер:</span> <span class="value">{{ cpu_count }}</span></div>
        </div>
        <div class="card">
            <h2>💾 Информация о памяти</h2>
            <div class="info-row"><span class="label">Всего RAM:</span> <span class="value">{{ total_ram }}</span></div>
            <div class="info-row"><span class="label">Доступно RAM:</span> <span class="value">{{ available_ram }}</span></div>
            <div class="info-row"><span class="label">Использовано %:</span> <span class="value">{{ ram_percent }}%</span></div>
        </div>
        <div class="card">
            <h2>📀 Информация о диске</h2>
            <div class="info-row"><span class="label">Всего (root):</span> <span class="value">{{ disk_total }}</span></div>
            <div class="info-row"><span class="label">Свободно (root):</span> <span class="value">{{ disk_free }}</span></div>
            <div class="info-row"><span class="label">Использовано %:</span> <span class="value">{{ disk_percent }}%</span></div>
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    hostname = os.uname().nodename
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    platform_info = platform.platform()
    processor = platform.processor() or "Unknown"
    cpu_count = os.cpu_count()
    
    # Информация о памяти
    mem = psutil.virtual_memory()
    total_ram = f"{mem.total // (1024**3)} GB"
    available_ram = f"{mem.available // (1024**3)} GB"
    ram_percent = mem.percent
    
    # Информация о диске
    disk = psutil.disk_usage('/')
    disk_total = f"{disk.total // (1024**3)} GB"
    disk_free = f"{disk.free // (1024**3)} GB"
    disk_percent = disk.percent
    
    return render_template_string(HTML_TEMPLATE,
        hostname=hostname,
        time=now,
        platform=platform_info,
        processor=processor,
        cpu_count=cpu_count,
        total_ram=total_ram,
        available_ram=available_ram,
        ram_percent=ram_percent,
        disk_total=disk_total,
        disk_free=disk_free,
        disk_percent=disk_percent
    )

@app.route('/api/info')
def api_info():
    return jsonify({
        "hostname": os.uname().nodename,
        "platform": platform.platform(),
        "cpu_count": os.cpu_count(),
        "memory": psutil.virtual_memory()._asdict(),
        "disk": psutil.disk_usage('/')._asdict()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)