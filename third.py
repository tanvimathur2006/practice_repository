# import requests
# def weather_data(city):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=41b0690b0e2719ad6e673a4da597328a&units=metric"
#     try:
#         response = requests.get(url)
#         response.raise_for_status()
#         data = response.json()
#         print(data['main']['temp'])
#     except requests.exceptions.RequestException as e:
#         print(e)

# city= input("enter city name: ")
# weather_data(city)

import pywhatkit

pywhatkit.sendwhatmsg("+917023101461","hi",11,22)