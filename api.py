import requests

BASE_URL = "https://restcountries.com/v3.1"
def chercher_pays(nom):
    if not nom.strip():
        
        print("saisir le nom d'un pays ")
        return None
    url = BASE_URL + "/name/" + nom.strip()
    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:

            data = response.json()
            pays = data[0]

            capitales = pays.get("capital") or ["Inconnue"]

            infos = {
                "nom": pays.get("name", {}).get("common", "Inconnu"),
                "capitale": capitales[0],
                "population": pays.get("population", 0),
                "region": pays.get("region", "Inconnue"),
                "langues": list(pays.get("languages", {}).values()),
                "devises": list(pays.get("currencies", {}).keys())
            }
            return infos
        elif response.status_code == 404:
            print("Pays introuvable.")
            return None
        
        else:
             print("Erreur API :", response.status_code)
             return None
    except requests.exceptions.RequestException:
        print("Erreur de connexion.")
        return None
    
    