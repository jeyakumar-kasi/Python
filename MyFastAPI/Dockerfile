FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && apt-get install --no-install-recommends

RUN pip install --upgrade pip wheel

COPY . /project

WORKDIR /project

RUN pip install -r requirements.txt

EXPOSE 8000:8000

RUN chmod +x ./start.sh
ENTRYPOINT ["bash", "./start.sh"]

