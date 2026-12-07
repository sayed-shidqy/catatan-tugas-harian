import os
import unittest
import tempfile
import json
import shutil

# Import modules to test
import storage

class TestTaskApp(unittest.TestCase):
    def setUp(self):
        # Buat temporary directory untuk storage testing agar tidak menimpa data asli
        self.test_dir = tempfile.mkdtemp()
        self.original_data_dir = storage.DATA_DIR
        self.original_data_file = storage.DATA_FILE
        
        # Override path storage ke temp directory
        storage.DATA_DIR = self.test_dir
        storage.DATA_FILE = os.path.join(self.test_dir, "tasks.json")

    def tearDown(self):
        # Kembalikan path asli dan hapus temporary directory
        storage.DATA_DIR = self.original_data_dir
        storage.DATA_FILE = self.original_data_file
        shutil.rmtree(self.test_dir)

    def test_ensure_data_dir(self):
        # Hapus test_dir untuk menguji pembuatan folder
        shutil.rmtree(self.test_dir)
        self.assertFalse(os.path.exists(storage.DATA_DIR))
        storage.ensure_data_dir()
        self.assertTrue(os.path.exists(storage.DATA_DIR))

    def test_load_tasks_empty(self):
        tasks = storage.load_tasks()
        self.assertEqual(tasks, [])

    def test_add_task(self):
        task1 = storage.add_task("Belajar Python", "Pelajari unittest dan modul storage")
        self.assertEqual(task1["id"], 1)
        self.assertEqual(task1["title"], "Belajar Python")
        self.assertEqual(task1["description"], "Pelajari unittest dan modul storage")
        self.assertFalse(task1["completed"])

        task2 = storage.add_task("Membuat Unit Test")
        self.assertEqual(task2["id"], 2)
        self.assertEqual(task2["title"], "Membuat Unit Test")
        self.assertEqual(task2["description"], "")

        tasks = storage.load_tasks()
        self.assertEqual(len(tasks), 2)

    def test_complete_task(self):
        storage.add_task("Tugas Uji")
        tasks_before = storage.load_tasks()
        task_id = tasks_before[0]["id"]
        self.assertFalse(tasks_before[0]["completed"])

        # Tandai selesai
        success = storage.complete_task(task_id)
        self.assertTrue(success)

        tasks_after = storage.load_tasks()
        self.assertTrue(tasks_after[0]["completed"])

        # Uji complete dengan ID tidak valid
        success_invalid = storage.complete_task(999)
        self.assertFalse(success_invalid)

    def test_delete_task(self):
        t1 = storage.add_task("Tugas 1")
        t2 = storage.add_task("Tugas 2")
        self.assertEqual(len(storage.load_tasks()), 2)

        # Hapus tugas pertama
        success = storage.delete_task(t1["id"])
        self.assertTrue(success)

        tasks = storage.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["id"], t2["id"])

        # Uji hapus dengan ID tidak valid
        success_invalid = storage.delete_task(999)
        self.assertFalse(success_invalid)

    def test_corrupted_json_handling(self):
        # Buat file JSON dengan isi korup/tidak valid
        storage.ensure_data_dir()
        with open(storage.DATA_FILE, "w", encoding="utf-8") as f:
            f.write("invalid json content{{{")

        # load_tasks harus menghandle error dan mengembalikan list kosong
        tasks = storage.load_tasks()
        self.assertEqual(tasks, [])

if __name__ == "__main__":
    unittest.main()
