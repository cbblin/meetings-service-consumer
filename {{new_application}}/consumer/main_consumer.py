from typing import Optional
import logging

from confluent_kafka import Message
from sqlalchemy.engine import Connection

import orchard.logging
from {{new_application}} import perch_kafka
from {{new_application}}.utils.perch_error_handler import report_error
from {{new_application}} import settings

LOG = logging.getLogger(__name__)


@orchard.logging.trace()
def process_message(conn: Connection, message: Message) -> None:
    if message.error():
        _handle_error(message)
    else:
        try:
            _handle_message(conn, message)
        except Exception as e:
            message_str = perch_kafka.describe_raw_message(message)
            report_error(f'Failed to process message: {message_str}: {e}', exc_info=e)


def _handle_error(message: Message) -> None:
    message_str = perch_kafka.describe_raw_message(message)
    error = message.error()
    error_body = f'{message_str}: {error.name()} [{error.code()}]: {error.str()}'

    if error.fatal():
        raise Exception(error_body)
    else:
        LOG.warning(f'non-fatal error on message {message_str}: {error.name()} [{error.code()}]: {error.str()}')


def _handle_message(conn: Connection, raw_message: Message) -> None:
    message = perch_kafka.decode_message(raw_message)
    extra_log_info = {
        "message_topic": message.topic,
        "message_key": message.key,
        "message_value": message.value,
        "message_headers": message.headers,
    }
    LOG.info(f'received {perch_kafka.describe_message(message)}', extra=extra_log_info)

    # As a convenience for manually producing a message that will only be
    # processed on a specified consumer, all consumers should support the
    # special header below.
    target_consumer: Optional[str] = pydash.get(message.headers, 'target_consumer_name')
    if pydash.has(message.headers, 'target_consumer_name') and target_consumer != settings.CONSUMER_APPLICATION_NAME:
        LOG.info(f'Skipping event not targeting this consumer (target consumer is "{target_consumer}")')
        return
    elif target_consumer:
        LOG.info(f'Handling message targeting this consumer with event_type: {event_type}')
    else:
        LOG.info(f'Handling message with event_type: {event_type}')

    # your event processing logic here
