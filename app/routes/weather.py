from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required
from app.utils.weather_data import get_ap_weather_data, get_weather_summary, WeatherDataProcessor
import json
from datetime import datetime

bp = Blueprint('weather', __name__)

@bp.route('/weather')
@login_required
def weather_dashboard():
    """Main weather dashboard showing all Andhra Pradesh cities"""
    weather_data = get_ap_weather_data()
    return render_template('weather.html', weather_data=weather_data)

@bp.route('/api/weather')
def api_weather():
    """API endpoint to get weather data in JSON format"""
    city = request.args.get('city')
    
    if city:
        # Get weather for specific city
        data = WeatherDataProcessor.fetch_weather_data(city)
        if data:
            return jsonify(data)
        else:
            return jsonify({"error": f"Weather data not available for {city}"}), 404
    else:
        # Get weather for all AP cities
        data = get_ap_weather_data()
        return jsonify(data)

@bp.route('/api/weather/summary')
def api_weather_summary():
    """API endpoint to get weather summary"""
    summary = get_weather_summary()
    return jsonify(summary)

@bp.route('/api/weather/cities')
def api_weather_cities():
    """API endpoint to get list of available cities"""
    cities = list(WeatherDataProcessor.AP_CITIES.keys())
    return jsonify({
        "cities": cities,
        "total": len(cities),
        "timestamp": datetime.now().isoformat()
    })

@bp.route('/weather/<city>')
@login_required
def weather_city(city):
    """Weather page for a specific city"""
    if city not in WeatherDataProcessor.AP_CITIES:
        return render_template('weather.html', error=f"City '{city}' not found")
    
    data = WeatherDataProcessor.fetch_weather_data(city)
    return render_template('weather_city.html', weather_data=data, city=city)

@bp.route('/api/weather/refresh')
@login_required
def refresh_weather():
    """Force refresh weather data (clear cache and fetch fresh data)"""
    WeatherDataProcessor.weather_cache.clear()
    data = get_ap_weather_data()
    return jsonify({
        "message": "Weather data refreshed successfully",
        "data": data,
        "timestamp": datetime.now().isoformat()
    })
