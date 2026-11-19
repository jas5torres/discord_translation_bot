from translator import translate_text

result = translate_text("Hello, world!", "en", "es")

print("English to Spanish translation:", result)

result = translate_text("Hola, como estás?", "es", "en")
print("\nSpanish to English translation:", result)