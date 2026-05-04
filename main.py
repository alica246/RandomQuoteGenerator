import tkinter as tk
from tkinter import messagebox
import json
import os
import random

FILE_NAME = "quote_history.json"
quotes = [
    {
        "text": "Не бойся делать медленно, бойся стоять на месте.",
        "author": "Китайская пословица",
        "theme": "мотивация"
    },

    {
        "text": "Успех — это сумма маленьких усилий, повторяющихся изо дня в день.",
        "author": "Роберт Кольер",
        "theme": "успех"
    },

    {
        "text": "Знание — сила.",
        "author": "Фрэнсис Бэкон",
        "theme": "знания"
    },

    {
        "text": "Счастье зависит от нас самих.",
        "author": "Аристотель",
        "theme": "жизнь"
    },

    {
        "text": "Никогда не поздно стать тем, кем ты мог бы быть.",
        "author": "Джордж Элиот",
        "theme": "мотивация"
    }
]



history = []

def load_history():

    global history
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                history = json.load(file)
        except:
            history = []
    else:
        history = []





def save_history():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)





def update_history_list(data):
    listbox_history.delete(0, tk.END)



    for item in data:
        line = item["text"] + " — " + item["author"] + " (" + item["theme"] + ")"
        listbox_history.insert(tk.END, line)





def generate_quote():
    if len(quotes) == 0:
        messagebox.showerror("Ошибка", "Список цитат пуст")
        return
    quote = random.choice(quotes)
    label_text.config(text=quote["text"])
    label_author.config(text="Автор: " + quote["author"])
    label_theme.config(text="Тема: " + quote["theme"])
    history.append(quote)
    save_history()
    update_history_list(history)

def filter_history():
    author_filter = entry_filter_author.get().strip().lower()
    theme_filter = entry_filter_theme.get().strip().lower()

    filtered = []



    for item in history:
        ok = True



        if author_filter != "":
            if item["author"].lower() != author_filter:
                ok = False



        if theme_filter != "":
            if item["theme"].lower() != theme_filter:
                ok = False

        if ok:
            filtered.append(item)

    update_history_list(filtered)

def show_all_history():

    update_history_list(history)


def add_quote():

    text = entry_new_text.get().strip()
    author = entry_new_author.get().strip()
    theme = entry_new_theme.get().strip()



    if text == "" or author == "" or theme == "":
        messagebox.showerror("Ошибка", "Все поля для новой цитаты должны быть заполнены")

        return



    new_quote = {
        "text": text,
        "author": author,
        "theme": theme

    }



    quotes.append(new_quote)



    entry_new_text.delete(0, tk.END)
    entry_new_author.delete(0, tk.END)
    entry_new_theme.delete(0, tk.END)

    messagebox.showinfo("Успех", "Новая цитата добавлена")

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("900x700")

frame_top = tk.Frame(root)
frame_top.pack(pady=10)

btn_generate = tk.Button(frame_top, text="Сгенерировать цитату", command=generate_quote)
btn_generate.pack()

frame_quote = tk.Frame(root)
frame_quote.pack(pady=20)

label_text = tk.Label(frame_quote, text="Здесь будет цитата", font=("Arial", 14), wraplength=700)
label_text.pack(pady=5)

label_author = tk.Label(frame_quote, text="Автор: ")
label_author.pack(pady=5)

label_theme = tk.Label(frame_quote, text="Тема: ")
label_theme.pack(pady=5)

frame_filter = tk.Frame(root)
frame_filter.pack(pady=10)



tk.Label(frame_filter, text="Фильтр по автору").grid(row=0, column=0, padx=5, pady=5)
entry_filter_author = tk.Entry(frame_filter)
entry_filter_author.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_filter, text="Фильтр по теме").grid(row=0, column=2, padx=5, pady=5)
entry_filter_theme = tk.Entry(frame_filter)
entry_filter_theme.grid(row=0, column=3, padx=5, pady=5)



btn_filter = tk.Button(frame_filter, text="Применить фильтр", command=filter_history)
btn_filter.grid(row=0, column=4, padx=5, pady=5)

btn_show_all = tk.Button(frame_filter, text="Показать всю историю", command=show_all_history)
btn_show_all.grid(row=0, column=5, padx=5, pady=5)

frame_history = tk.Frame(root)
frame_history.pack(pady=10)

tk.Label(frame_history, text="История сгенерированных цитат").pack()

listbox_history = tk.Listbox(frame_history, width=120, height=15)
listbox_history.pack()


frame_add = tk.Frame(root)
frame_add.pack(pady=20)


tk.Label(frame_add, text="Новая цитата").grid(row=0, column=0, padx=5, pady=5)


tk.Label(frame_add, text="Текст").grid(row=1, column=0, padx=5, pady=5)
entry_new_text = tk.Entry(frame_add, width=50)
entry_new_text.grid(row=1, column=1, padx=5, pady=5)


tk.Label(frame_add, text="Автор").grid(row=2, column=0, padx=5, pady=5)
entry_new_author = tk.Entry(frame_add, width=50)
entry_new_author.grid(row=2, column=1, padx=5, pady=5)


tk.Label(frame_add, text="Тема").grid(row=3, column=0, padx=5, pady=5)
entry_new_theme = tk.Entry(frame_add, width=50)
entry_new_theme.grid(row=3, column=1, padx=5, pady=5)


btn_add = tk.Button(frame_add, text="Добавить новую цитату", command=add_quote)
btn_add.grid(row=4, column=0, columnspan=2, pady=10)

load_history()

update_history_list(history)

root.mainloop()


