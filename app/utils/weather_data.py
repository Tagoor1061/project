import requests
import json
from datetime import datetime, timedelta
import time
from typing import Dict, List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WeatherDataProcessor:
    """Class to handle weather data fetching and processing for Andhra Pradesh"""
    
    # WeatherAPI.com API key (from existing viewmap implementation)
    API_KEY = "a9e9a641e0fc42bf939163920250808"
    
    # Major cities in Andhra Pradesh with coordinates
    AP_CITIES = {
        "Guntur": {"lat": 16.3067, "lon": 80.4365},
        "Vijayawada": {"lat": 16.5062, "lon": 80.6480},
        "Visakhapatnam": {"lat": 17.6868, "lon": 83.2185},
        "Amaravati": {"lat": 16.5720, "lon": 80.3570},
        "Tirupati": {"lat": 13.6288, "lon": 79.4192}
    }
    
    # Cache for weather data (in-memory storage)
    weather_cache = {}
    cache_expiry = timedelta(minutes=30)  # Cache data for 30 minutes
    
    @classmethod
    def fetch_weather_data(cls, city: str) -> Optional[Dict]:
        """Fetch weather data for a specific city from WeatherAPI.com"""
        if city not in cls.AP_CITIES:
            logger.error(f"City {city} not found in Andhra Pradesh cities list")
            return None
        
        coords = cls.AP_CITIES[city]
        url = f"https://api.weatherapi.com/v1/current.json?key={cls.API_KEY}&q={coords['lat']},{coords['lon']}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Format the weather data
            formatted_data = cls._format_weather_data(data, city)
            
            # Update cache
            cls.weather_cache[city] = {
                "data": formatted_data,
                "timestamp": datetime.now()
            }
            
            logger.info(f"Weather data fetched successfully for {city}")
            return formatted_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching weather data for {city}: {e}")
            return cls._get_fallback_data(city)
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing weather data for {city}: {e}")
            return cls._get_fallback_data(city)
    
    @classmethod
    def _format_weather_data(cls, raw_data: Dict, city: str) -> Dict:
        """Format raw weather API response into standardized format"""
        current = raw_data.get('current', {})
        location = raw_data.get('location', {})
        
        return {
            "location": city,
            "temperature": current.get('temp_c'),
            "humidity": current.get('humidity'),
            "wind_speed": current.get('wind_kph'),
            "wind_direction": current.get('wind_dir'),
            "condition": current.get('condition', {}).get('text'),
            "pressure": current.get('pressure_mb'),
            "precipitation": current.get('precip_mm'),
            "visibility": current.get('vis_km'),
            "uv_index": current.get('uv'),
            "last_updated": location.get('localtime'),
            "timestamp": datetime.now().isoformat()
        }
    
    @classmethod
    def _get_fallback_data(cls, city: str) -> Dict:
        """Provide fallback data when API is unavailable"""
        return {
            "location": city,
            "temperature": 28.5,
            "humidity": 65,
            "wind_speed": 12.3,
            "wind_direction": "NE",
            "condition": "Partly Cloudy",
            "pressure": 1013,
            "precipitation": 0,
            "visibility": 10,
            "uv_index": 6,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "timestamp": datetime.now().isoformat(),
            "is_fallback": True
        }
    
    @classmethod
    def get_cached_weather(cls, city: str) -> Optional[Dict]:
        """Get weather data from cache if available and not expired"""
        if city in cls.weather_cache:
            cached_data = cls.weather_cache[city]
            if datetime.now() - cached_data['timestamp'] < cls.cache_expiry:
                return cached_data['data']
        return None
    
    @classmethod
    def get_all_ap_weather(cls) -> List[Dict]:
        """Get weather data for all Andhra Pradesh cities"""
        weather_data = []
        
        for city in cls.AP_CITIES:
            # Check cache first
            cached_data = cls.get_cached_weather(city)
            if cached_data:
                weather_data.append(cached_data)
            else:
                # Fetch fresh data
                data = cls.fetch_weather_data(city)
                if data:
                    weather_data.append(data)
        
        return weather_data
    
    @classmethod
    def get_weather_summary(cls) -> Dict:
        """Get summary of weather across Andhra Pradesh"""
        all_data = cls.get_all_ap_weather()
        
        if not all_data:
            return {"error": "No weather data available"}
        
        # Calculate averages
        temps = [data['temperature'] for data in all_data if data.get('temperature') is not None]
        humidities = [data['humidity'] for data in all_data if data.get('humidity') is not None]
        
        return {
            "total_cities": len(all_data),
            "avg_temperature": sum(temps) / len(temps) if temps else None,
            "avg_humidity": sum(humidities) / len(humidities) if humidities else None,
            "cities_data": all_data,
            "timestamp": datetime.now().isoformat()
        }

# Utility function for easy access
def get_ap_weather_data():
    """Convenience function to get all AP weather data"""
    return WeatherDataProcessor.get_all_ap_weather()

def get_weather_summary():
    """Convenience function to get weather summary"""
    return WeatherDataProcessor.get_weather_summary()
