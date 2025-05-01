from unittest import TestCase, mock
from unittest.mock import MagicMock

from {{new_application}}.consumer import main_consumer as under_test


class MainConsumerTest(TestCase):
    @mock.patch('{{new_application}}.consumer.main_consumer.LOG', MagicMock())
    @mock.patch('{{new_application}}.consumer.main_consumer._handle_error')
    @mock.patch('{{new_application}}.consumer.main_consumer._handle_message')
    def test__process_message__given_message__handles_it(self, mock_handle_message, mock_handle_error):
        test_message = MagicMock()
        test_message.error.return_value = None

        mock_conn = MagicMock()

        # Use .__wrapped__ to bypass Datadog decorator. This prevents unit tests from attempting to contact
        # Datadog & logging big error blocks to the test output.
        under_test.process_message.__wrapped__(mock_conn, test_message)

        mock_handle_message.assert_called_once_with(mock_conn, test_message)
        mock_handle_error.assert_not_called()

    @mock.patch('{{new_application}}.consumer.main_consumer.LOG', MagicMock())
    @mock.patch('{{new_application}}.consumer.main_consumer.report_error')
    @mock.patch('{{new_application}}.consumer.main_consumer._handle_message')
    def test__process_message__handle_message_raises__reports_error__doesnt_throw(
            self,
            mock_handle_message,
            mock_report_error
    ):
        test_message = MagicMock()
        test_message.error.return_value = None
        mock_handle_message.side_effect = Exception

        mock_conn = MagicMock()

        under_test.process_message.__wrapped__(mock_conn, test_message)

        mock_handle_message.assert_called_once_with(mock_conn, test_message)
        mock_report_error.assert_called_once()

    @mock.patch('{{new_application}}.consumer.main_consumer.LOG', MagicMock())
    @mock.patch('{{new_application}}.consumer.main_consumer._handle_error')
    @mock.patch('{{new_application}}.consumer.main_consumer._handle_message')
    def test__process_message__given_error__handles_it(self, mock_handle_message, mock_handle_error):
        test_message = MagicMock()
        test_message.error.return_value = MagicMock()

        mock_conn = MagicMock()

        under_test.process_message.__wrapped__(mock_conn, test_message)

        mock_handle_error.assert_called_once_with(test_message)
        mock_handle_message.assert_not_called()

    @staticmethod
    def init_error_message(fatal: bool) -> MagicMock:
        test_error = MagicMock()
        test_error.fatal.return_value = fatal
        test_message = MagicMock()
        test_message.error.return_value = test_error
        return test_message

    @mock.patch('{{new_application}}.consumer.main_consumer.LOG')
    def test__handle_error__given_non_fatal_error__warns__doesnt_throw(self, mock_log):
        test_message = self.init_error_message(False)

        under_test._handle_error(test_message)

        mock_log.warning.assert_called_once()

    def test__handle_error__given_fatal_error__throws(self):
        test_message = self.init_error_message(True)

        with self.assertRaises(Exception):
            under_test._handle_error(test_message)
