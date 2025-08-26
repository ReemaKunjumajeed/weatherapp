from django.shortcuts import render
import requests

def index(request):
    city = request.GET.get('city')
    weather = {}
    image_url = ""

    if city:
        # Weather API
        api_key = "95f5dc24154b40e3bf9100033250108"  
        url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            weather = {
                'city': data['location']['name'],
                'region': data['location']['region'],
                'country': data['location']['country'],
                'localtime': data['location']['localtime'],   # Live date & time

                # Current weather
                'temperature': data['current']['temp_c'],
                'feelslike': data['current']['feelslike_c'],
                'condition': data['current']['condition']['text'],
                'icon': data['current']['condition']['icon'],

                # Extra details
                'humidity': data['current']['humidity'],
                'wind_speed': data['current']['wind_kph'],
                'wind_dir': data['current']['wind_dir'],
                'pressure': data['current']['pressure_mb'],
                'uv_index': data['current']['uv'],
                'visibility': data['current']['vis_km'],
                'cloud': data['current']['cloud'],
            }

        # Unsplash API for city image
        unsplash_access_key = "wV8AX4lOUn2-W0eFKxeHBWovHhVTReD-pjXpb1hQQZs"
        unsplash_url = f"https://api.unsplash.com/search/photos?query={city}&client_id={unsplash_access_key}&per_page=1"
        image_response = requests.get(unsplash_url)

        if image_response.status_code == 200:
            image_data = image_response.json()
            if image_data['results']:
                image_url = image_data['results'][0]['urls']['regular']

    return render(request, 'weatherapp/index.html', {'weather': weather, 'image_url': image_url})
