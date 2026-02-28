
import random
import gensim.downloader as api
print("⏳ Loading AI model (glove-wiki-gigaword-50)... please wait...")
model = api.load("glove-wiki-gigaword-50")
print("✅ Model loaded successfully!\n")

def get_similar_words(seed_word, top_n=8):
    """Retrieve similar words for the given seed word."""
    try:
        similar_words = [word for word, _ in model.most_similar(seed_word, topn=top_n)]
        return similar_words
    except KeyError:
        return []

def create_paragraph(seed_word):
    """Generate a creative story using the seed word and its similar words."""
    similar_words = get_similar_words(seed_word)

    if not similar_words:
        return f"⚠️ Could not find similar words for '{seed_word}'. Try another word!"

    random.shuffle(similar_words)
    paragraph = (
        f"Once upon a time, a {seed_word} began its journey beyond imagination. "
        f"It encountered a mysterious {similar_words[0]} that changed its path forever. "
        f"Guided by whispers of {similar_words[1]} and echoes of {similar_words[2]}, "
        f"it ventured through lands filled with {similar_words[3]} and {similar_words[4]}. "
        f"Every step brought new lessons of {similar_words[5]} and {similar_words[6]}. "
        f"In the end, the {seed_word} realized that true {similar_words[7]} lies within discovery."
    )
    return paragraph
