document.addEventListener("DOMContentLoaded", () => {
  const status = document.querySelector(".study-calendar__status");
  const showError = (message) => {
    if (!status) return;
    status.textContent = message;
    status.hidden = false;
  };

  document.querySelectorAll("form[data-calendar-toggle]").forEach((form) => {
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const button = form.querySelector("button");
      if (button.disabled) return;
      button.disabled = true;
      if (status) status.hidden = true;
      try {
        const response = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" }, credentials: "same-origin" });
        if (!response.ok) throw new Error("task-toggle-failed");
        const payload = await response.json();
        if (typeof payload.is_completed !== "boolean") throw new Error("task-toggle-invalid");
        const task = form.closest(".study-calendar__task");
        task.classList.toggle("study-calendar__task--completed", payload.is_completed);
        button.textContent = payload.is_completed ? "取消完成" : "完成";
        const title = task.querySelector(".study-calendar__task-title").textContent;
        button.setAttribute("aria-label", payload.is_completed ? `標記「${title}」為未完成` : `完成「${title}」`);
      } catch (error) {
        showError("未能儲存完成狀態，請再試一次。");
      } finally { button.disabled = false; }
    });
  });

  document.querySelectorAll("form[data-calendar-delete]").forEach((form) => {
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const button = form.querySelector("button");
      if (button.disabled) return;
      button.disabled = true;
      if (status) status.hidden = true;
      const task = form.closest(".study-calendar__task");
      try {
        const response = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" }, credentials: "same-origin" });
        if (!response.ok) throw new Error("task-delete-failed");
        const payload = await response.json();
        if (!Number.isInteger(payload.id) || String(payload.id) !== task.dataset.taskId) throw new Error("task-delete-invalid");
        task.remove();
      } catch (error) {
        showError("未能刪除事項，請再試一次。");
      } finally {
        button.disabled = false;
      }
    });
  });
});
