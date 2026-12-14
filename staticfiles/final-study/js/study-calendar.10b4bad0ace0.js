document.addEventListener("DOMContentLoaded", () => {
  const status = document.querySelector(".study-calendar__status");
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
        button.innerHTML = `<span aria-hidden="true">${payload.is_completed ? "↶" : "✓"}</span>`;
        const title = task.querySelector(".study-calendar__task-title").textContent;
        button.setAttribute("aria-label", payload.is_completed ? `標記「${title}」為未完成` : `完成「${title}」`);
      } catch (error) {
        if (status) { status.textContent = "未能儲存完成狀態，請再試一次。"; status.hidden = false; }
      } finally { button.disabled = false; }
    });
  });
});
