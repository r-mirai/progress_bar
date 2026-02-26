import tkinter as tk
from tkinter import messagebox
import random

START_PERCENT = 100
DECREMENT = 10 

root = tk.Tk()
root.title("Прогресс-бар поведения")

progress = tk.DoubleVar(value=START_PERCENT)

# Функция обновления прогресс-бара и проверки зон
def update_progress():
    current = progress.get() - DECREMENT
    if current < 0:
        current = 0
    progress.set(current)
    update_bar_color(current)
    check_reward(current)

# Функция изменения цвета прогресс-бара
def update_bar_color(value):
    if value > 70:
        bar.config(bg="green")
    elif value > 40:
        bar.config(bg="yellow")
    else:
        bar.config(bg="red")

# Функция проверки награды
def check_reward(value):
    if value > 70:
        chance = 1.0  # 100%
    elif value > 40:
        chance = 0.5  # 50%
    else:
        chance = 0.1  # 10%
    
    if value == 0:  # при 0% можно сразу показать, что конфеты не будет
        messagebox.showinfo("Результат", "Прогресс упал до 0%, конфеты не будет!")
        return
    
    if random.random() < chance:
        messagebox.showinfo("Результат", f"Дети получают конфеты! ({int(chance*100)}% шанс)")
    else:
        messagebox.showinfo("Результат", f"Конфеты не получены ({int(chance*100)}% шанс)")

# Прогресс-бар как рамка
bar_frame = tk.Frame(root, width=300, height=30, bg="white", relief="sunken", bd=2)
bar_frame.pack(pady=20)

bar = tk.Frame(bar_frame, width=300, height=30, bg="green")
bar.pack(fill='x')

# Кнопка "Шумели – уменьшаем прогресс"
button = tk.Button(root, text="Нарушение поведения", command=update_progress)
button.pack(pady=20)

# Функция для динамического обновления ширины прогресс-бара
def refresh_bar():
    bar_width = int(3 * progress.get())  # 300px соответствует 100%
    bar.config(width=bar_width)
    root.after(100, refresh_bar)

refresh_bar()
root.mainloop()