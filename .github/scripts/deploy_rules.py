"""Veröffentlicht firestore.rules über die Firebase Rules API.

Braucht ein Dienstkonto mit der Rolle "Firebase Rules Admin".
Der JSON-Schlüssel kommt aus dem GitHub-Secret FIREBASE_RULES_KEY.
"""
import json
import os
import sys

import google.auth.transport.requests
import requests
from google.oauth2 import service_account

PROJECT = "wettlauf-kumpfmuehl"
API = "https://firebaserules.googleapis.com/v1"
RELEASE = f"projects/{PROJECT}/releases/cloud.firestore"

raw = os.environ.get("FIREBASE_RULES_KEY", "").strip()
if not raw:
    sys.exit("Secret FIREBASE_RULES_KEY fehlt. Bitte in GitHub unter Settings > Secrets and variables > Actions anlegen.")
try:
    info = json.loads(raw)
except json.JSONDecodeError:
    sys.exit("FIREBASE_RULES_KEY ist kein gültiges JSON. Bitte den kompletten Inhalt der heruntergeladenen .json-Datei einfügen.")

creds = service_account.Credentials.from_service_account_info(
    info, scopes=["https://www.googleapis.com/auth/firebase"]
)
creds.refresh(google.auth.transport.requests.Request())
H = {"Authorization": f"Bearer {creds.token}", "Content-Type": "application/json"}

with open("firestore.rules", encoding="utf-8") as f:
    source = f.read()

r = requests.post(
    f"{API}/projects/{PROJECT}/rulesets",
    headers=H,
    json={"source": {"files": [{"name": "firestore.rules", "content": source}]}},
    timeout=60,
)
if r.status_code != 200:
    print(r.text)
    sys.exit(f"Regeln konnten nicht angelegt werden (HTTP {r.status_code}). Bei 403 fehlt dem Dienstkonto die Rolle 'Firebase Rules Admin'.")
ruleset = r.json()["name"]
print("Neues Regelwerk:", ruleset)

body = {"release": {"name": RELEASE, "rulesetName": ruleset}}
r = requests.patch(f"{API}/{RELEASE}", headers=H, json=body, timeout=60)
if r.status_code == 404:
    r = requests.post(f"{API}/projects/{PROJECT}/releases", headers=H, json=body["release"], timeout=60)
if r.status_code != 200:
    print(r.text)
    sys.exit(f"Regeln konnten nicht aktiviert werden (HTTP {r.status_code}).")
print("Firestore-Regeln sind live:", r.json().get("rulesetName"))
