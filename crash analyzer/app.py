from flask import Flask, render_template_string

from crash_collector import collect_events
from preprocessing.normalizer import normalize_log
from preprocessing.feature_extractor import extract_features
from diagnosis.rule_engine import diagnose
from diagnosis.ai_engine import ai_diagnose
from diagnosis.confidence import confidence_score

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI-Based Windows Crash Diagnosis System</title>
    <style>
        body { font-family: Arial; background: #eef2f5; }
        h2 { text-align: center; }
        .card {
            background: white;
            margin: 20px auto;
            padding: 15px;
            width: 90%;
            border-radius: 8px;
            box-shadow: 0 0 10px #bbb;
        }
        .label { font-weight: bold; }
    </style>
</head>
<body>

<h2>AI-Based Windows Application Crash Detection & Diagnosis</h2>

{% for c in crashes %}
<div class="card">
    <div><span class="label">Application Source:</span> {{ c.source }}</div>
    <div><span class="label">Event ID:</span> {{ c.event_id }}</div>
    <div><span class="label">Time:</span> {{ c.time }}</div>

    <hr>

    <div><span class="label">Normalized Log Tokens:</span> {{ c.normalized }}</div>
    <br>
    <div><span class="label">Baseline Diagnosis:</span> {{ c.baseline }}</div>
    <div><span class="label">AI-Based Diagnosis:</span> {{ c.proposed }}</div>
    <div><span class="label">Confidence Score:</span> {{ c.confidence }}</div>
</div>
{% endfor %}

</body>
</html>
"""

@app.route("/")
def dashboard():
    crashes = collect_events(limit=15)
    results = []

    for crash in crashes:
        normalized = normalize_log(crash)
        features = extract_features(crash)

        crash.update({
            "normalized": normalized,
            "baseline": diagnose(features),
            "proposed": ai_diagnose(features, normalized),
            "confidence": confidence_score(features)
        })

        results.append(crash)

    return render_template_string(HTML, crashes=results)

if __name__ == "__main__":
    app.run(debug=True)
