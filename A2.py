import re

def extract_sentences_from_text(text):
   
    # Регулярное выражение для разделения по . ! ? с последующими пробелами
    pattern = r'[.!?]+(?:\s+|$)'
    
    # Разделяем текст, сохраняя разделители в результатах
    parts = re.split(pattern, text)
    
    # Фильтруем пустые строки и убираем пробелы
    sentences = [part.strip() for part in parts if part.strip()]
    
    return sentences

# Пример использования
paragraph = "He jests at scars.   That never felt a wound! Hello, friend! Are you OK?"
all_sentences = extract_sentences_from_text(paragraph)

# Вывод результатов
for i, sentence in enumerate(all_sentences, 1):
    print(f"{i}. {sentence}")

print(f"\nВсего предложений: {len(all_sentences)}")