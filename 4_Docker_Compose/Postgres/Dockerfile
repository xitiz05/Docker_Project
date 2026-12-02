# Pull the official PostgreSQL image from Docker Hub
FROM postgres:16

ENV POSTGRES_PASSWORD=demopassword \
    POSTGRES_DB=demodb

COPY init.sql /docker-entrypoint-initdb.d/init.sql

EXPOSE 5432
