from flask import Flask, render_template, jsonify, request
import requests 
from datetime import datetime 
import json

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/stock', methods=['GET'])
def get_stock_info():
    ticker_symbol = request.args.get('ticker')
    if not ticker_symbol:
        return jsonify({"error": "Ticker not provided"}), 400
    
    api_key = "bXwlt0Z5awTN39an_O_Ypx0z1csCoH_1"
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    url = f"https://api.polygon.io/v2/aggs/ticker/{ticker_symbol}/range/1/day/2023-05-01/{current_date}?apiKey={api_key}"

    response = requests.get(url)

    data = json.loads(response.text)

    if not data:
        return jsonify({"error": "Cannot fetch data for given ticker"}), 404

    return jsonify(data)

@app.route('/option', methods=['GET'])
def first_alg():
    ticker_symbol = request.args.get('ticker')
    if not ticker_symbol:
        return jsonify({"error": "Ticker not provided"}), 400
    
    api_key = "bXwlt0Z5awTN39an_O_Ypx0z1csCoH_1"
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    url = f"https://api.polygon.io/v2/aggs/ticker/{ticker_symbol}/range/1/day/2023-05-01/{current_date}?apiKey={api_key}"

    response = requests.get(url)

    data = json.loads(response.text)

    if not data:
        return jsonify({"error": "Cannot fetch data for given ticker"}), 404
    
    decision = decide(data['results'])

    return jsonify({"decision": decision})

def decide(data):
    five_day_MA = calculate_MA([day['c'] for day in data], 5)
    twenty_day_MA = calculate_MA([day['c'] for day in data], 20)
    avg_volume_10_days = calculate_avg_volume([day['v'] for day in data], 10)

    if five_day_MA > twenty_day_MA and data[-1]['v'] > avg_volume_10_days:
        return "Buy"
    elif five_day_MA < twenty_day_MA and data[-1]['v'] > avg_volume_10_days:
        return "Sell"
    else:
        return "Hold"

def calculate_MA(prices, days):
    if len(prices) < days:
        return sum(prices) / len(prices)
    return sum(prices[-days:]) / days

def calculate_avg_volume(volumes, days):
    if len(volumes) < days:
        return sum(volumes) / len(volumes)
    return sum(volumes[-days:]) / days

if __name__ == '__main__':
    app.run(debug=True)