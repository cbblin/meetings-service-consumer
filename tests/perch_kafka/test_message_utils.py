from unittest import TestCase
from unittest.mock import MagicMock

import pendulum

from {{new_application}}.perch_kafka import message_utils as under_test, DecodedMessage


class MessageUtilsTest(TestCase):

    def test__decode_message__given_sample_message__returns_expected(self):
        mock_message = MagicMock()
        mock_message.topic.return_value = 'wavy-feed'
        mock_message.partition.return_value = 808
        mock_message.offset.return_value = 100000
        mock_message.timestamp.return_value = (5, 1573596000000)
        mock_message.key.return_value = b'lol hi'
        mock_message.value.return_value = b'{"test": "json"}'
        mock_message.headers.return_value = [('sup', b'homie')]

        expected = DecodedMessage(
            topic='wavy-feed',
            partition=808,
            offset=100000,
            timestamp=pendulum.datetime(2019, 11, 12, 17, 0, 0, tz='America/New_York'),
            key='lol hi',
            value={'test': 'json'},
            headers={'sup': 'homie'}
        )

        actual = under_test.decode_message(mock_message)

        self.assertEqual(expected, actual)


    def test__extract_kafka_field__given_bytes__returns_expected_str(self):
        test_input = b'this is a test'
        expected = 'this is a test'
        actual = under_test._extract_kafka_field(test_input)
        self.assertEqual(expected, actual)

    def test__extract_kafka_field__given_str__returns_it(self):
        test_input = 'this is only a test'
        actual = under_test._extract_kafka_field(test_input)
        self.assertEqual(test_input, actual)

    def test__extract_kafka_field__given_null__returns_null(self):
        actual = under_test._extract_kafka_field(None)
        self.assertIsNone(actual)

    def test__extract_timestamp__given_timestamp_tuple__returns_expected_datetime(self):
        test_millis = 1573596000000  # 2019-11-12T17:00:00.00000 America/New_York
        mock_message = MagicMock()
        mock_message.timestamp.return_value = (808, test_millis)
        expected = pendulum.datetime(2019, 11, 12, 17, 0, 0, tz='America/New_York')
        actual = under_test._extract_timestamp(mock_message)
        self.assertEqual(expected, actual)

    def test__extract_timestamp__given_timestamp_without_millis__returns_null(self):
        mock_message = MagicMock()
        mock_message.timestamp.return_value = (808, None)
        actual = under_test._extract_timestamp(mock_message)
        self.assertIsNone(actual)

    def test__extract_timestamp__given_null_timestamp__returns_null(self):
        mock_message = MagicMock()
        mock_message.timestamp.return_value = None
        actual = under_test._extract_timestamp(mock_message)
        self.assertIsNone(actual)

    def test__extract_value__given_message_with_value__returns_json_as_dict(self):
        mock_message = MagicMock()
        mock_message.value.return_value = '''{
            "hi": "there",
            "id": 5,
            "value": null,
            "sub_dict": {
                "works": true
            }
        }'''
        expected = {
            'hi': 'there',
            'id': 5,
            'value': None,
            'sub_dict': {
                'works': True
            }
        }
        actual = under_test._extract_value(mock_message)
        self.assertEqual(expected, actual)

    def test__extract_value__given_null_value__returns_null(self):
        mock_message = MagicMock()
        mock_message.value.return_value = None
        actual = under_test._extract_value(mock_message)
        self.assertIsNone(actual)

    def test__extract_headers__given_headers__returns_as_dict(self):
        mock_message = MagicMock()
        mock_message.headers.return_value = [
            ('hi', 'hello'),
            ('retry_count', 5)
        ]
        expected = {
            'hi': 'hello',
            'retry_count': 5
        }
        actual = under_test._extract_headers(mock_message)
        self.assertEqual(expected, actual)

    def test__extract_headers__given_empty_or_no_headers__returns_empty_dict(self):
        def testeroni(test_headers):
            mock_message = MagicMock()
            mock_message.headers.return_value = test_headers
            expected = {}
            actual = under_test._extract_headers(mock_message)
            self.assertEqual(expected, actual)

        testeroni(None)
        testeroni([])
