# API Entreprise.com

API REST en ASP.NET Core 10 sur le jeu SIRENE

il y autre service, en python avec flask qui montre des stats sur les données mysql 
Docker Compose lance trois conteneurs  api, analytics et db

## Lancer le projet

Prérequis : Docker Desktop avec Docker Compose. Depuis la racine du dépôt :

docker compose up --build -d

Swagger UI : <http://localhost:8080/swagger>

Document OpenAPI : <http://localhost:8080/openapi/v1.json>

## OAuth2 avec Keycloak

Les deux API demandent un token JWT donné par keycloak, sinon elles renvoient 401 keycloak tourne sur le port 8081 (admin / admin)

Récupérer un token avec utilisateur etudiant / etudiant :


$token = (Invoke-RestMethod -Method Post http://localhost:8081/realms/entreprisecom/protocol/openid-connect/token -Body @{grant_type='password'; client_id='entreprisecom-client'; client_secret='entreprisecom-secret'; username='etudiant'; password='etudiant'}).access_token

Invoke-RestMethod http://localhost:8080/api/entreprises/000325175 -Headers @{Authorization = "Bearer $token"}


## Routes

- GET /api/entreprises/{siren} : une entreprise par son siren (9 chiffres)
- GET /api/entreprises?codeActivite=68.20B : recherche par code activité
- GET /api/entreprises?denomination=FABRIQUE : recherche par nom
- DELETE /api/entreprises/{siren} : supprimer une entreprise

les recherches renvoient 100 résultats max par page, on peut mettre page=2 etc
404 si le siren existe pas, 400 si la requete est pas bonne

le PUT est pas fait, il y a pas de colonne adresse dans le fichier fourni

## API stats (python)

sur le port 5001 :

- GET <http://localhost:5001/api/statistiques/activites> : nombre d'entreprises par code activité
- GET <http://localhost:5001/api/statistiques/annees-creation> : nombre d'entreprises par année de création

les comptages sont faits avec pandas et pas en SQL

## Base de données

le fichier sql est importé tout seul au premier lancement
MySQL accessible sur 127.0.0.1:3307 avec root sans mot de passe, base sirene

## Aide Claude

il m'aidé pour deux trois trucs a certain endroit de blocage mais gloablement c'est moi qui ai fait 90% du boulot
