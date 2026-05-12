import tkinter as tk
from tkinter import ttk, messagebox, Listbox, Scrollbar
import random
import json
import os
from datetime import datetime


class RandomQuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("700x600")
        self.root.resizable(True, True)

        # Загрузка данных
        self.quotes = []
        self.history = []
        self.load_data()

        # Установка стиля
        style = ttk.Style()
        style.theme_use('clam')

        # Создание GUI
        self.create_widgets()

        # Обновление фильтров
        self.update_filters()
        self.display_random_quote()

    def load_data(self):
        """Загрузка цитат и истории из JSON файлов"""
        # Загрузка цитат
        if os.path.exists('quotes.json'):
            try:
                with open('quotes.json', 'r', encoding='utf-8') as f:
                    self.quotes = json.load(f)
            except:
                self.quotes = []

        # Если нет цитат или файл пуст, создаём предопределённые
        if not self.quotes:
            self.quotes = [
                {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "theme": "жизнь"},
                {"text": "Будь тем изменением, которое хочешь видеть в мире.", "author": "Махатма Ганди", "theme": "мотивация"},
                {"text": "Тьма не может изгнать тьму: только свет может это сделать.", "author": "Мартин Лютер Кинг", "theme": "мудрость"},
                {"text": "Единственный способ делать великую работу — любить то, что делаешь.", "author": "Стив Джобс", "theme": "мотивация"},
                {"text": "Жизнь прекрасна, если ты сам её такой сделаешь.", "author": "Неизвестный", "theme": "жизнь"},
                {"text": "Путешествие в тысячу миль начинается с одного шага.", "author": "Лао-Цзы", "theme": "мудрость"},
                {"text": "Вставай и иди, не бойся препятствий.", "author": "Конфуций", "theme": "мотивация"},
                {"text": "Мечтай так, как будто будешь жить вечно.", "author": "Джим Рон", "theme": "жизнь"},
                {"text": "Сложное — это то, что можно сделать сразу.", "author": "Неизвестный", "theme": "мудрость"},
                {"text": "Ты — автор своей судьбы.", "author": "Сенека", "theme": "жизнь"}
            ]
            self.save_quotes()

        # Загрузка истории
        if os.path.exists('history.json'):
            try:
                with open('history.json', 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
            except:
                self.history = []

    def save_quotes(self):
        """Сохранение цитат в JSON"""
        with open('quotes.json', 'w', encoding='utf-8') as f:
            json.dump(self.quotes, f, ensure_ascii=False, indent=2)

    def save_history(self):
        """Сохранение истории в JSON"""
        with open('history.json', 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def create_widgets(self):
        """Создание виджетов интерфейса"""

        # Главный фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Отображение цитаты
        quote_frame = ttk.LabelFrame(main_frame, text="Текущая цитата", padding="10")
        quote_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))

        self.quote_text = tk.Text(quote_frame, height=5, wrap=tk.WORD, font=('Arial', 12), relief=tk.FLAT)
        self.quote_text.pack(fill=tk.BOTH, expand=True)

        self.author_label = ttk.Label(quote_frame, text="Автор: ", font=('Arial', 10, 'italic'))
        self.author_label.pack(anchor=tk.W, pady=(5, 0))

        # Кнопка генерации
        self.generate_btn = ttk.Button(main_frame, text="✨ Сгенерировать цитату", command=self.generate_quote, style="Accent.TButton")
        self.generate_btn.grid(row=1, column=0, columnspan=3, pady=(0, 20), sticky=tk.W)

        # --- Добавление новой цитаты ---
        add_frame = ttk.LabelFrame(main_frame, text="➕ Добавить новую цитату", padding="10")
        add_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Label(add_frame, text="Текст:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.new_quote_entry = tk.Text(add_frame, height=3, width=50, wrap=tk.WORD)
        self.new_quote_entry.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 5))

        ttk.Label(add_frame, text="Автор:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5))
        self.new_author_entry = ttk.Entry(add_frame, width=30)
        self.new_author_entry.grid(row=1, column=1, sticky=tk.W, pady=(0, 5))

        ttk.Label(add_frame, text="Тема:").grid(row=2, column=0, sticky=tk.W, padx=(0, 5))
        self.new_theme_entry = ttk.Entry(add_frame, width=30)
        self.new_theme_entry.grid(row=2, column=1, sticky=tk.W, pady=(0, 5))

        add_btn = ttk.Button(add_frame, text="Добавить", command=self.add_quote)
        add_btn.grid(row=3, column=1, sticky=tk.W, pady=(5, 0))

        # --- Фильтры ---
        filter_frame = ttk.LabelFrame(main_frame, text="🔍 Фильтрация", padding="10")
        filter_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Label(filter_frame, text="Автор:").grid(row=0, column=0, padx=(0, 10))
        self.author_filter = ttk.Combobox(filter_frame, values=[], width=25, state='readonly')
        self.author_filter.grid(row=0, column=1, padx=(0, 20))
        self.author_filter.bind('<<ComboboxSelected>>', self.filter_quotes)

        ttk.Label(filter_frame, text="Тема:").grid(row=0, column=2, padx=(0, 10))
        self.theme_filter = ttk.Combobox(filter_frame, values=[], width=25, state='readonly')
        self.theme_filter.grid(row=0, column=3)
        self.theme_filter.bind('<<ComboboxSelected>>', self.filter_quotes)

        clear_filter_btn = ttk.Button(filter_frame, text="Сбросить фильтры", command=self.clear_filters)
        clear_filter_btn.grid(row=1, column=0, columnspan=4, pady=(10, 0), sticky=tk.W)

        # --- История ---
        history_frame = ttk.LabelFrame(main_frame, text="📜 История цитат", padding="10")
        history_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # Создаём Listbox с прокруткой
        scrollbar = Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.history_listbox = Listbox(history_frame, height=10, yscrollcommand=scrollbar.set)
        self.history_listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_listbox.yview)

        # Кнопка очистки истории
        clear_history_btn = ttk.Button(main_frame, text="🗑 Очистить историю", command=self.clear_history)
        clear_history_btn.grid(row=5, column=0, sticky=tk.W)

        # Кнопка сохранения
        save_btn = ttk.Button(main_frame, text="💾 Сохранить всё", command=self.save_all)
        save_btn.grid(row=5, column=1, sticky=tk.W, padx=(10, 0))

        # Настройка весов для растягивания
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        history_frame.rowconfigure(0, weight=1)
        history_frame.columnconfigure(0, weight=1)

    def update_filters(self):
        """Обновление списков фильтров"""
        authors = sorted(set(quote["author"] for quote in self.quotes))
        themes = sorted(set(quote["theme"] for quote in self.quotes))

        authors.insert(0, "Все")
        themes.insert(0, "Все")

        self.author_filter['values'] = authors
        self.theme_filter['values'] = themes

        if not self.author_filter.get():
            self.author_filter.set("Все")
        if not self.theme_filter.get():
            self.theme_filter.set("Все")

    def get_filtered_quotes(self):
        """Получение отфильтрованного списка цитат"""
        filtered = self.quotes.copy()

        author = self.author_filter.get()
        if author and author != "Все":
            filtered = [q for q in filtered if q["author"] == author]

        theme = self.theme_filter.get()
        if theme and theme != "Все":
            filtered = [q for q in filtered if q["theme"] == theme]

        return filtered

    def generate_quote(self):
        """Генерация случайной цитаты"""
        filtered_quotes = self.get_filtered_quotes()

        if not filtered_quotes:
            messagebox.showwarning("Нет цитат", "Нет цитат, соответствующих выбранным фильтрам!")
            return

        quote = random.choice(filtered_quotes)
        self.display_quote(quote)

        # Добавление в историю
        history_entry = {
            "text": quote["text"],
            "author": quote["author"],
            "theme": quote["theme"],
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.append(history_entry)
        self.update_history_display()
        self.save_history()

    def display_quote(self, quote):
        """Отображение цитаты в интерфейсе"""
        self.quote_text.delete(1.0, tk.END)
        self.quote_text.insert(1.0, quote["text"])
        self.author_label.config(text=f"Автор: {quote['author']} | Тема: {quote['theme']}")

    def display_random_quote(self):
        """Отображение случайной цитаты при старте"""
        if self.quotes:
            random_quote = random.choice(self.quotes)
            self.display_quote(random_quote)

    def add_quote(self):
        """Добавление новой цитаты"""
        text = self.new_quote_entry.get(1.0, tk.END).strip()
        author = self.new_author_entry.get().strip()
        theme = self.new_theme_entry.get().strip()

        # Проверка на пустые строки
        if not text:
            messagebox.showerror("Ошибка", "Текст цитаты не может быть пустым!")
            return
        if not author:
            messagebox.showerror("Ошибка", "Автор не может быть пустым!")
            return
        if not theme:
            messagebox.showerror("Ошибка", "Тема не может быть пустой!")
            return

        # Добавление цитаты
        new_quote = {
            "text": text,
            "author": author,
            "theme": theme
        }
        self.quotes.append(new_quote)
        self.save_quotes()

        # Очистка полей
        self.new_quote_entry.delete(1.0, tk.END)
        self.new_author_entry.delete(0, tk.END)
        self.new_theme_entry.delete(0, tk.END)

        # Обновление фильтров
        self.update_filters()

        messagebox.showinfo("Успех", "Цитата успешно добавлена!")

    def filter_quotes(self, event=None):
        """Фильтрация цитат"""
        self.generate_quote()

    def clear_filters(self):
        """Сброс фильтров"""
        self.author_filter.set("Все")
        self.theme_filter.set("Все")
        self.filter_quotes()

    def update_history_display(self):
        """Обновление отображения истории"""
        self.history_listbox.delete(0, tk.END)
        for entry in reversed(self.history):
            display_text = f"{entry['date']} - {entry['author']}: {entry['text'][:50]}..."
            self.history_listbox.insert(tk.END, display_text)

    def clear_history(self):
        """Очистка истории"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.history = []
            self.update_history_display()
            self.save_history()
            messagebox.showinfo("Успех", "История очищена!")

    def save_all(self):
        """Сохранение всех данных"""
        self.save_quotes()
        self.save_history()
        messagebox.showinfo("Успех", "Все данные сохранены!")


def main():
    root = tk.Tk()
    app = RandomQuoteGenerator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
