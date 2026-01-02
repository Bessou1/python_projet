<<<<<<< HEAD
import json
import os

FILENAME = "vault.json"

def load_data():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=4)

def add_account(site, username, password):
    data = load_data()
    data.append({
        "site": site,
        "username": username,
        "password": password
    })
    save_data(data)

def delete_account(site):
    data = load_data()
    data = [acc for acc in data if acc["site"].lower() != site.lower()]
    save_data(data)

def get_account(site):
    data = load_data()
    for acc in data:
        if acc["site"].lower() == site.lower():
            return acc
    return None
=======
import json
import os

FILENAME = "vault.json"

def load_data():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=4)

def add_account(site, username, password):
    data = load_data()
    data.append({
        "site": site,
        "username": username,
        "password": password
    })
    save_data(data)

def delete_account(site):
    data = load_data()
    data = [acc for acc in data if acc["site"].lower() != site.lower()]
    save_data(data)

def get_account(site):
    data = load_data()
    for acc in data:
        if acc["site"].lower() == site.lower():
            return acc
    return None
>>>>>>> 8ba5f783054275b8d7af2bb366d4ca36a3a4fbe3
