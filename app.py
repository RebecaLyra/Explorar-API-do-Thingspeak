import json
from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

THINGSPEAK_CHANNEL_ID = '2943258'
THINGSPEAK_API_KEY = 'G3BDQS6I5PRGFEWR' 
THINGSPEAK_API_URL = f'https://api.thingspeak.com/channels/{THINGSPEAK_CHANNEL_ID}/feeds.json'

@app.route('/')
def index():
    """Renderiza a página HTML principal do dashboard."""
    return render_template('index.html')

@app.route('/get_data')
def get_data():
    """Busca os dados do ThingSpeak e os retorna como JSON."""
    try:
        results = request.args.get('results', 100)
        
        params = {
            'api_key': THINGSPEAK_API_KEY,
            'results': results
        }
        
        response = requests.get(THINGSPEAK_API_URL, params=params)
        response.raise_for_status()  
        
        data = response.json()
        
        with open('thingspeak_data.json', 'w') as f:
            json.dump(data, f, indent=4)
            
        return jsonify(data)

    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500
    except Exception as e:
        return jsonify({'error': f'Ocorreu um erro inesperado: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)