document.addEventListener("DOMContentLoaded", () => {
    let tasks = [];
    let currentFilter = "all";

    const tasksContainer = document.getElementById("tasks-container");
    const taskCountEl = document.getElementById("task-count");
    const taskForm = document.getElementById("task-form");
    const submitBtn = document.getElementById("submit-btn");
    const refreshBtn = document.getElementById("refresh-btn");
    const filterTabs = document.querySelectorAll(".tab-btn");

    function showToast(message, type = "success") {
        const container = document.getElementById("toast-container");
        const toast = document.createElement("div");
        toast.className = `toast ${type}`;
        toast.innerHTML = `<span>${message}</span>`;
        container.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    }

    async function fetchTasks(showSkeleton = true) {
        if (showSkeleton) {
            tasksContainer.innerHTML = `<div class="skeleton-container"><div class="skeleton-item"><div class="skeleton-line title"></div><div class="skeleton-line desc"></div></div></div>`;
        }
        try {
            const response = await fetch("/api/tasks");
            const result = await response.json();
            if (result.success) {
                tasks = result.data;
                renderTasks();
            }
        } catch (e) {
            showToast("Gagal memuat data", "error");
        }
    }

    function renderTasks() {
        let filtered = tasks;
        if (currentFilter === "pending") filtered = tasks.filter(t => !t.completed);
        else if (currentFilter === "completed") filtered = tasks.filter(t => t.completed);

        taskCountEl.textContent = `${tasks.length} Tugas`;

        if (filtered.length === 0) {
            tasksContainer.innerHTML = `<div class="empty-state"><p>Tidak ada tugas.</p></div>`;
            return;
        }

        tasksContainer.innerHTML = "";
        filtered.forEach(task => {
            const item = document.createElement("div");
            item.className = `task-item ${task.completed ? "completed" : ""}`;
            item.innerHTML = `
                <div class="task-info">
                    <div class="task-title">${task.title}</div>
                    ${task.description ? `<div class="task-desc">${task.description}</div>` : ""}
                    <span class="badge ${task.completed ? "completed" : "pending"}">${task.completed ? "Selesai" : "Belum"}</span>
                </div>
                <div class="task-actions">
                    <button class="btn-action btn-complete" onclick="toggleComplete(${task.id})"><i class="fa-solid fa-check"></i></button>
                    <button class="btn-action btn-delete" onclick="deleteTask(${task.id})"><i class="fa-solid fa-trash"></i></button>
                </div>
            `;
            tasksContainer.appendChild(item);
        });
    }

    taskForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const titleInput = document.getElementById("task-title");
        const descInput = document.getElementById("task-desc");
        const title = titleInput.value.trim();
        const description = descInput.value.trim();

        if (!title) return showToast("Judul wajib diisi", "error");

        submitBtn.disabled = true;
        try {
            const res = await fetch("/api/tasks", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ title, description })
            });
            const resData = await res.json();
            if (resData.success) {
                showToast(resData.message);
                titleInput.value = "";
                descInput.value = "";
                await fetchTasks(false);
            }
        } finally {
            submitBtn.disabled = false;
        }
    });

    window.toggleComplete = async function(id) {
        await fetch(`/api/tasks/${id}/complete`, { method: "PUT" });
        await fetchTasks(false);
    };

    window.deleteTask = async function(id) {
        if (confirm("Hapus tugas ini?")) {
            await fetch(`/api/tasks/${id}`, { method: "DELETE" });
            await fetchTasks(false);
        }
    };

    refreshBtn.addEventListener("click", () => fetchTasks(true));

    filterTabs.forEach(tab => {
        tab.addEventListener("click", () => {
            filterTabs.forEach(t => t.classList.remove("active"));
            tab.classList.add("active");
            currentFilter = tab.getAttribute("data-filter");
            renderTasks();
        });
    });

    fetchTasks(true);
});
