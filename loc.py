from geopy.geocoders import Nominatim

geolocator=Nominatim(user_agent='geoapiExercise')

place=input("Enter Place Name: ")
location=geolocator.geocode(place)

data=location.raw
loc_data=data['display_name']
print('full location')
print(loc_data)
print("Zip Code : ",loc_data[-2])