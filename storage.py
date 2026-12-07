import os
import json

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")

def ensure_data_dir():
    """Membuat folder data jika belum ada."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR, exist_ok=True)

def load_tasks():
    """Membaca data tugas dari file data/tasks.json. 
    Mengembalikan list kosong jika file tidak ada atau rusak/kosong."""
    ensure_data_dir()
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            data = json.loads(content)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, IOError):
        # Jika file korup atau error saat membaca, kembalikan list kosong
        return []

def save_tasks(tasks):
    """Menyimpan data tugas ke file data/tasks.json."""
    ensure_data_dir()
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"Error saat menyimpan tugas: {e}")
        return False

def add_task(title, description=""):
    """Menambahkan tugas baru dengan ID unik, judul, deskripsi, dan status selesai (False)."""
    tasks = load_tasks()
    # Tentukan ID baru (increment dari max ID yang ada, atau 1 jika kosong)
    new_id = max([task.get("id", 0) for task in tasks], default=0) + 1
    new_task = {
        "id": new_id,
        "title": title.strip(),
        "description": description.strip(),
        "completed": False
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return new_task

def complete_task(task_id):
    """Menandai tugas sebagai selesai berdasarkan ID."""
    tasks = load_tasks()
    for task in tasks:
        if task.get("id") == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return True
    return False

def delete_task(task_id):
    """Menghapus tugas berdasarkan ID."""
    tasks = load_tasks()
    initial_length = len(tasks)
    tasks = [task for task in tasks if task.get("id") != task_id]
    if len(tasks) < initial_length:
        save_tasks(tasks)
        return True
    return False
