import logging
import signal

from confluent_kafka import TopicPartition
from confluent_kafka import KafkaException
from threading import Event
from typing import Iterable, Any

import orchard.logging
from {{new_application}} import perch_kafka, engine
from {{new_application}}.constants import topics
from {{new_application}}.consumer import main_consumer
from {{new_application}}.settings import LOGGING_RAPID7_TOKEN
from {{new_application}}.utils.perch_error_handler import report_error


orchard.logging.config(rapid7_token=LOGGING_RAPID7_TOKEN)


LOG = logging.getLogger(__name__)
shutdown_event = Event()


def main() -> None:
    register_signal_handler()

    with perch_kafka.connect() as consumer:
        topics_list = [topics.{{new_application_topic_shout}}]
        LOG.info(f'Subscribing to [{", ".join(topics_list)}]...')
        consumer.subscribe(topics_list, on_assign=on_assignment)

        while not shutdown_event.is_set():
            try:
                message = consumer.poll(timeout=0.1)
            except KafkaException as e:
                report_error(f'Unexpected error polling kafka: {e}', exc_info=e)

            if message:
                with engine.connect() as conn:
                    try:
                        main_consumer.process_message(conn, message)
                    except Exception as e:
                        report_error(f'fatal error on {e}', e)
                        shutdown_event.set()

    LOG.info('Shutting down')


def register_signal_handler() -> None:
    def on_signal(signum: int, _: Any) -> None:
        LOG.info(f'Received {signal.Signals(signum).name}, shutting down...')
        shutdown_event.set()

    signal.signal(signal.SIGTERM, on_signal)
    signal.signal(signal.SIGINT, on_signal)


def on_assignment(_: Any, partitions: Iterable[TopicPartition]) -> None:
    # TODO: handle error value in partition
    partition_strings = [f'{p.topic}[{p.partition}] @{p.offset}' for p in partitions]
    message = ', '.join(partition_strings)
    LOG.info(f'Assigned to: [{message}]')



OKGREEN = '\033[92m'
ENDC = '\033[0m'
SPLASH = f'''{OKGREEN}
{{new_application_name}} is starting up! ᕕ(ᐛ)ᕗ
{ENDC}'''


if __name__ == '__main__':
    print(SPLASH, flush=True)
    LOG.info('Application starting')
    main()
