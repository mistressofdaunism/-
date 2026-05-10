import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("700x500")

        self.filename = "expenses.json"
        self.expenses = self.load_data()

        # Поля ввода
        self.setup_ui()
        self.update_table(self.expenses)

    def setup_ui(self):
        # Фрейм для ввода данных
        input_frame = tk.LabelFrame(self.root, text="Добавить новый расход", padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(input_frame, text="Сумма:").grid(row=0, column=0)
        self.amount_entry = tk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=1, padx=5)

        tk.Label(input_frame, text="Категория:").grid(row=0, column=2)
        self.category_entry = ttk.Combobox(input_frame, values=["Еда", "Транспорт", "Развлечения", "Жилье", "Другое"])
        self.category_entry.grid(row=0, column=3, padx=5)

        tk.Label(input_frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=1, column=0, pady=5)
        self.date_entry = tk.Entry(input_frame)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=1, column=1, padx=5)

        add_btn = tk.Button(input_frame, text="Добавить расход", command=self.add_expense, bg="#4caf50", fg="white")
        add_btn.grid(row=1, column=2, columnspan=2, sticky="we", padx=5)

        # Фрейм фильтрации
        filter_frame = tk.LabelFrame(self.root, text="Фильтрация и Итоги", padx=10, pady=10)
        filter_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(filter_frame, text="От:").grid(row=0, column=0)
        self.date_from = tk.Entry(filter_frame, width=12)
        self.date_from.grid(row=0, column=1)

        tk.Label(filter_frame, text="До:").grid(row=0, column=2)
        self.date_to = tk.Entry(filter_frame, width=12)
        self.date_to.grid(row=0, column=3)

        filter_btn = tk.Button(filter_frame, text="Фильтровать", command=self.apply_filter)
        filter_btn.grid(row=0, column=4, padx=10)

        self.total_label = tk.Label(filter_frame, text="Итого: 0", font=("Arial", 10, "bold"))
        self.total_label.grid(row=0, column=5, padx=20)

        # Таблица
        self.tree = ttk.Treeview(self.root, columns=("Дата", "Категория", "Сумма"), show="headings")
        self.tree.heading("Дата", text="Дата")
        self.tree.heading("Категория", text="Категория")
        self.tree.heading("Сумма", text="Сумма")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def add_expense(self):
        amount = self.amount_entry.get()
        category = self.category_entry.get()
        date_str = self.date_entry.get()

        # Валидация
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Сумма должна быть положительным числом!")
            return

        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД")
            return

        if not category:
            messagebox.showerror("Ошибка", "Выберите категорию!")
            return

        # Сохранение
        new_item = {"date": date_str, "category": category, "amount": amount}
        self.expenses.append(new_item)
        self.save_data()
        self.update_table(self.expenses)
        
        # Очистка полей
        self.amount_entry.delete(0, tk.END)

    def apply_filter(self):
        d_from = self.date_from.get()
        d_to = self.date_to.get()
        
        filtered = []
        for ex in self.expenses:
            date_obj = ex['date']
            if d_from and date_obj < d_from: continue
            if d_to and date_obj > d_to: continue
            filtered.append(ex)
        
        self.update_table(filtered)

    def update_table(self, data_list):
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        total = 0
        for ex in data_list:
            self.tree.insert("", "end", values=(ex['date'], ex['category'], f"{ex['amount']:.2f}"))
            total += ex['amount']
        
        self.total_label.config(text=f"Итого: {total:.2f}")

    def load_data(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()