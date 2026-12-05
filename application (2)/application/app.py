from flask import render_template, Flask 

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route('/scan')
def scan():
    return render_template('scan.html')

@app.route('/cve')
def cve():
    return render_template('cve.html')

@app.route('/logs')
def logs():
    return render_template('logs.html')