FROM       python:3.10.9

ARG        EXTRA_INDEX_URL

WORKDIR    /var/app

ADD        ./requirements.txt /var/app/requirements.txt
RUN        python -m pip install --upgrade pip
RUN        python -m pip install setuptools==45.0.0
RUN        python -m pip install --extra-index-url=${EXTRA_INDEX_URL} -r /var/app/requirements.txt

ADD        . /var/app

ENV DD_SERVICE {{new_application_name}}

CMD        []
ENTRYPOINT ["ddtrace-run", "python3", "/var/app/application.py"]
