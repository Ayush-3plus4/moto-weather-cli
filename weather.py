import urllib.request
import urllib.parse

print("🏍️  Moto Trip Weather Checker 🏍️\n")
city = input("Where are you riding to? (e.g., Ooty, Goa, Nandi Hills): ")

# Clean up the city name for the URL (replaces spaces with +)
formatted_city = urllib.parse.quote(city)
# The '?1' tells the service to just give us today and tomorrow's forecast
url = f"https://wttr.in/{formatted_city}?1"

try:
    # We have to trick the server into thinking we are a terminal, not a Python script!
    req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.68.0'})
    response = urllib.request.urlopen(req)
    weather_data = response.read().decode('utf-8')
    
    print("\nHere are the current road and weather conditions:")
    print(weather_data)
except Exception as e:
    print("\n❌ Couldn't fetch the weather. Check your internet connection or the city name!")
