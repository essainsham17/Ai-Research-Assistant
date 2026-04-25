FROM python:3.11-slim
# from: which base image to start form
# python:3.11-slim: minimal linux machine with python 3.11 pre installed
# slim: smaller size and faster to build

WORKDIR /app
# WORKDIR: sets the working directory inside the container
# all commands after this run from /app
# like doing "cd /app" permanently

COPY requirements.txt .
# COPY: copies files from our machine to the container
# requirements.txt: copy requirements.txt into the current directory (/app)

RUN pip install --no-cache-dir -r requirements.txt
# RUN: excecutes a shell command during a build process
# pip install: installs all packages inside the requirements.txt
# --no-cache-dir: don't store cache. this will keep the container small

COPY . .
# copies everything else in our project folder into the /app
# this is done after pip install
# if only app.py changes , docker reuses the pip install layer
# making rebuild much faster

EXPOSE 8501
# tells docker to use the port 8501 for this project
# streamlit run on port 8501

CMD ["streamlit","run","app.py", "--server.port=8501","--server.address=0.0.0.0"]
# CMD: command that runs when the container starts
# address=0.0.0.0: this refers to ip address. 0.0.0.0 means that it can accept connections from any ip address
# without this streamlit will only accept locahost connections
# and nobody outside the container can reach it.