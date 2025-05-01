import logging
from typing import Any

from confluent_kafka import Consumer

from {{new_application}} import settings
from {{new_application}}.utils.perch_error_handler import report_error

LOG = logging.getLogger(__name__)


AUTO_COMMIT_INTERVAL_MS = 1000
SESSION_TIMEOUT_MS = 6000


class ConsumerContextManager:
    def __init__(self, consumer: Consumer) -> None:
        self.__consumer = consumer

    def __enter__(self) -> Consumer:
        return self.__consumer

    def __exit__(self, *_: Any) -> None:
        LOG.info('Closing consumer connection')
        try:
            self.__consumer.close()
        except Exception as e:
            report_error('Unexpected error closing consumer connection: {e}', exc_info=e)
        LOG.info('Successfully closed consumer')


def connect() -> ConsumerContextManager:
    """Returns a context manager for a Kafka Consumer connection."""
    conf = _init_client_config()
    consumer = Consumer(conf)
    return ConsumerContextManager(consumer)


def _init_client_config() -> dict:
    return {
        'bootstrap.servers': settings.KAFKA_BOOTSTRAP_SERVER,
        'group.id': settings.APPLICATION_NAME,
        'enable.auto.commit': True,
        'auto.commit.interval.ms': AUTO_COMMIT_INTERVAL_MS,
        'session.timeout.ms': SESSION_TIMEOUT_MS,
        'auto.offset.reset': 'earliest',
        **_init_auth_config()
    }


def _init_auth_config() -> dict:
    if settings.KAFKA_USERNAME and settings.KAFKA_PASSWORD:
        return {
            'sasl.mechanisms': 'PLAIN',
            'security.protocol': 'SASL_SSL',
            'sasl.username': settings.KAFKA_USERNAME,
            'sasl.password': settings.KAFKA_PASSWORD
        }

    return {}
