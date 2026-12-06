
import unittest
from unittest.mock import Mock, patch
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from translator import translate_text


class TestConcurrency(unittest.TestCase):
    #Run multiple concurrent translation requests to test the thread safety of the translate_text function.
    def run_concurrent_requests(self, mock_get, request_count):
        #Synchronization barrier to ensure all threads start the API request at the same time.
        barrier = Barrier(request_count)

        def mock_api_response(*args, **kwargs):
            #Wait until all requests reach API call.
            barrier.wait(timeout=10)
            #Simulate a successful API response with a translated text.
            response = Mock()
            response.json.return_value = {
                "responseStatus": 200,
                "responseData": {
                    "translatedText": "Hola, mundo!"
                }
            }
            return response

        mock_get.side_effect = mock_api_response
        #Execute multiple translation requests concurrently using ThreadPoolExecutor.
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
            #Collect the results from all requests.
            results = [
                future.result(timeout=15)
                for future in futures
            ]
        #Verify that all requests returned the expected translated text and that the number of results matches the number of requests made.
        self.assertEqual(len(results), request_count)

        for result in results:
            self.assertEqual(result, "Hola, mundo!")
    #Test five simultaneous translation requests
    @patch("translator.requests.get")
    def test_five_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 5)
    #Test ten simultaneous translation requests
    @patch("translator.requests.get")
    def test_ten_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 10)
    #Test twenty simultaneous translation requests
    @patch("translator.requests.get")
    def test_twenty_simultaneous_requests(self, mock_get):
        self.run_concurrent_requests(mock_get, 20)

#Run all tests when the script is executed directly.
if __name__ == "__main__":
    unittest.main()
