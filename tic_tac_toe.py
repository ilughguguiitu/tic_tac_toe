from tkinter import *
from tkinter import ttk

CROSS = '\u274C'
CIRCLE = '\U0001F7E2'
PINK = '#ffc0cb'

cross_turn = True

cage = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]

for cage_row in cage:
    print(cage_row)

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

for c in range(3): root.columnconfigure(index=c, weight=1)
for r in range(3): root.rowconfigure(index=r, weight=1)

all_buttons = []

for r in range(3):
    row_buttons = []
    for c in range(3):
        btn = ttk.Button(text=cage[r][c])
        btn.grid(row=r, column=c, ipadx=6, ipady=6, padx=4, pady=4, sticky=NSEW)
        row_buttons.append(btn)
    all_buttons.append(row_buttons)
winner_text = ttk.Label()
winner_text.grid(row=3, column=0, columnspan=3, ipadx=6, ipady=6, padx=4, pady=4)


def clicked(event):
    global cross_turn
    global cage

    cliked_btn = event.widget

    # print(cliked_btn.state())
    # print(cliked_btn.grid_info())

    if 'disabled' not in cliked_btn.state():
        if cross_turn:
            cliked_btn['text'] = CROSS
        else:
            cliked_btn['text'] = CIRCLE
        cross_turn = not cross_turn
        cliked_btn['state'] = 'disabled'
        current_row = cliked_btn.grid_info()['row']
        current_column = cliked_btn.grid_info()['column']
        cage[current_row][current_column] = cliked_btn['text']

        win_obj = check_win(cage)

        if win_obj is not None:
            disable_all_buttons()
            global all_buttons
            for coordinates in win_obj['Cells']:
                global style
                style.configure('Pink.TButton', background=PINK)
                style.map('Pink.TButton',
                          background=[('active', PINK), ('disabled', PINK)])
                all_buttons[coordinates[0]][coordinates[1]].config(style='Pink.TButton')
                print(all_buttons[coordinates[0]][coordinates[1]].grid_info())

                global winner_text
                winner_text['text'] = 'Winner: ' + win_obj['Winner']


def check_win(l_cage):
    for row in range(3):
        if l_cage[row][0] != '' and l_cage[row][0] == l_cage[row][1] and l_cage[row][0] == l_cage[row][2]:
            return {
                'Winner': l_cage[row][0],
                'Cells': [
                    (row, 0), (row, 1), (row, 2)
                ]
            }

    for column in range(3):
        if l_cage[0][column] != '' and l_cage[0][column] == l_cage[1][column] and l_cage[0][column] == l_cage[2][column]:
            return {
                'Winner': l_cage[0][column],
                'Cells': [
                    (0, column), (1, column), (2, column)
                ]
            }

    if l_cage[2][0] != '' and l_cage[2][0] == l_cage[1][1] and l_cage[2][0] == l_cage[0][2]:
        return {
                'Winner': l_cage[2][0],
                'Cells': [
                    (2, 0), (1, 1), (0, 2)
                ]
            }

    if l_cage[0][0] != '' and l_cage[0][0] == l_cage[1][1] and l_cage[0][0] == l_cage[2][2]:
        return {
                'Winner': l_cage[0][0],
                'Cells': [
                    (0, 0), (1, 1), (2, 2)
                ]
            }


def disable_all_buttons():
    global all_buttons
    for buttons_row in all_buttons:
        for button in buttons_row:
            button['state'] = 'disabled'


# привязка события к кнопкам ttk.Button
root.bind_class("TButton", "<ButtonPress-1>", clicked)

root.mainloop()
