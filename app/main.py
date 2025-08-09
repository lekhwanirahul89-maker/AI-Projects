from flask import Flask, render_template, request
from vba_generator import generate_vba_code

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def index():
    return render_template('index.html', vba_code=None)

@app.route('/generate', methods=['POST'])
def generate():
    prompt = request.form['prompt']
    vba_code = generate_vba_code(prompt)
    return render_template('index.html', vba_code=vba_code)

if __name__ == '__main__':
    app.run(debug=True)
