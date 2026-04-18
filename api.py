import requests
def get_real_distance(coord1, coord2):
    lon1, lat1 = coord1[1], coord1[0]
    lon2, lat2 = coord2[1], coord2[0]
    url = f"http://router.project-osrm.org/route/v1/foot/{lon1},{lat1};{lon2},{lat2}?overview=false"
    try:
        response = requests.get(url)
        data = response.json()
        distance = data["routes"][0]["distance"]
        duration = data["routes"][0]["duration"]
        return distance, duration
    except:
        return None, None