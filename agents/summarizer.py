from openai import OpenAI

def summarize_alerts(alerts):
    client = OpenAI(api_key="your_api_key")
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
    return summaries
