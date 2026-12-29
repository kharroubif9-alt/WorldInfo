import requests
API_TOKEN="rc_live_ef706db5be064e12a6bb210ad3a24122"
BASE_URL = "https://api.restcountries.com/countries/v5"
def chercher_pays(nom):

    if not nom.strip():
        print("saisir le nom d'un pays ")
        return None
    url = BASE_URL + "/names.common/" + nom.strip()
    headers ={
        "accept": "application/json",
        "Authorization": f"Bearer {API_TOKEN}"
    }
    try:
        response = requests.get(url,headers=headers,timeout=10)
        if response.status_code == 200:

            data = response.json()
            pays=data.get("data",{}).get("objects",[])
            if not pays:
                print("pays introuvable")
                return  None
            pays=pays[0]
            capitals=pays.get("capitals",[])
            if capitals:
                capitals = capitals[0].get("name","Inconnue")
            else:
                capitals="Inconnue"
            langues_data=pays.get("languages",[])
            langues=[]
            for langue in langues_data:
                langues.append(langue.get("name","Inconnue"))
            devises_data=pays.get("currencies",{})
            devises=[]
            for devise in devises_data:
                devises.append(devise.get("code","Inconnue"))

            infos = {
                "nom": pays.get("names", {}).get("common", "Inconnu"),
                "capitale": capitals,
                "population": pays.get("population", 0),
                "region": pays.get("region", "Inconnue"),
                "langues": langues,
                "devises": devises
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
     