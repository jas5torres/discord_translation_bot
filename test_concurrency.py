
import unittest
from unittest.mock import Mock, patch
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from translator import translate_text


class TestConcurrency(unittest.TestCase):

    def run_concurrent_requests(self, mock_get, request_count):
        barrier = Barrier(request_count)

        def mock_api_response(*args, **kwargs):
            barrier.wait(timeout=10)

            response = Mock()
            response.json.return_value = {
                "responseStatus": 200,
                "responseData": {
                    "translatedText": "Hola, mundo!"
                }
            }
            return response

        mock_get.side_effect = mock_api_response

        with ThreadPoolExecutor(max_workers=request_count) as executor:
            futures = [
                executor.submit(
                    translate_text,
                    "Hello, world!",
                    "en",
                    "es"
                )
                for _ in range(request_count)
            ]

            results = [
                future.result(timeout=15)
                for future in futures
            ]

        self.assertEqual(len(results), request_count)

        for result in results:
            self.assertEqual(result, "Hola, mundo!")

    @patch("translator.requests.get")
    def test_five_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 5)

    @patch("translator.requests.get")
    def test_ten_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 10)

    @patch("translator.requests.get")
    def test_twenty_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 20)


if __name__ == "__main__":
    unittest.main()
