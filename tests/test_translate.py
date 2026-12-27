
import unittest
from unittest.mock import patch, Mock
import requests

from translator.translate import translate_text


class TestTranslation(unittest.TestCase):

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            translate_text("", "en", "hi")

    @patch("translator.translate.requests.get")
    def test_successful_translation(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "responseStatus": 200,
            "responseData": {
                "translatedText": "Bonjour"
            }
        }

        mock_get.return_value = mock_response

        result = translate_text("Hello", "en", "fr")

        self.assertEqual(result, "Bonjour")

    @patch("translator.translate.requests.get")
    def test_timeout(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout

        with self.assertRaises(Exception) as error:
            translate_text("Hello", "en", "fr")

        self.assertEqual(
            str(error.exception),
            "Translation request timed out."
        )

    @patch("translator.translate.requests.get")
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError

        with self.assertRaises(Exception) as error:
            translate_text("Hello", "en", "fr")

        self.assertEqual(
            str(error.exception),
            "Unable to connect to translation service."
        )

    @patch("translator.translate.requests.get")
    def test_api_error(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "responseStatus": 403,
            "responseDetails": "API request failed"
        }

        mock_get.return_value = mock_response

        with self.assertRaises(Exception) as error:
            translate_text("Hello", "en", "fr")

        self.assertEqual(
            str(error.exception),
            "API request failed"
        )


if __name__ == "__main__":
    unittest.main()
