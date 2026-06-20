import pyautogui
import tkinter as tk
import keyboard
import time

root = tk.Tk()
root.title("REPORT SPAM")
root.geometry("300x310")

is_running = False

label_status = tk.Label(root, text="СТАТУС: ОЧІКУВАННЯ", fg="blue", font=("Arial", 10, "bold"))
label_status.pack(pady=2)

label1 = tk.Label(root, text="0", font=("Arial", 14))
label1.pack(pady=5)


def stop_clicking(e=None):
    global is_running
    is_running = False
    label_status.config(text="СТАТУС: ЗУПИНЕНО (L)", fg="red")
    print("Кліки зупинено користувачем!")


keyboard.on_press_key("l", stop_clicking)


def report_player(player_x, player_y):
    global is_running

    if player_x == 0 and player_y == 0:
        is_running = True
        label_status.config(text="СТАТУС: АКТИВНО", fg="green")
        return

    is_running = True
    label_status.config(text="СТАТУС: АКТИВНО", fg="green")

    while is_running:
        
        if not is_running: break
        pyautogui.click(x=player_x, y=player_y, button='left', clicks=1)
        time.sleep(0.15)
        

        if not is_running: break
        pyautogui.click(x=744, y=534, button='left', clicks=1)
        time.sleep(0.15)
        
  
        if not is_running: break
        pyautogui.click(x=1169, y=714, button='left', clicks=1)
        time.sleep(0.15)
        

        if is_running:
            current_value = int(label1.cget("text"))
            label1.config(text=str(current_value + 1))
        

        root.update()



but2 = tk.Button(root, text="2 Player", command=lambda: report_player(1514, 413))
but2.pack(fill='x', padx=20, pady=2)

but3 = tk.Button(root, text="3 Player", command=lambda: report_player(1516, 438))
but3.pack(fill='x', padx=20, pady=2)

but4 = tk.Button(root, text="4 Player", command=lambda: report_player(1513, 465))
but4.pack(fill='x', padx=20, pady=2)

but6 = tk.Button(root, text="6 Player", command=lambda: report_player(1512, 666))
but6.pack(fill='x', padx=20, pady=2)

but7 = tk.Button(root, text="7 Player", command=lambda: report_player(1506, 689))
but7.pack(fill='x', padx=20, pady=2)

but8 = tk.Button(root, text="8 Player", command=lambda: report_player(1523, 709))
but8.pack(fill='x', padx=20, pady=2)


but_reset = tk.Button(root, text="Увімкнути назад макрос", command=lambda: report_player(0,0))
but_reset.pack(fill='x', padx=20, pady=5)

print('Програма запущена. Натисніть клавішу L (англійську) для екстреної зупинки.')

root.mainloop()