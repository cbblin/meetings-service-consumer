from unittest import TestCase, mock

from {{new_application}}.perch_kafka import connector as under_test


class ConnectorTest(TestCase):
    @mock.patch('{{new_application}}.perch_kafka.connector.settings')
    def test__init_client_config__returns_expected(self, mock_settings):
        mock_settings.KAFKA_BOOTSTRAP_SERVER = 'heartbreak:808'
        mock_settings.KAFKA_USERNAME = 'activity_zoomer'
        mock_settings.KAFKA_PASSWORD = 'activity_confuser'

        actual = under_test._init_client_config()

        self.assertEqual('heartbreak:808', actual['bootstrap.servers'])
        self.assertEqual('PLAIN', actual['sasl.mechanisms'])
        self.assertEqual('SASL_SSL', actual['security.protocol'])
        self.assertEqual('activity_zoomer', actual['sasl.username'])
        self.assertEqual('activity_confuser', actual['sasl.password'])

    @mock.patch('{{new_application}}.perch_kafka.connector.settings')
    def test__init_client_config__with_null_auth_in_settings__returns_no_auth_params(self, mock_settings):
        mock_settings.KAFKA_BOOTSTRAP_SERVER = 'heartbreak:808'
        mock_settings.KAFKA_USERNAME = None

        actual = under_test._init_client_config()

        self.assertEqual('heartbreak:808', actual['bootstrap.servers'])
        self.assertNotIn('sasl.mechanisms', actual)
        self.assertNotIn('security.protocol', actual)
        self.assertNotIn('sasl.username', actual)
        self.assertNotIn('sasl.password', actual)

