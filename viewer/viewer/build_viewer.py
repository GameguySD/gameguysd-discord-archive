import os
import csv
import json
import html

BASE = os.path.dirname(os.path.abspath(__file__))

CHANNELS = os.path.join(BASE, "..", "channels.json")
MESSAGES = os.path.join(BASE, "..", "messages")
OUTPUT = os.path.join(BASE, "channels")

os.makedirs(OUTPUT, exist_ok=True)

with open(CHANNELS, "r", encoding="utf-8") as f:
    channels = json.load(f)

for channel_id, channel_name in channels.items():

    csv_path = os.path.join(
        MESSAGES,
        "c" + channel_id,
        "messages.csv"
    )

    if not os.path.exists(csv_path):
        print("Missing:", channel_name)
        continue

    filename = channel_name.replace(" ", "-") + ".html"

    out_path = os.path.join(
        OUTPUT,
        filename
    )

    messages = []

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            timestamp = html.escape(row.get("Timestamp", ""))
            content = html.escape(row.get("Contents", ""))

            messages.append(
                f"""
<div class="message">
    <div class="timestamp">{timestamp}</div>
    <div class="content">{content}</div>
</div>
"""
            )

    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">

<title>#{html.escape(channel_name)}</title>

<style>
body {{
    font-family: Arial, sans-serif;
    background: #202225;
    color: #dcddde;
    margin: 20px;
}}

h1 {{
    color: white;
}}

.message {{
    padding: 10px;
    border-bottom: 1px solid #333;
}}

.timestamp {{
    color: #888;
    font-size: 12px;
    margin-bottom: 4px;
}}

.content {{
    white-space: pre-wrap;
    word-wrap: break-word;
}}
</style>

</head>

<body>

<h1>#{html.escape(channel_name)}</h1>

{"".join(messages)}

</body>
</html>
"""

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page)

    print(f"Generated #{channel_name}")

print("Done!")