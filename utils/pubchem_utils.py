import requests
import json

PUBCOMON_API = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"

def get_smiles_from_pubchem(name):
    try:
        url = f"{PUBCOMON_API}/compound/name/{name}/SMILES"
        headers = {"Accept": "application/json"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'PropertyTable' in data and data['PropertyTable']['Properties']:
                return data['PropertyTable']['Properties'][0]['CanonicalSMILES']
        
        url = f"{PUBCOMON_API}/compound/name/{name.replace(' ', '%20')}/SMILES"
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'PropertyTable' in data and data['PropertyTable']['Properties']:
                return data['PropertyTable']['Properties'][0]['CanonicalSMILES']
        
        return None
    except Exception as e:
        return None

def get_molecular_properties(name):
    try:
        url = f"{PUBCOMON_API}/compound/name/{name}/property/MolecularFormula,MolecularWeight,IUPACName/JSON"
        headers = {"Accept": "application/json"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'PropertyTable' in data and data['PropertyTable']['Properties']:
                props = data['PropertyTable']['Properties'][0]
                return {
                    'formula': props.get('MolecularFormula', ''),
                    'mw': props.get('MolecularWeight', 0),
                    'iupac_name': props.get('IUPACName', ''),
                    'cid': props.get('CID', 0)
                }
        return None
    except:
        return None

def search_compounds_by_element(element):
    try:
        url = f"{PUBCOMON_API}/element/{element}/JSON"
        headers = {"Accept": "application/json"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return data
        return None
    except:
        return None

def get_cid_from_name(name):
    try:
        url = f"{PUBCOMON_API}/compound/name/{name}/cids/JSON"
        headers = {"Accept": "application/json"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'IdentifierTable' in data:
                cids = data['IdentifierTable']['CID']
                if cids:
                    return cids[0]
        return None
    except:
        return None

def get_3d_coords_from_pubchem(name):
    try:
        cid = get_cid_from_name(name)
        if cid:
            url = f"{PUBCOMON_API}/compound/cid/{cid}/record/SDF/?record_type=3d&response_type=display"
            response = requests.get(url, timeout=15)
            if response.status_code == 200:
                return response.text
        return None
    except:
        return None