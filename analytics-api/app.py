import os
import jwt
import pymysql
from flask import Flask, request
import pandas as pd

app = Flask(__name__)

jwks_client = jwt.PyJWKClient("http://keycloak:8080/realms/entreprisecom/protocol/openid-connect/certs")

def token_valide():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    try:
        key = jwks_client.get_signing_key_from_jwt(token)
        jwt.decode(token, key.key, algorithms=["RS256"], audience="entreprisecom-api")
        return True
    except Exception:
        return False

def get_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor
    )

def load_activity_codes():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT activite_principale_unite_legale FROM mytable")
            return pd.DataFrame(cursor.fetchall())


def count_by_activity():
    data = load_activity_codes()
    counts = data["activite_principale_unite_legale"].value_counts()
    return counts



@app.get("/api/statistiques/activites")
def activity_statistics():
    if not token_valide():
        return {"erreur": "non autorise"}, 401
    counts = count_by_activity()
    return counts.to_dict()

def load_creation_dates():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT date_creation_unite_legale FROM mytable")
            return pd.DataFrame(cursor.fetchall())

def count_by_creation_year():
    data = load_creation_dates()
    dates = pd.to_datetime(data["date_creation_unite_legale"], errors="coerce")
    years = dates.dropna().dt.year
    counts = years.value_counts()
    return counts


@app.get("/api/statistiques/annees-creation")
def creation_year_statistics():
    if not token_valide():
        return {"erreur": "non autorise"}, 401
    counts = count_by_creation_year()
    return counts.to_dict()

