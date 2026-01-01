# watch.py - ГАРАНТИРОВАННАЯ автоперезагрузка для Windows
import subprocess
import sys
import time
import os
from pathlib import Path

# 1. Команда для запуска сервера (БЕЗ --reload!)
SERVER_CMD = [sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

def start_server():
    """Запускает сервер и возвращает объект процесса"""
    print("\n" + "="*50)
    print("🚀 ЗАПУСКАЮ СЕРВЕР (без встроенной перезагрузки)")
    print("="*50)
    return subprocess.Popen(
        SERVER_CMD,
        stdout=sys.stdout,
        stderr=sys.stderr,
        text=True,
        encoding='utf-8'
    )

def main():
    process = start_server()
    print("\n👀 Наблюдаю за изменениями файлов .py в текущей папке...")
    print("📁 Текущая папка:", os.getcwd())
    print("⏸️  Для остановки нажмите Ctrl+C\n")
    
    # Словарь для хранения времени последнего изменения файлов
    last_mtimes = {}
    
    try:
        while True:
            changed = False
            
            # Рекурсивно ищем все .py файлы
            for py_file in Path(".").rglob("*.py"):
                try:
                    mtime = py_file.stat().st_mtime
                except:
                    continue
                
                # Если файл новый или изменился
                if last_mtimes.get(py_file) != mtime:
                    if py_file in last_mtimes:
                        print(f"\n🔄 Обнаружено изменение в: {py_file}")
                    last_mtimes[py_file] = mtime
                    changed = True
            
            # Если были изменения - перезапускаем сервер
            if changed:
                print("\n♻️ Перезапускаю сервер...")
                process.terminate()
                process.wait(timeout=5)
                process = start_server()
                # Даем серверу время на запуск перед следующей проверкой
                time.sleep(2)
            
            # Проверяем раз в секунду
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n👋 Останавливаю сервер...")
        process.terminate()
        process.wait()
        print("✅ Сервер остановлен. До свидания!")

if __name__ == "__main__":
    main()