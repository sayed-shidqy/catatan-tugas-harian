#!/usr/bin/env python3
import argparse
import sys
from storage import load_tasks, add_task, complete_task, delete_task

def print_tasks(tasks):
    if not tasks:
        print("Tidak ada tugas dalam daftar.")
        return
    
    print("\n" + "="*60)
    print(f"{'ID':<4} | {'Status':<10} | {'Judul Tugas':<20} | {'Deskripsi'}")
    print("="*60)
    for task in tasks:
        status = "[✓] Selesai" if task.get("completed") else "[ ] Belum"
        task_id = task.get("id")
        title = task.get("title", "")
        desc = task.get("description", "-")
        print(f"{task_id:<4} | {status:<10} | {title:<20} | {desc}")
    print("="*60 + "\n")

def main():
    parser = argparse.ArgumentParser(
        description="Aplikasi Catatan Tugas Harian (CLI)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Perintah yang tersedia")

    # Command: list
    subparsers.add_parser("list", help="Melihat daftar semua tugas")

    # Command: add
    parser_add = subparsers.add_parser("add", help="Menambahkan tugas baru")
    parser_add.add_argument("title", type=str, help="Judul tugas")
    parser_add.add_argument("-d", "--description", type=str, default="", help="Deskripsi tugas (opsional)")

    # Command: complete
    parser_complete = subparsers.add_parser("complete", help="Menandai tugas sebagai selesai")
    parser_complete.add_argument("id", type=int, help="ID tugas yang akan diselesaikan")

    # Command: delete
    parser_delete = subparsers.add_parser("delete", help="Menghapus tugas")
    parser_delete.add_argument("id", type=int, help="ID tugas yang akan dihapus")

    args = parser.parse_args()

    if args.command == "list":
        tasks = load_tasks()
        print_tasks(tasks)
    elif args.command == "add":
        new_task = add_task(args.title, args.description)
        print(f"Berhasil menambahkan tugas (ID: {new_task['id']}): '{new_task['title']}'")
    elif args.command == "complete":
        success = complete_task(args.id)
        if success:
            print(f"Tugas dengan ID {args.id} berhasil ditandai selesai.")
        else:
            print(f"Gagal: Tugas dengan ID {args.id} tidak ditemukan.")
            sys.exit(1)
    elif args.command == "delete":
        success = delete_task(args.id)
        if success:
            print(f"Tugas dengan ID {args.id} berhasil dihapus.")
        else:
            print(f"Gagal: Tugas dengan ID {args.id} tidak ditemukan.")
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
