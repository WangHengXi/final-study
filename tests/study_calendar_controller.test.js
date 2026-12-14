const assert = require("node:assert/strict");
const test = require("node:test");

function loadCalendarController({ fetchResponse }) {
  const deleteHandlers = {};
  const toggleHandlers = {};
  const button = { disabled: false };
  const toggleButton = {
    attributes: {},
    disabled: false,
    textContent: "完成",
    setAttribute(name, value) {
      this.attributes[name] = value;
    },
  };
  const task = {
    classes: new Set(),
    removed: false,
    dataset: { taskId: "42" },
    classList: {
      contains(className) {
        return task.classes.has(className);
      },
      toggle(className, enabled) {
        if (enabled) task.classes.add(className);
        else task.classes.delete(className);
      },
    },
    remove() {
      this.removed = true;
    },
    querySelector(selector) {
      if (selector === ".study-calendar__task-title") return { textContent: "讀第 2 章" };
      return null;
    },
  };
  const deleteForm = {
    action: "/learning/calendar/tasks/42/delete/",
    addEventListener(type, handler) {
      deleteHandlers[type] = handler;
    },
    closest() {
      return task;
    },
    querySelector() {
      return button;
    },
  };
  const toggleForm = {
    action: "/learning/calendar/tasks/42/toggle/",
    addEventListener(type, handler) {
      toggleHandlers[type] = handler;
    },
    closest() {
      return task;
    },
    querySelector() {
      return toggleButton;
    },
  };
  const status = { hidden: true, textContent: "" };

  global.document = {
    addEventListener(type, handler) {
      if (type === "DOMContentLoaded") handler();
    },
    querySelector(selector) {
      return selector === ".study-calendar__status" ? status : null;
    },
    querySelectorAll(selector) {
      if (selector === "form[data-calendar-delete]") return [deleteForm];
      if (selector === "form[data-calendar-toggle]") return [toggleForm];
      return [];
    },
  };
  global.FormData = class FormData {
    constructor(submittedForm) {
      this.form = submittedForm;
    }
  };
  global.fetch = async () => fetchResponse;
  delete require.cache[require.resolve("../static/final-study/js/study-calendar.js")];
  require("../static/final-study/js/study-calendar.js");

  return { button, deleteForm, deleteHandlers, status, task, toggleButton, toggleForm, toggleHandlers };
}

test("successful calendar deletion removes only the matching task without navigation", async () => {
  const harness = loadCalendarController({
    fetchResponse: { ok: true, json: async () => ({ id: 42 }) },
  });
  let prevented = false;

  await harness.deleteHandlers.submit({ preventDefault() { prevented = true; } });

  assert.equal(prevented, true);
  assert.equal(harness.task.removed, true);
  assert.equal(harness.button.disabled, false);
});

test("failed calendar deletion keeps the task and reveals a retryable error", async () => {
  const harness = loadCalendarController({ fetchResponse: { ok: false } });

  await harness.deleteHandlers.submit({ preventDefault() {} });

  assert.equal(harness.task.removed, false);
  assert.equal(harness.status.hidden, false);
  assert.equal(harness.status.textContent, "未能刪除事項，請再試一次。");
  assert.equal(harness.button.disabled, false);
});

test("successful calendar completion shows the visible undo text and accessible name", async () => {
  const harness = loadCalendarController({
    fetchResponse: { ok: true, json: async () => ({ id: 42, is_completed: true }) },
  });

  await harness.toggleHandlers.submit({ preventDefault() {} });

  assert.equal(harness.task.classList.contains("study-calendar__task--completed"), true);
  assert.equal(harness.toggleButton.textContent, "取消完成");
  assert.equal(harness.toggleButton.attributes["aria-label"], "標記「讀第 2 章」為未完成");
  assert.equal(harness.toggleButton.disabled, false);
});

test("successful calendar incomplete toggle restores the visible completion text", async () => {
  const harness = loadCalendarController({
    fetchResponse: { ok: true, json: async () => ({ id: 42, is_completed: false }) },
  });
  harness.task.classList.toggle("study-calendar__task--completed", true);
  harness.toggleButton.textContent = "取消完成";

  await harness.toggleHandlers.submit({ preventDefault() {} });

  assert.equal(harness.task.classList.contains("study-calendar__task--completed"), false);
  assert.equal(harness.toggleButton.textContent, "完成");
  assert.equal(harness.toggleButton.attributes["aria-label"], "完成「讀第 2 章」");
  assert.equal(harness.toggleButton.disabled, false);
});
