import sys
from pynput import mouse

print('Натисніть Ctrl+C у консолі для виходу.')

# Функція спрацьовує ОДИН раз за кожен клік
def on_click(x, y, button, pressed):
    # pressed=True — коли кнопку натиснули, pressed=False — коли відпустили
    if pressed and button == mouse.Button.left:
        # Форматуємо рядок з координатами
        position_str = f"X: {str(x).rjust(4)} Y: {str(y).rjust(4)}"
        
        # Виводимо координати з поверненням каретки, щоб рядок оновлювався
        sys.stdout.write(position_str + '\r')
        sys.stdout.flush()

try:

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()
except KeyboardInterrupt:
    print('\nПрограма завершила роботу.')