from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    # Bu basit kod, sistemimizin çalışıp çalışmadığını test edecek.
    return "CI/CD Pipeline is working perfectly! - SWE324 Project"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)