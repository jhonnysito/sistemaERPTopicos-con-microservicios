FROM public.ecr.aws/lambda/python:3.12

# Copia tus archivos
COPY . ${LAMBDA_TASK_ROOT}

# Instala dependencias
RUN pip install -r requirements.txt

# Comando que ejecutará Lambda (apunta al handler de asgi.py)
CMD [ "configuracion.asgi.handler" ]