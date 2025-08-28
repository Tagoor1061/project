# Weather Data Extraction System for Andhra Pradesh

## Implementation Steps:

1. [x] Create weather data utility module (app/utils/weather_data.py)
2. [x] Create weather route blueprint (app/routes/weather.py)
3. [x] Register weather blueprint in app/__init__.py
4. [x] Create weather display template (templates/weather.html)
5. [x] Create JavaScript for automatic updates (static/js/weather.js)
6. [ ] Test the implementation
7. [ ] Verify automatic data fetching functionality

## Features to Implement:
- [x] Automatic weather data fetching for 5 major AP cities
- [x] Structured JSON data formatting
- [x] Real-time updates every 30 minutes
- [x] Error handling and fallback data
- [x] Clean, user-friendly interface

## Testing Instructions:
1. Run the Flask application
2. Navigate to /weather route
3. Test API endpoints:
   - /api/weather - Get all cities data
   - /api/weather?city=Guntur - Get specific city data
   - /api/weather/summary - Get weather summary
   - /api/weather/cities - Get available cities list
   - /api/weather/refresh - Force refresh data

## Cities Covered:
- Guntur (16.3067, 80.4365)
- Vijayawada (16.5062, 80.6480)
- Visakhapatnam (17.6868, 83.2185)
- Amaravati (16.5720, 80.3570)
- Tirupati (13.6288, 79.4192)

## API Integration:
- Uses WeatherAPI.com with existing API key
- Automatic fallback data when API is unavailable
- 30-minute caching for performance
