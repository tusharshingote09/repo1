import requests

def fetch_api_data(api_url):
    try:
        response = requests.get(api_url)
        response.raise_for_status() #Raise an error for bad status codes
        data = response.json() #Parse JSON response
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching API data:{e}")
        return None

#Example usage

api_url = "https://jsonplaceholder.typicode.com/posts"
api_data = fetch_api_data(api_url)
if api_data:
    print(api_data[:3]) #Print first 3 items
