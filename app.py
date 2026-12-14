import os
from openai import OpenAI
from flask import Flask, request, jsonify, render_template_string

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

app = Flask(__name__)

HTML = """
<html><body style="font-family:Arial; text-align:center; padding:30px; direction:rtl">
<h1>اسألني أي شي 🤖</h1>
<input id="q" style="width:80%; padding:12px; font-size:18px" placeholder="اكتب سؤالك هون...">
<br><br>
<button onclick="ask()" style="padding:12px 30px; font-size:18px">اسأل</button>
<p id="a" style="font-size:20px; margin-top:30px"></p>
<script>
async function ask(){
  let q = document.getElementById('q').value;
  document.getElementById('a').innerText = 'عم فكر...';
  let r = await fetch('/ask', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({q:q})});
  let d = await r.json();
  document.getElementById('a').innerText = d.answer;
}
</script>
</body></html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/ask', methods=['POST'])
def ask():
    q = request.json.get('q')
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": q}]
    )
    return jsonify({"answer": response.choices[0].message.content})

import os
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
