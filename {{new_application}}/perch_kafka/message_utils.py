import json
from dataclasses import dataclass
from typing import TypeVar, Optional

import pendulum
from confluent_kafka import Message
from pendulum import DateTime

KafkaValue = TypeVar('KafkaValue', str, bytes)


@dataclass
class DecodedMessage:
    topic: Optional[str] = None
    partition: Optional[int] = None
    offset: Optional[int] = None
    timestamp: Optional[DateTime] = None
    key: Optional[str] = None
    value: Optional[dict] = None
    headers: Optional[dict] = None


def decode_message(message: Message) -> DecodedMessage:
    return DecodedMessage(
        topic=message.topic(),
        partition=message.partition(),
        offset=message.offset(),
        timestamp=_extract_timestamp(message),
        key=_extract_kafka_field(message.key()),
        value=_extract_value(message),
        headers=_extract_headers(message)
    )


def _extract_kafka_field(kafka_field: Optional[KafkaValue]) -> Optional[str]:
    if isinstance(kafka_field, bytes):
        return kafka_field.decode('utf-8')

    return kafka_field


def _extract_timestamp(message: Message) -> Optional[DateTime]:
    raw_timestamp = message.timestamp()  # returns a two element tuple
    if not raw_timestamp or len(raw_timestamp) < 2:
        return None
    raw_timestamp_seconds = raw_timestamp[1] / 1000 if raw_timestamp[1] else None
    return pendulum.from_timestamp(raw_timestamp_seconds) if raw_timestamp_seconds else None


def _extract_value(message: Message) -> Optional[dict]:
    raw_value = _extract_kafka_field(message.value())
    return json.loads(raw_value) if raw_value else None


def _extract_headers(message: Message) -> dict:
    headers = message.headers() or []
    result = {key: _extract_kafka_field(value) for key, value in headers}
    return result


def describe_raw_message(message: Message) -> str:
    return f'{message.topic()}[{message.partition()}] @{message.offset()} key={message.key()}'


def describe_message(message: DecodedMessage) -> str:
    return f'{message.topic}[{message.partition}] @{message.offset} key={message.key}'
