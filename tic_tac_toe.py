from tkinter import *
from tkinter import ttk

CROSS = '\u274C'
CIRCLE = '\U0001F7E2'
PINK = '#ffc0cb'

cross_turn = True

cage = [["", "", ""] for _ in range(3)]

root = Tk()
root.title("Tic Tac Toe")
root.geometry("500x500")

style = ttk.Style()
style.theme_use("default")  # используем тему, которая позволяет менять цвет кнопок

# Стиль обычных кнопок
style.configure('TButton', font=('Arial', 24), padding=6, relief='flat')

# Стиль для победных кнопок
style.configure('Pink.TButton', background=PINK, relief='flat', padding=6)
style.map('Pink.TButton',
          background=[('disabled', PINK)],
          foreground=[('disabled', 'black')])

# Настройка сетки
for r in range(3):
    root.rowconfigure(r, weight=1)
    root.columnconfigure(r, weight=1)

all_buttons = []

# Создание кнопок
for r in range(3):
    row_buttons = []
    for c in range(3):
        btn = ttk.Button(root, text="")
        btn.grid(row=r, column=c, sticky=NSEW, padx=4, pady=4)
        row_buttons.append(btn)
    all_buttons.append(row_buttons)

winner_text = ttk.Label(root, text="", font=('Arial', 18))
winner_text.grid(row=3, column=0, columnspan=3, pady=10)

# Функция клика
def clicked(event):
    global cross_turn, cage

    cliked_btn = event.widget

    if cliked_btn.instate(['!disabled']):
        if cross_turn:
            cliked_btn['text'] = CROSS
        else:
            cliked_btn['text'] = CIRCLE
        cross_turn = not cross_turn

        cliked_btn.state(['disabled'])

        row = cliked_btn.grid_info()['row']
        col = cliked_btn.grid_info()['column']
        cage[row][col] = cliked_btn['text']

        win_obj = check_win(cage)
        if win_obj is not None:
            disable_all_buttons()
            for r, c in win_obj['Cells']:
                all_buttons[r][c].config(style='Pink.TButton')
            winner_text['text'] = f"Winner: {win_obj['Winner']}"

# Проверка победы
def check_win(board):
    # строки
    for r in range(3):
        if board[r][0] != '' and board[r][0] == board[r][1] == board[r][2]:
            return {'Winner': board[r][0], 'Cells': [(r, 0), (r, 1), (r, 2)]}
    # столбцы
    for c in range(3):
        if board[0][c] != '' and board[0][c] == board[1][c] == board[2][c]:
            return {'Winner': board[0][c], 'Cells': [(0, c), (1, c), (2, c)]}
    # диагонали
    if board[0][0] != '' and board[0][0] == board[1][1] == board[2][2]:
        return {'Winner': board[0][0], 'Cells': [(0, 0), (1, 1), (2, 2)]}
    if board[0][2] != '' and board[0][2] == board[1][1] == board[2][0]:
        return {'Winner': board[0][2], 'Cells': [(0, 2), (1, 1), (2, 0)]}

# Отключение всех кнопок
def disable_all_buttons():
    for row in all_buttons:
        for btn in row:
            btn.state(['disabled'])

# Привязка события ко всем кнопкам
root.bind_class("TButton", "<ButtonPress-1>", clicked)

root.mainloop()
