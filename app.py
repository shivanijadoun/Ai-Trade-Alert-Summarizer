from flask import Flask, jsonify, request
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key="API key")  



@app.route('/')
def home():
    return "✅ Flask server is running successfully!"


@app.route('/summarize', methods=['POST'])
def summarize_alerts():
    data = request.json
    alerts = data.get("alerts", [])
    summaries = []

    for alert in alerts:
        prompt = f"Summarize this trade alert: {alert['description']}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        summaries.append({
            "alert_id": alert["alert_id"],
            "summary": response.choices[0].message.content.strip()
        })

    return jsonify(summaries)


if __name__ == '__main__':
    app.run(debug=True)


