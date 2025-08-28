from flask import Blueprint, render_template, request, jsonify
import requests
import os
import logging

bp = Blueprint('news', __name__, url_prefix='/news')

@bp.route('/')
def news():
    return render_template('news.html')

@bp.route('/fetch', methods=['GET'])
def fetch_news():
    # GDELT API endpoint
    url = "https://api.gdeltproject.org/api/v2/doc/doc"
    params = {
        'query': f'"{request.args.get("query", "")}"', 
        'mode': 'artlist',
        'maxrecords': 100,
        'format': 'json'
    }
    
    logging.debug(f"Fetching news with params: {params}")
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        logging.debug(f"Response from GDELT API: {response.json()}")
        return jsonify(response.json())
    else:
        logging.error(f"Failed to fetch data from GDELT API: {response.status_code}")
        return jsonify({'error': 'Failed to fetch data from GDELT API'}), response.status_code
