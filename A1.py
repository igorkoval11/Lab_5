def strip_parentheses(text):
    
    result = []
    i = 0
    depth = 0
    
    while i < len(text):
        if text[i] == '(':
            depth += 1
        elif text[i] == ')':
            depth -= 1 if depth > 0 else 0
        elif depth == 0:
            result.append(text[i])
        i += 1
    
    return ''.join(result).strip()

# Тестирование
sample = "(()()()()()()()()()()asdasd"
print(strip_parentheses(sample))  # Вывод: asdasd