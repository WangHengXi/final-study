(function (global) {
  "use strict";

  function closeDisclosures(disclosures) {
    disclosures.forEach((disclosure) => {
      disclosure.open = false;
    });
  }

  function bindNavbar(navbar) {
    if (!navbar) {
      return;
    }

    const disclosures = Array.from(
      navbar.querySelectorAll("[data-navbar-disclosure]"),
    );

    disclosures.forEach((disclosure) => {
      disclosure.addEventListener("toggle", () => {
        if (!disclosure.open) {
          return;
        }

        disclosures.forEach((otherDisclosure) => {
          if (otherDisclosure !== disclosure) {
            otherDisclosure.open = false;
          }
        });
      });
    });

    global.document.addEventListener("pointerdown", (event) => {
      if (!navbar.contains(event.target)) {
        closeDisclosures(disclosures);
      }
    });

    navbar.addEventListener("click", (event) => {
      if (event.target.closest("a")) {
        closeDisclosures(disclosures);
      }
    });

    navbar.addEventListener("submit", (event) => {
      if (event.target.matches("form")) {
        closeDisclosures(disclosures);
      }
    });
  }

  global.StudyTrackNavbarController = { bindNavbar };

  function initializeNavbar() {
    bindNavbar(global.document.querySelector('[data-testid="shared-navbar"]'));
  }

  if (global.document.readyState === "loading") {
    global.document.addEventListener("DOMContentLoaded", initializeNavbar);
  } else {
    initializeNavbar();
  }
})(window);
