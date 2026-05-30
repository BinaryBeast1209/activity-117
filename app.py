from flask import Flask, render_template, request, jsonify
from hcaptcha import hCaptcha
import os

app = Flask(__name__)

# hCaptcha secret key
hcaptcha_secret = os.environ.get('HCAPTCHA_SECRET')

# Initialize hCaptcha
hcaptcha = hCaptcha(hcaptcha_secret)

# Route for the main page
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

# Route for the generate page
@app.route('/generate', methods=['POST'])
def generate():
    # Get the hCaptcha token from the request
    token = request.form.get('h-captcha-token')
    if not token:
        return jsonify({'error': 'Missing hCaptcha token'}), 400
    # Verify the hCaptcha token
    try:
        hcaptcha.verify(token)
    except Exception as e:
        return jsonify({'error': 'Invalid hCaptcha token'}), 400
    # If the token is valid, run the AI generation
    # Replace this with your AI generation code
    return jsonify({'message': 'AI generation successful'})

if __name__ == '__main__':
    app.run(debug=True)