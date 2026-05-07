from ner_model import extract_entities

print("🧠 Named Entity Recognition System")

while True:

    text = input("\nEnter text (or 'exit'): ")

    if text.lower() == "exit":
        break

    entities = extract_entities(text)

    print("\n🏷️ Entities Found:\n")

    for entity, label in entities:
        print(f"{entity} → {label}")