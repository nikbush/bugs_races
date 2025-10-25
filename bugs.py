import multiprocessing
import time
import random
import sys
import os

def beetle_animation(process_id, delay_range=()):
    """
    Анимация жука для одного процесса
    
    Args:
        process_id: ID процесса (определяет строку)
        delay_range: диапазон случайных задержек (min, max)
    """
    beetles = ['🐞', '🐛', '🪲', '🦗', '🪳', '🐜']
    beetle = random.choice(beetles)
    
    line_number = process_id + 3
    
    try:
        position = 0
        terminal_width = 80
        
        while True:
            delay = random.uniform(*delay_range)
            time.sleep(delay)
            
            sys.stdout.write(f"\033[{line_number};{position}H ")
            sys.stdout.flush()
            
            position = (position + 1) % terminal_width
            
            sys.stdout.write(f"\033[{line_number};{position}H{beetle}")
            sys.stdout.flush()
            
    except KeyboardInterrupt:
        sys.stdout.write(f"\033[{line_number};0H\033[K")
        sys.stdout.flush()

def clear_screen():
    """Очистка экрана и установка курсора в начальное положение"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Анимация жуков (Ctrl+C для выхода)")
    print("=" * 40)

def main():
    num_beetles = 5
    
    clear_screen()
    
    processes = []
    for i in range(num_beetles):
        process = multiprocessing.Process(
            target=beetle_animation, 
            args=(i, (0.1, 1.0))
        )
        process.start()
        processes.append(process)
    
    try:
        for process in processes:
            process.join()
    except KeyboardInterrupt:
        time.sleep(1)
        print("\n\nBuy! Buy! Buy!")
        for process in processes:
            process.terminate()
        
        sys.stdout.write(f"\033[{num_beetles + 3};0H")
        sys.stdout.flush()

if __name__ == "__main__":
    main()