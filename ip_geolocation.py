import requests
import json
import sys

def test_connection():
    """Test la connexion internet"""
    try:
        response = requests.get('https://www.google.com', timeout=5)
        return True
    except:
        return False

def get_ip_geolocation(ip_address):
    """
    Obtient des informations de géolocalisation approximatives pour une IP
    IMPORTANT: Ce script est à des fins éducatives uniquement
    """
    print(f"Tentative de géolocalisation pour l'IP: {ip_address}")
    
    try:
        # Essai avec différentes APIs
        apis = [
            f"http://ip-api.com/json/{ip_address}",
            f"https://ipapi.co/{ip_address}/json/",
            f"http://www.geoplugin.net/json.gp?ip={ip_address}"
        ]
        
        for i, url in enumerate(apis):
            try:
                print(f"Essai API #{i+1}...")
                response = requests.get(url, timeout=10)
                print(f"Status code: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"Données reçues: {data}")
                    
                    # Traitement selon l'API
                    if 'ip-api.com' in url and data.get('status') == 'success':
                        return format_ipapi_data(data)
                    elif 'ipapi.co' in url and 'error' not in data:
                        return format_ipapico_data(data)
                    elif 'geoplugin' in url:
                        return format_geoplugin_data(data)
                        
            except requests.exceptions.RequestException as e:
                print(f"Erreur API #{i+1}: {e}")
                continue
                
        return {'Erreur': 'Toutes les APIs ont échoué'}
            
    except Exception as e:
        return {'Erreur': f'Erreur générale: {str(e)}'}

def format_ipapi_data(data):
    return {
        'IP': data.get('query'),
        'Pays': data.get('country'),
        'Région': data.get('regionName'),
        'Ville': data.get('city'),
        'Code postal': data.get('zip'),
        'Latitude': data.get('lat'),
        'Longitude': data.get('lon'),
        'Fournisseur': data.get('isp'),
        'Organisation': data.get('org')
    }

def format_ipapico_data(data):
    return {
        'IP': data.get('ip'),
        'Pays': data.get('country_name'),
        'Région': data.get('region'),
        'Ville': data.get('city'),
        'Code postal': data.get('postal'),
        'Latitude': data.get('latitude'),
        'Longitude': data.get('longitude'),
        'Fournisseur': data.get('org')
    }

def format_geoplugin_data(data):
    return {
        'IP': data.get('geoplugin_request'),
        'Pays': data.get('geoplugin_countryName'),
        'Région': data.get('geoplugin_regionName'),
        'Ville': data.get('geoplugin_city'),
        'Latitude': data.get('geoplugin_latitude'),
        'Longitude': data.get('geoplugin_longitude')
    }

def get_my_ip():
    """Obtient votre propre IP publique"""
    try:
        print("Récupération de votre IP publique...")
        response = requests.get('https://api.ipify.org', timeout=10)
        if response.status_code == 200:
            return response.text.strip()
        else:
            # Essai avec une autre API
            response = requests.get('https://httpbin.org/ip', timeout=10)
            return response.json()['origin'].split(',')[0]
    except Exception as e:
        print(f"Erreur lors de la récupération de l'IP: {e}")
        return None

# Exemple d'utilisation
if __name__ == "__main__":
    print("=== GÉOLOCALISATION IP - USAGE ÉDUCATIF UNIQUEMENT ===")
    print("ATTENTION: N'utilisez ceci que sur vos propres IPs ou avec autorisation")
    print()
    
    # Test de connexion
    if not test_connection():
        print("ERREUR: Pas de connexion internet détectée!")
        sys.exit(1)
    
    print("Connexion internet OK")
    print()
    
    # Option 1: Votre propre IP
    print("1. Votre IP publique:")
    my_ip = get_my_ip()
    if my_ip:
        print(f"Votre IP: {my_ip}")
        my_location = get_ip_geolocation(my_ip)
        print("\nInformations de localisation:")
        for key, value in my_location.items():
            print(f"{key}: {value}")
    else:
        print("Impossible de récupérer votre IP")
    
    print("\n" + "-"*50)
    
    # Option 2: IP spécifique (exemple avec IP publique de Google DNS)
    print("2. Exemple avec une IP publique (8.8.8.8 - Google DNS):")
    example_ip = "8.8.8.8"
    location_info = get_ip_geolocation(example_ip)
    
    print("\nInformations de localisation:")
    for key, value in location_info.items():
        print(f"{key}: {value}")
    
    print("\n" + "="*50)
    print("LIMITATIONS IMPORTANTES:")
    print("- La précision varie (souvent 50-100km d'erreur)")
    print("- Les VPN/proxies faussent les résultats")
    print("- Usage légal uniquement avec autorisation")
    print("- Respectez la vie privée des utilisateurs")
    
    # Test interactif
    print("\n" + "-"*50)
    print("Test interactif:")
    test_ip = input("Entrez une IP à tester (ou appuyez sur Entrée pour passer): ")
    if test_ip.strip():
        result = get_ip_geolocation(test_ip.strip())
        print("\nRésultat:")
        for key, value in result.items():
            print(f"{key}: {value}")
