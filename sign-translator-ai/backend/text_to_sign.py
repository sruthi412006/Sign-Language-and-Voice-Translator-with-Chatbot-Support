import os

def text_to_sign(text, language):
    result = []

    # ✅ Clean language input (VERY IMPORTANT)
    language = language.lower().strip()

    print("\n===== DEBUG INFO =====")
    print("TEXT:", text)
    print("LANGUAGE:", language)
    print("LOOKING IN:", f"static/{language}/alphabets/")
    print("======================\n")

    text = text.lower().strip()

    for char in text:

        # 🔤 Alphabets
        if char.isalpha():

            path = f"static/{language}/alphabets/{char.upper()}.jpg"

            if os.path.exists(path):
                result.append(path)
            else:
                print("❌ Missing file:", path)

        # 🔢 Numbers
        elif char.isdigit():

            path = f"static/{language}/numbers/{char}.jpg"

            if os.path.exists(path):
                result.append(path)
            else:
                print("❌ Missing file:", path)

        # 🚫 Ignore spaces & symbols
        else:
            continue

    return result