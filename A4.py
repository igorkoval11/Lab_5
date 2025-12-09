#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Генетический поиск - анализ белковых последовательностей
Автор: Игорь Ковалевский
"""

class ProteinAnalyzer:
    """Класс для работы с белковыми последовательностями и выполнения команд"""
    
    def __init__(self):
        self.author = "Игорь Ковалевский"
        self.title = "Генетический поиск"
        self.separator = "-" * 74
        self.sequences_data = {}
        self.sequences_file = "sequences.0.txt"
        self.commands_file = "commands.0.txt"
        self.output_file = "genedata.0.txt"
        
    def expand_rle_sequence(self, encoded):
        """Раскодирование RLE-сжатия (3A → AAA)"""
        decoded_chars = []
        position = 0
        length = len(encoded)
        
        while position < length:
            current_char = encoded[position]
            
            # Проверяем, является ли текущий символ цифрой 3-9
            if current_char.isdigit() and '3' <= current_char <= '9':
                repeat_count = int(current_char)
                
                # Проверяем, есть ли следующий символ для повторения
                if position + 1 < length:
                    next_char = encoded[position + 1]
                    decoded_chars.append(next_char * repeat_count)
                    position += 2
                    continue
            
            decoded_chars.append(current_char)
            position += 1
        
        return ''.join(decoded_chars)
    
    def load_protein_database(self):
        """Загрузка базы данных белков из файла"""
        proteins_database = {}
        
        try:
            with open(self.sequences_file, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    columns = line.split('\t')
                    if len(columns) >= 3:
                        protein_id = columns[0].strip()
                        organism = columns[1].strip()
                        encoded_chain = columns[2].strip()
                        
                        # Декодируем цепочку
                        decoded_chain = self.expand_rle_sequence(encoded_chain)
                        
                        proteins_database[protein_id] = {
                            'organism': organism,
                            'chain': decoded_chain
                        }
        
        except FileNotFoundError:
            print(f"Ошибка: файл {self.sequences_file} не найден")
            return {}
        
        self.sequences_data = proteins_database
        return proteins_database
    
    def parse_instructions(self):
        """Чтение и парсинг команд из файла"""
        instruction_list = []
        
        try:
            with open(self.commands_file, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        parts = [part.strip() for part in line.split('\t') if part.strip()]
                        if parts:
                            instruction_list.append(parts)
        
        except FileNotFoundError:
            print(f"Ошибка: файл {self.commands_file} не найден")
        
        return instruction_list
    
    def find_sequence_pattern(self, pattern):
        """Поиск паттерна во всех белковых цепочках"""
        decoded_pattern = self.expand_rle_sequence(pattern)
        matches = []
        
        for protein_id, data in self.sequences_data.items():
            if decoded_pattern in data['chain']:
                matches.append((data['organism'], protein_id))
        
        return matches
    
    def compare_proteins(self, protein_a, protein_b):
        """Сравнение двух белков и подсчет различий"""
        # Проверяем существование белков
        missing = []
        if protein_a not in self.sequences_data:
            missing.append(protein_a)
        if protein_b not in self.sequences_data:
            missing.append(protein_b)
        
        if missing:
            return False, f"Отсутствуют: {', '.join(missing)}"
        
        # Получаем цепочки
        chain_a = self.sequences_data[protein_a]['chain']
        chain_b = self.sequences_data[protein_b]['chain']
        
        # Сравниваем позиции
        min_length = min(len(chain_a), len(chain_b))
        differences = 0
        
        for i in range(min_length):
            if chain_a[i] != chain_b[i]:
                differences += 1
        
        # Учитываем разницу в длине
        differences += abs(len(chain_a) - len(chain_b))
        
        return True, str(differences)
    
    def find_most_common_aminoacid(self, protein_id):
        """Поиск наиболее часто встречающейся аминокислоты"""
        if protein_id not in self.sequences_data:
            return False, f"Отсутствует: {protein_id}"
        
        chain = self.sequences_data[protein_id]['chain']
        frequency = {}
        
        # Подсчет частоты аминокислот
        for aminoacid in chain:
            frequency[aminoacid] = frequency.get(aminoacid, 0) + 1
        
        # Находим максимальную частоту
        max_frequency = max(frequency.values())
        
        # Выбираем аминокислоты с максимальной частотой
        candidates = [aa for aa, count in frequency.items() if count == max_frequency]
        
        # Сортируем по алфавиту и выбираем первую
        most_common = sorted(candidates)[0]
        
        return True, f"{most_common}\t{max_frequency}"
    
    def format_search_results(self, results):
        """Форматирование результатов поиска"""
        if not results:
            return ["НЕ НАЙДЕНО"]
        
        formatted = ["организм\t\t\tбелок"]
        for organism, protein in results:
            formatted.append(f"{organism}\t\t{protein}")
        
        return formatted
    
    def process_commands(self, commands):
        """Обработка списка команд"""
        output_lines = []
        
        output_lines.append(self.author)
        output_lines.append(self.title)
        output_lines.append(self.separator)
        
        for command_num, cmd_parts in enumerate(commands, 1):
            if not cmd_parts:
                continue
                
            command_type = cmd_parts[0].lower()
            
            # Формируем заголовок команды
            if command_type == "search" and len(cmd_parts) >= 2:
                header = self.expand_rle_sequence(cmd_parts[1])
            elif command_type == "diff" and len(cmd_parts) >= 3:
                header = f"{cmd_parts[1]}\t{cmd_parts[2]}"
            elif command_type == "mode" and len(cmd_parts) >= 2:
                header = cmd_parts[1]
            else:
                header = "\t".join(cmd_parts[1:]) if len(cmd_parts) > 1 else ""
            
            output_lines.append(f"{command_num:03d}   {command_type:<5}   {header}")
            
            # Выполняем команду
            if command_type == "search" and len(cmd_parts) >= 2:
                matches = self.find_sequence_pattern(cmd_parts[1])
                output_lines.extend(self.format_search_results(matches))
                
            elif command_type == "diff" and len(cmd_parts) >= 3:
                success, result = self.compare_proteins(cmd_parts[1], cmd_parts[2])
                output_lines.append("Разница в аминокислотах:")
                output_lines.append(result)
                
            elif command_type == "mode" and len(cmd_parts) >= 2:
                success, result = self.find_most_common_aminoacid(cmd_parts[1])
                output_lines.append("Частота аминокислот:")
                if success:
                    aminoacid, count = result.split("\t")
                    output_lines.append(f"{aminoacid}\t{count}")
                else:
                    output_lines.append(result)
                    
            else:
                output_lines.append("НЕИЗВЕСТНАЯ КОМАНДА")
            
            output_lines.append(self.separator)
        
        return output_lines
    
    def execute_analysis(self):
        """Основной метод выполнения анализа"""
        print("Загрузка базы данных белков...")
        self.load_protein_database()
        
        print("Чтение команд...")
        commands = self.parse_instructions()
        
        print("Обработка команд...")
        results = self.process_commands(commands)
        
        print(f"Сохранение результатов в {self.output_file}...")
        with open(self.output_file, 'w', encoding='utf-8') as output_file:
            for line in results:
                output_file.write(line + "\n")
        
        print("Анализ завершен успешно!")

# Запуск программы
if __name__ == "__main__":
    analyzer = ProteinAnalyzer()
    analyzer.execute_analysis()