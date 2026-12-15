from flask import Flask

import utils.transport
import utils.session
app = Flask(__name__)

@app.route('/')
def home():
    return "CI/CD Demo Successful 🚀 hello everyone"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

