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

#Run all tests when the script is executed directly.
if __name__ == "__main__":
    unittest.main()
#Test that Spanish uses the Latin American code "es-419" while other languages retain their original codes.
@patch("translator.requests.get")
def test_spanish_uses_latin_american_code(self, mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "responseStatus": 200,
        "responseData": {
            "translatedText": "hola"
        }
    }
    mock_get.return_value = mock_response

    result = translate_text("hello", "en", "es")

    self.assertEqual(result, "hola")

    mock_get.assert_called_once()
    #Verify that the langpair parameter is set to "en|es-419" for Spanish translations.
    actual_parameters = mock_get.call_args.kwargs["params"]

    self.assertEqual(
        actual_parameters["langpair"],
        "en|es-419"
    )
#Test that other languages retain their original codes and do not use the Latin American code.
@patch("translator.requests.get")
def test_other_languages_keep_original_code(self, mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "responseStatus": 200,
        "responseData": {
            "translatedText": "bonjour"
        }
    }
    mock_get.return_value = mock_response

    result = translate_text("hello", "en", "fr")

    self.assertEqual(result, "bonjour")
    #Verify that the langpair parameter is set to "en|fr" for French translations and does not use the Latin American code.
    actual_parameters = mock_get.call_args.kwargs["params"]

    self.assertEqual(
        actual_parameters["langpair"],
        "en|fr"
    )