import argparse
import os
import re

parser = argparse.ArgumentParser(description="Log analyzer")
parser.add_argument("path", help="Full path to the directory with log files")
parser.add_argument("-t", "--text", required=True, help="Text to search in logs")
args = parser.parse_args()

search_text = args.text.lower()
num_words_search = len(args.text.split())
date_pattern = re.compile(r"^\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}\.\d{3}")

if not os.path.isdir(args.path):
    print(f"Ошибка: папка '{args.path}' не найдена.")
else:
    for filename in os.listdir(args.path):
        file_path = os.path.join(args.path, filename)
        if not os.path.isfile(file_path):
            continue

        logs_dict = {}
        current_date = None

        try:
            with open(file_path, encoding="utf-8") as file:
                for line in file:
                    match = date_pattern.match(line)
                    if match:
                        current_date = match.group(0)
                        logs_dict[current_date] = line.strip()
                    elif current_date:
                        logs_dict[current_date] += "\n" + line.rstrip()
        except (UnicodeDecodeError, PermissionError) as error:
            print(f"Не удалось прочитать файл {filename}: {error}")
            continue

        for date, text in logs_dict.items():
            if search_text in text.lower():
                words = text.split()
                for i in range(len(words) - num_words_search + 1):
                    phrase = " ".join(words[i:i + num_words_search])
                    if search_text in phrase.lower():
                        start = max(0, i - 5)
                        end = min(len(words), i + num_words_search + 5)
                        snippet = " ".join(words[start:end])
                        print(f"Файл: {filename} | Время ошибки: {date}")
                        print(f"Фрагмент: ... {snippet} ...")
                        print("-" * 100)
