#Script of Dockerfile

# Pull the official Postgres image from Docker Hub
FROM postgres:16

# Set environment variables for Postgres
ENV POSTGRES_PASSWORD=demopassword
ENV POSTGRES_DB=demodb

# Copy the initialization script into the image
COPY init.sql /docker-entrypoint-initdb.d/

# Default PostgreSQL port
EXPOSE 5432