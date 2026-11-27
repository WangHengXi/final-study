const assert = require("node:assert/strict");
const test = require("node:test");

function createDisclosure() {
  const listeners = new Map();

  return {
    open: false,
    addEventListener(type, listener) {
      listeners.set(type, listener);
    },
    dispatch(type) {
      listeners.get(type)?.({ currentTarget: this });
    },
  };
}

function createHarness() {
  const documentListeners = new Map();
  const navbarListeners = new Map();
  const mainMenu = createDisclosure();
  const accountMenu = createDisclosure();
  const navbar = {
    addEventListener(type, listener) {
      navbarListeners.set(type, listener);
    },
    contains(target) {
      return target?.insideNavbar === true;
    },
    querySelectorAll(selector) {
      assert.equal(selector, "[data-navbar-disclosure]");
      return [mainMenu, accountMenu];
    },
  };
  const document = {
    readyState: "complete",
    addEventListener(type, listener) {
      documentListeners.set(type, listener);
    },
    querySelector(selector) {
      assert.equal(selector, "[data-testid=\"shared-navbar\"]");
      return navbar;
    },
  };

  return {
    accountMenu,
    document,
    documentListeners,
    mainMenu,
    navbar,
    navbarListeners,
  };
}

function loadController(harness) {
  global.window = { document: harness.document };
  global.document = harness.document;
  delete require.cache[require.resolve("../apps/core/static/core/navbar.js")];
  require("../apps/core/static/core/navbar.js");
  return global.window.StudyTrackNavbarController;
}

test("opening one navbar disclosure closes the other", () => {
  const harness = createHarness();
  loadController(harness);

  harness.mainMenu.open = true;
  harness.mainMenu.dispatch("toggle");
  harness.accountMenu.open = true;
  harness.accountMenu.dispatch("toggle");

  assert.equal(harness.mainMenu.open, false);
  assert.equal(harness.accountMenu.open, true);
});

test("outside clicks, menu links, and logout submit close navbar disclosures", () => {
  const harness = createHarness();
  loadController(harness);

  harness.mainMenu.open = true;
  harness.accountMenu.open = true;
  harness.documentListeners.get("pointerdown")({ target: { insideNavbar: false } });
  assert.equal(harness.mainMenu.open, false);
  assert.equal(harness.accountMenu.open, false);

  harness.mainMenu.open = true;
  harness.navbarListeners.get("click")({
    target: { closest: (selector) => (selector === "a" ? {} : null) },
  });
  assert.equal(harness.mainMenu.open, false);

  harness.accountMenu.open = true;
  harness.navbarListeners.get("submit")({ target: { matches: () => true } });
  assert.equal(harness.accountMenu.open, false);
});

test("controller is safe when no navbar is present", () => {
  const harness = createHarness();
  harness.document.querySelector = () => null;

  const controller = loadController(harness);

  assert.doesNotThrow(() => controller.bindNavbar(null));
});
