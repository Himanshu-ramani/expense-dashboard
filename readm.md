source
https://smustafablog.wpcomstaging.com/2025/03/26/docker-made-setting-up-postgresql-super-easy/

<!--  -->

db commands

docker compose up -d

// run migration

docker exec -i my-postgres psql -U admin -d expenses_db < createExpenses.sql

// create network to connect service

docker network create my-network

// attach network to both container
docker network connect my-network <db-container-name>
docker network connect my-network <fastapi-container-name>

// run both container again

docker run -d --name db-container --network my-network postgres
docker run -d --name fastapi-container --network my-network my-fastapi-image

example db string
postgresql://user:password@db-container:5432/mydatabase

verify docker network

docker network inspect my-network

use can you ip of inspect network

// build and run fastapi app

docker build -t fast_api:latest .

docker run -d -p 8000:8000 --env-file .env --name myapp fast_api:latest

evn Template

DB_USER=user
DB_PASSWORD=password
DB_HOST=host
DB_PORT=5432
DB_NAME=expenses_db
