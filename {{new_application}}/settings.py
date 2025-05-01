import os

CONSUMER_APPLICATION_NAME = '{{new_application_name}}'
APPLICATION_NAME = '{{new_application_name}}'

KAFKA_BOOTSTRAP_SERVER = os.environ.get('KAFKA_BOOTSTRAP_SERVER')
KAFKA_USERNAME = os.environ.get('KAFKA_USERNAME')
KAFKA_PASSWORD = os.environ.get('KAFKA_PASSWORD')

SQLALCHEMY_DATABASE_URI = os.environ.get('{{new_application_shout}}__PERCH_DB_URI')
SQLALCHEMY_DATABASE_STATEMENT_TIMEOUT = os.environ.get('{{new_application_shout}}__PERCH_DB_STATEMENT_TIMEOUT', '10000')

AVM_API_URL = os.environ.get('API_BASE_URL')
SYSTEM_USER_TOKEN = os.environ.get('{{new_application_shout}}__SYSTEM_USER_TOKEN')

SENTRY_DSN = os.environ.get('{{new_application_shout}}__SENTRY_DSN')
SENTRY_ENVIRONMENT = os.environ.get('SENTRY_ENVIRONMENT', 'dev')

# This value should typically be left unset when running locally. Development branches should not send log
# info to the centralized logging service.
LOGGING_RAPID7_TOKEN = os.environ.get('{{new_application_shout}}__LOGGING_RAPID7_TOKEN')
