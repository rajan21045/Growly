(function () {
  var root = document.querySelector("[data-roadmap-root]");
  if (!root) return;

  var dataEl = document.getElementById("roadmap-nodes-data");
  if (!dataEl) return;

  var nodesMap = {};
  try {
    nodesMap = JSON.parse(dataEl.textContent);
  } catch (err) {
    return;
  }

  var canvas = root.querySelector("[data-roadmap-canvas]");
  var scaler = root.querySelector("[data-roadmap-scaler]");
  var viewport = root.querySelector(".roadmap-viewport");
  var zoomOutBtn = root.querySelector("[data-zoom-out]");
  var zoomInBtn = root.querySelector("[data-zoom-in]");
  var zoomResetBtn = root.querySelector("[data-zoom-reset]");
  var optionalToggle = root.querySelector("[data-toggle-optional]");

  var panel = root.querySelector("[data-detail-panel]");
  var emptyState = panel.querySelector("[data-detail-empty]");
  var bodyState = panel.querySelector("[data-detail-body]");
  var closeBtn = panel.querySelector("[data-detail-close]");
  var badgesEl = panel.querySelector("[data-detail-badges]");
  var titleEl = panel.querySelector("[data-detail-title]");
  var descEl = panel.querySelector("[data-detail-description]");
  var choiceTipEl = panel.querySelector("[data-detail-choice-tip]");
  var prereqWrap = panel.querySelector("[data-detail-prereq-wrap]");
  var prereqList = panel.querySelector("[data-detail-prereqs]");
  var linksList = panel.querySelector("[data-detail-links]");
  var projectWrap = panel.querySelector("[data-detail-project-wrap]");
  var projectEl = panel.querySelector("[data-detail-project]");
  var projectLink = panel.querySelector("[data-detail-project-link]");
  var form = panel.querySelector("[data-detail-form]");
  var stageInput = form.querySelector('input[name="stage_key"]');
  var completedInput = form.querySelector('input[name="completed"]');
  var submitBtn = form.querySelector("[data-detail-submit]");
  var feedbackEl = panel.querySelector("[data-detail-feedback]");

  var coreDoneEl = root.querySelector("[data-progress-core-done]");
  var coreTotalEl = root.querySelector("[data-progress-core-total]");
  var totalDoneEl = root.querySelector("[data-progress-total-done]");
  var percentEl = root.querySelector("[data-progress-percent]");
  var progressBarEl = root.querySelector("[data-progress-bar]");

  var baseWidth = Number(canvas.getAttribute("data-width")) || 940;
  var baseHeight = Number(canvas.getAttribute("data-height")) || 800;
  var zoom = 1;
  var userZoomed = false;
  var activeKey = null;
  var scrollBehavior = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches
    ? "auto"
    : "smooth";

  function applyZoom(nextZoom) {
    zoom = Math.max(0.65, Math.min(1.6, Math.round(nextZoom * 100) / 100));
    canvas.style.transform = "scale(" + zoom + ")";
    scaler.style.width = Math.round(baseWidth * zoom) + "px";
    scaler.style.height = Math.round(baseHeight * zoom) + "px";
    if (zoomResetBtn) {
      zoomResetBtn.textContent = Math.round(zoom * 100) + "%";
    }
  }

  function fitZoom() {
    var availableWidth = Math.max(0, viewport.clientWidth - 36);
    applyZoom(Math.min(1.6, availableWidth / baseWidth));
  }

  if (zoomOutBtn) {
    zoomOutBtn.addEventListener("click", function () {
      userZoomed = true;
      applyZoom(zoom - 0.1);
    });
  }
  if (zoomInBtn) {
    zoomInBtn.addEventListener("click", function () {
      userZoomed = true;
      applyZoom(zoom + 0.1);
    });
  }
  if (zoomResetBtn) {
    zoomResetBtn.addEventListener("click", function () {
      userZoomed = false;
      fitZoom();
    });
  }
  window.addEventListener("resize", function () {
    if (!userZoomed) fitZoom();
  });

  if (optionalToggle) {
    optionalToggle.addEventListener("change", function () {
      canvas.classList.toggle("hide-optional", !optionalToggle.checked);
    });
  }

  function makeBadge(text, cls) {
    var span = document.createElement("span");
    span.className = "status " + cls;
    span.textContent = text;
    return span;
  }

  function renderPanel(key) {
    var node = nodesMap[key];
    if (!node) return;
    activeKey = key;

    root.querySelectorAll(".roadmap-node").forEach(function (btn) {
      var isMatch = btn.getAttribute("data-node-key") === key;
      btn.classList.toggle("is-active", isMatch);
      btn.setAttribute("aria-pressed", isMatch ? "true" : "false");
    });

    emptyState.hidden = true;
    bodyState.hidden = false;
    feedbackEl.textContent = "";

    badgesEl.innerHTML = "";
    if (node.kind === "main") {
      badgesEl.appendChild(makeBadge("Main path", "badge-kind-main"));
    } else if (node.kind === "choice") {
      badgesEl.appendChild(makeBadge(node.choice_label || "Pick one option", "badge-kind-choice"));
    } else {
      badgesEl.appendChild(makeBadge("Optional branch", "badge-kind-optional"));
    }
    if (node.parallel) {
      badgesEl.appendChild(makeBadge(node.parallel_note || "Can learn in parallel", "badge-parallel"));
    }
    if (node.completed) {
      badgesEl.appendChild(makeBadge("Completed", "status-selected"));
    }

    titleEl.textContent = node.topic;
    descEl.textContent = node.explanation;

    if (node.kind === "choice") {
      choiceTipEl.hidden = false;
      choiceTipEl.textContent = "Choose one option from this group rather than trying to learn every alternative at once.";
    } else {
      choiceTipEl.hidden = true;
    }

    prereqList.innerHTML = "";
    if (node.prerequisites && node.prerequisites.length) {
      prereqWrap.hidden = false;
      node.prerequisites.forEach(function (prereq) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "prereq-jump";
        btn.textContent = prereq.topic;
        btn.addEventListener("click", function () {
          selectNode(prereq.key, true);
        });
        prereqList.appendChild(btn);
      });
    } else {
      prereqWrap.hidden = true;
    }

    linksList.innerHTML = "";
    (node.resources || []).forEach(function (res) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = res.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = res.title;
      li.appendChild(a);
      linksList.appendChild(li);
    });

    if (node.project) {
      projectWrap.hidden = false;
      projectEl.textContent = node.project;
      projectLink.href = node.project_url;
    } else {
      projectWrap.hidden = true;
    }

    stageInput.value = node.key;
    completedInput.value = node.completed ? "" : "true";
    submitBtn.textContent = node.completed ? "Mark as not complete" : "Mark topic complete";
    submitBtn.className = "btn " + (node.completed ? "btn-ghost" : "btn-primary");
  }

  function selectNode(key, focusBtn) {
    renderPanel(key);
    var targetBtn = root.querySelector('.roadmap-node[data-node-key="' + key + '"]');
    if (targetBtn && focusBtn) {
      targetBtn.scrollIntoView({ behavior: scrollBehavior, block: "center", inline: "center" });
      targetBtn.focus({ preventScroll: true });
    }
    if (window.innerWidth <= 1120) {
      panel.scrollIntoView({ behavior: scrollBehavior, block: "nearest" });
    }
  }

  root.querySelectorAll(".roadmap-node").forEach(function (btn) {
    btn.addEventListener("click", function () {
      selectNode(btn.getAttribute("data-node-key"), false);
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener("click", function () {
      activeKey = null;
      bodyState.hidden = true;
      emptyState.hidden = false;
      root.querySelectorAll(".roadmap-node").forEach(function (btn) {
        btn.classList.remove("is-active");
        btn.setAttribute("aria-pressed", "false");
      });
    });
  }

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && activeKey) {
      closeBtn && closeBtn.click();
    }
  });

  function syncNodesAndProgress(data) {
    var completedSet = new Set(data.progress.completed_keys || []);
    Object.keys(nodesMap).forEach(function (k) {
      nodesMap[k].completed = completedSet.has(k);
    });

    root.querySelectorAll(".roadmap-node").forEach(function (btn) {
      var k = btn.getAttribute("data-node-key");
      btn.classList.toggle("is-completed", completedSet.has(k));
    });

    root.querySelectorAll("[data-outline-item]").forEach(function (item) {
      var k = item.getAttribute("data-outline-item");
      var isDone = completedSet.has(k);
      var statusBadge = item.querySelector("[data-outline-status]");
      var inputCompleted = item.querySelector('input[name="completed"]');
      var toggleBtn = item.querySelector("[data-outline-btn]");
      if (statusBadge) {
        statusBadge.hidden = !isDone;
      }
      if (inputCompleted) {
        inputCompleted.value = isDone ? "" : "true";
      }
      if (toggleBtn) {
        toggleBtn.textContent = isDone ? "Mark as not complete" : "Mark topic complete";
        toggleBtn.className = "btn btn-small " + (isDone ? "btn-ghost" : "");
      }
    });

    if (coreDoneEl) coreDoneEl.textContent = data.progress.core_done;
    if (coreTotalEl) coreTotalEl.textContent = data.progress.core_total;
    if (totalDoneEl) totalDoneEl.textContent = data.progress.total_done;
    if (percentEl) percentEl.textContent = data.progress.percent;
    if (progressBarEl) {
      progressBarEl.value = data.progress.percent;
      progressBarEl.textContent = data.progress.percent + "%";
    }

    if (activeKey) {
      renderPanel(activeKey);
    }
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    submitBtn.disabled = true;
    feedbackEl.textContent = "Saving...";

    var formData = new FormData(form);
    fetch(form.action, {
      method: "POST",
      headers: {
        "X-Requested-With": "XMLHttpRequest",
        Accept: "application/json",
      },
      body: formData,
    })
      .then(function (resp) {
        if (!resp.ok) throw new Error("Save failed");
        return resp.json();
      })
      .then(function (data) {
        if (!data.ok) throw new Error(data.error || "Save failed");
        syncNodesAndProgress(data);
        feedbackEl.textContent = data.completed
          ? "Saved as completed."
          : "Marked as not complete.";
      })
      .catch(function () {
        form.submit();
      })
      .finally(function () {
        submitBtn.disabled = false;
      });
  });

  // Auto-open the first incomplete core node when the detail panel sits beside the map.
  if (window.innerWidth > 1120) {
    var firstKey = Object.keys(nodesMap).find(function (k) {
      return !nodesMap[k].completed && nodesMap[k].kind === "main";
    }) || Object.keys(nodesMap)[0];
    if (firstKey) {
      renderPanel(firstKey);
    }
  }

  fitZoom();
})();
