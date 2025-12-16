import requests
from typing import List, Dict, Any, Optional

BASE_URL = "https://api.openbrewerydb.org/v1/breweries"

def search_breweries(query: str) -> List[Dict[str, Any]]:
    """
    Search for breweries by name using a query string.
    """
    try:
        response = requests.get(f"{BASE_URL}/search", params={"query": query}, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return [{"error": str(e)}]

def get_breweries_by_city(city: str) -> List[Dict[str, Any]]:
    """
    List breweries in a specific city.
    """
    try:
        response = requests.get(BASE_URL, params={"by_city": city, "per_page": 10}, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return [{"error": str(e)}]

def get_random_brewery() -> List[Dict[str, Any]]:
    """
    Fetch a random brewery to discover something new.
    """
    try:
        response = requests.get(f"{BASE_URL}/random", params={"size": 1}, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return [{"error": str(e)}]

def filter_breweries_by_type(type_name: str, city: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Filter breweries by type (e.g., micro, nano, regional, brewpub).
    Optionally filter by city as well.
    """
    params = {"by_type": type_name, "per_page": 10}
    if city:
        params["by_city"] = city
        
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return [{"error": str(e)}]

