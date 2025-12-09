def generate_acronym(phrase):
   
    # Разбиваем фразу на слова и фильтруем короткие слова
    significant_words = [word for word in phrase.split() if len(word) >= 3]
    
    # Формируем акроним из первых букв
    abbreviation = ''.join(word[0].upper() for word in significant_words)
    
    return abbreviation

# Тестирование
test_cases = [
    "New York City",
    "Yanka Kupala State University of Grodno",
    "World Health Organization",
    "North Atlantic Treaty Organization"
]

for test in test_cases:
    result = generate_acronym(test)
    print(f"'{test}' → '{result}'")