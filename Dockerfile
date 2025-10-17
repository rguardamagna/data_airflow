   FROM apache/airflow:2.9.2-python3.10
   # Instala las dependencias adicionales de Python
   # Esto es una buena práctica para asegurar que todas las librerías necesarias
    # estén presentes en la imagen, haciendo el entorno reproducible.
   RUN pip install --no-cache-dir requests