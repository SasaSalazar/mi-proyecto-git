# Imagen base de Python
FROM python:3.10-slim

# Instalar Tkinter (para GUI)
RUN apt-get update && apt-get install -y python3-tk

# Crear carpeta de trabajo
WORKDIR /app

# Copiar los archivos del proyecto al contenedor
COPY . /app

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Exponer el puerto Flask
EXPOSE 5000

# Ejecutar la aplicación
CMD ["python", "app/main.py"]
