import requests
import json

url = "https://mcp.novusai.us/chat/fine_tuned"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer supersecret123",
}

payload = {
    "systemprompt": (
        "Always respond in GitHub-Flavored Markdown. Use headings, bullets, and tables. "
        "Do not wrap the whole response in a code block."
    ),
    "input": (
        "You are an investment analyst.\n"
        "Write a polished Investment Brief strictly from the content below.\n"
        "Output only GitHub-Flavored Markdown (no code fences around the entire response).\n"
        "Start with \"# Investment Brief\". Use \"##\" section headers: Introduction, Project Highlights, "
        "Investment Highlights, Financial Projections, Target Market, Next Steps.\n"
        "Use bullet lists and tables where helpful; keep it concise.\n\n"
        "<content>\nVrindavan Township, a divine-inspired residential community in Sancoale, Goa, "
        "offers a unique blend of spiritual heritage and modern luxury. This project, by Zuari Infinity Private Limited, "
        "spans 72,437 sq m with a built-up area of 108,655 sq m across four phases.\n</content>\n\n"
        "Investment Brief:"
    )
}

print("🔹 Sending request...")
resp = requests.post(url, headers=headers, json=payload, timeout=180)

print(f"🔹 Status: {resp.status_code}")
if resp.status_code != 200:
    print(resp.text)
else:
    try:
        data = resp.json()
        print("\n✅ Response:\n")
        print(data.get("reply", json.dumps(data, indent=2)))
    except json.JSONDecodeError:
        print(resp.text)

