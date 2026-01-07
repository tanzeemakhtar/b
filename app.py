from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    return f"Hello {name}"

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory("files", filename)
    
if __name__ == "__main__":
    app.run(debug=True)
