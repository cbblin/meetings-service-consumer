# {{new_application_name}}

A new kafka consumer.

## Running locally

To start the server, run `python application.py` 

> Note: you need Python 3.7.3 to run {{new_application_name}}.

```
python application.py
```

## Running the service in Docker 

To use a locally built Docker image, you'll need to follow the build instructions in 
[Building a Python project](https://www.notion.so/orchardhomes/Building-a-Python-Project-6c41ceb4f4e24b14aee0b99c461c2fa3)
while specifying an image tag. 

## Testing and Linting

The test runner for this project is `tox`. Running that will both run the unit tests, then run `pylint` and `mypy` on 
the code. tox manages dependencies independently, so if either project requirements have changed or you're running tox 
for the first time, you'll need to run `tox -r`, which will install the dependencies in `requirements.txt` before 
running.

You can also run the linters manually by navigating to the root directory, activating the virtual environment,
and running:
 
 ```bash
 pylint {{new_application}}
 mypy --ignore-missing-imports {{new_application}}
 ```

## Deployment

Code merged to the `main` branch will automatically be deployed by CircleCI to Amazon EC2 using Cloud66 to 
orchestrate the deployment.
