import requests

#MyMemory API endpoint used to process translations.

API_URL = "https://api.mymemory.translated.net/get"

def translate_text(text, source_language, target_language):
    """Translate message using MyMemory API."""

    #Check that message isn't empty

    if not text.strip():
        raise ValueError("Message cannot be empty.")
    #MyMemory max 500byte per request
    if len(text.encode('utf-8')) > 500:
        raise ValueError("Message exceeds maximum length of 500 bytes.")
    #Use Latin American Spanish language.
    
    if target_language == "es":
        target_language = "es-419"
    #Prepare the text and language pair for the API request.
    parameters = {
        "q": text,
        "langpair": f"{source_language}|{target_language}"
    }
    #Send translation request to MyMemory API
    response = requests.get(
        API_URL,
        params=parameters,
        timeout=15
    )
    #Raise and error if the HTTP request was unsuccessful.
    response.raise_for_status()
    #Convert the API response to JSON response
    data = response.json()
    #Check for API response status
    if data.get("responseStatus") != 200:
        raise RuntimeError(data.get("responseDetails", "Unknown error occurred during translation."))
    #Extract and return translated text
    translated_text = data.get("responseData", {}).get("translatedText")
    if not translated_text:
        raise RuntimeError("Translation failed: No translated text returned.")
    return translated_text
