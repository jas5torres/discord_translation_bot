import unittest

from unittest.mock import patch, Mock

from translator import translate_text

class TestTranslator(unittest.TestCase):
    #Test Successful translation

    @patch("translator.requests.get")
    def test_successful_translation(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "responseStatus": 200,
            "responseData": {
                "translatedText": "Hola, mundo!"
            }
        }
        mock_get.return_value = mock_response
        result = translate_text("Hello, world!", "en", "es")

        self.assertEqual(result, "Hola, mundo!")

    #Test empty text
    def test_empty_text(self):
        with self.assertRaises(ValueError):
            translate_text("", "en", "es")
    #Test text exceeding API limit
    def test_text_too_long(self):
        text = "a" * 501
        with self.assertRaises(ValueError):
            translate_text(text, "en", "es")
#Test API error response

    @patch("translator.requests.get")
    def test_api_error_response(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "responseStatus": 403,
            "responseDetails": "API Error"
        }
        mock_get.return_value = mock_response

        with self.assertRaises(RuntimeError):
            translate_text("Hello", "en", "es")
    #Test missing translated text
    @patch("translator.requests.get")
    def test_missing_translation(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "responseStatus": 200,
            "responseData": {
                "translatedText": ""
            }
        }
        mock_get.return_value = mock_response
        with self.assertRaises(RuntimeError):
            translate_text("Hello", "en", "es")


if __name__ == "__main__":
    unittest.main()