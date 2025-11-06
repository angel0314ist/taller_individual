# Imagen base
FROM python:3.10-slim

# Etiqueta con tu nombre
LABEL maintainer="Angel"

# Carpeta de trabajo
WORKDIR /app

# Copia todos los archivos del proyecto
COPY . .

# Puerto expuesto
EXPOSE 8080

# Comando por defecto para ejecutar el script
CMD ["python", "app.py"]
