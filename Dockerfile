FROM --platform=linux/amd64 python:3.10-alpine

COPY launch.py /launch.py

ENTRYPOINT ["/usr/local/bin/python3","-u","/launch.py"]
