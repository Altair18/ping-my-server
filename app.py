from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    status = None
    if request.method == "POST":
        url = request.form.get("url")
        if not url.startswith("http"):
            url = "http://" + url
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                status = f"✅ {url} is ONLINE"
            else:
                status = f"⚠️ {url} returned status code {response.status_code}"
        except Exception as e:
            status = f"❌ {url} seems OFFLINE. Error: {str(e)}"
    return render_template("index.html", status=status)

if __name__ == "__main__":
    app.run(debug=True)
