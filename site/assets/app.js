(function () {
  function flashLabel(btn, text) {
    const orig = btn.dataset.origLabel || btn.textContent;
    btn.dataset.origLabel = orig;
    btn.textContent = text;
    btn.disabled = true;
    setTimeout(() => {
      btn.textContent = orig;
      btn.disabled = false;
    }, 1500);
  }

  function copyText(text, btn) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(
        () => flashLabel(btn, "Copied!"),
        () => fallbackCopy(text, btn)
      );
    } else {
      fallbackCopy(text, btn);
    }
  }

  function fallbackCopy(text, btn) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try {
      document.execCommand("copy");
      flashLabel(btn, "Copied!");
    } catch (e) {
      flashLabel(btn, "Press Ctrl+C");
    }
    document.body.removeChild(ta);
  }

  // Copy buttons on fenced code blocks
  document.querySelectorAll(".copy-btn[data-copy-target='next']").forEach((btn) => {
    btn.addEventListener("click", () => {
      const wrap = btn.closest(".code-wrap");
      const code = wrap && wrap.querySelector("pre code");
      if (code) copyText(code.textContent, btn);
    });
  });

  // Starter Kit copy & download buttons
  document.querySelectorAll("[data-template-copy]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-template-copy");
      const el = document.getElementById(id);
      if (el) copyText(el.value, btn);
    });
  });

  document.querySelectorAll("[data-template-download]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-template-download");
      const filename = btn.getAttribute("data-filename") || "template.md";
      const el = document.getElementById(id);
      if (!el) return;
      const blob = new Blob([el.value], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      flashLabel(btn, "Downloaded!");
    });
  });

  // Print buttons (for Instructor run-of-show & cheat sheet)
  document.querySelectorAll("[data-print-page]").forEach((btn) => {
    btn.addEventListener("click", () => window.print());
  });
})();
