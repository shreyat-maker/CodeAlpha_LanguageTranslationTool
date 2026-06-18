from deep_translator import GoogleTranslator

text = input("Enter text: ")
source = input("Source language code: ")
target = input("Target language code: ")

translated = GoogleTranslator(
    source=source,
    target=target
).translate(text)

print("Translated Text:", translated)
