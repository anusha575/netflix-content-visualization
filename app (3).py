from flask import Flask

app = Flask(__name__, static_folder='.', template_folder='.')

@app.route('/')
def home():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
