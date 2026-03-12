import csv
import re

def process_texts_to_csv():
    print("Введите блоки текста (разделяйте каждый блок пустой строкой):")
    print("Для завершения введите пустую строку дважды.")
    
    # Читаем все блоки
    all_input = []
    empty_count = 0
    
    while empty_count < 2:
        line = input()
        if line.strip() == "":
            empty_count += 1
        else:
            empty_count = 0
        all_input.append(line)
    
    # Группируем по пустым строкам
    blocks = []
    current_block = []
    
    for line in all_input:
        if line.strip() == "" and current_block:
            blocks.append('\n'.join(current_block))
            current_block = []
        else:
            current_block.append(line)
    
    # Добавляем последний блок, если есть
    if current_block:
        blocks.append('\n'.join(current_block))
    
    blocks = [block.strip() for block in blocks if block.strip()]
    
    if not blocks:
        print("Нет текста для обработки!")
        return
    
    # Обрабатываем каждый блок
    rows = []
    for block_text in blocks:
        lines = block_text.strip().split('\n')
        if not lines:
            continue
            
        title = lines[0].strip()  # Первая строка - название
        
        # Собираем все пункты в одну строку с \\
        bullets = []
        for line in lines[1:]:
            bullets.append(line.strip())
        
        bullets_text = '\\\\'.join(bullets)
        rows.append([title, bullets_text])
    
    # Записываем в CSV
    with open('cosmetics.csv', 'w', newline='', encoding='cp1251') as f:
        writer = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL)
        writer.writerows(rows)
    
    print(f"\n✅ CSV файл успешно создан: output.csv ({len(rows)} строк)")
    print("\nСодержимое файла:")
    print("Название | Пункты")
    print("-" * 50)
    for title, bullets in rows:
        print(f"{title} | {bullets[:50]}...")

# Запуск
if __name__ == "__main__":
    process_texts_to_csv()
