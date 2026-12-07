from flask import Flask, render_template, jsonify, request
from storage import load_tasks, add_task, complete_task, delete_task

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template("index.html")

    # API Routes
    @app.route("/api/tasks", methods=["GET"])
    def api_get_tasks():
        tasks = load_tasks()
        return jsonify({"success": True, "data": tasks})

    @app.route("/api/tasks", methods=["POST"])
    def api_add_task():
        data = request.get_json() or {}
        title = data.get("title", "").strip()
        description = data.get("description", "").strip()

        if not title:
            return jsonify({"success": False, "message": "Judul tugas tidak boleh kosong!"}), 400

        new_task = add_task(title, description)
        return jsonify({"success": True, "message": "Tugas berhasil ditambahkan", "data": new_task}), 201

    @app.route("/api/tasks/<int:task_id>/complete", methods=["PUT"])
    def api_complete_task(task_id):
        success = complete_task(task_id)
        if success:
            return jsonify({"success": True, "message": f"Tugas ID {task_id} ditandai selesai"})
        return jsonify({"success": False, "message": f"Tugas ID {task_id} tidak ditemukan"}), 404

    @app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
    def api_delete_task(task_id):
        success = delete_task(task_id)
        if success:
            return jsonify({"success": True, "message": f"Tugas ID {task_id} berhasil dihapus"})
        return jsonify({"success": False, "message": f"Tugas ID {task_id} tidak ditemukan"}), 404

    return app
