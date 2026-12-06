import { DiagramViewer } from "./viewer_core.js";
import type { Scene } from "./viewer_types.js";

const canvas = document.getElementById("c") as HTMLCanvasElement | null;
const tabs = document.getElementById("tabs");
const desc = document.getElementById("desc");
const status = document.getElementById("status");
const wrap = document.getElementById("wrap");
const zoomIn = document.getElementById("zoom-in");
const zoomOut = document.getElementById("zoom-out");
const fullscreen = document.getElementById("fullscreen");
const resetBtn = document.getElementById("reset-view");

function showStatus(text: string): void {
  if (status) status.textContent = text;
}

if (!canvas || !tabs || !desc) {
  showStatus("Page is missing required elements.");
} else {
  const viewer = new DiagramViewer(canvas, (key: string, scene: Scene) => {
    desc.textContent = scene.description;
    tabs.querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.d === key));
  });

  const addTabs = (): void => {
    tabs.innerHTML = "";
    for (const key of viewer.keys()) {
      const button = document.createElement("button");
      button.dataset.d = key;
      button.textContent = viewer.titleOf(key);
      button.addEventListener("click", () => viewer.select(key));
      tabs.appendChild(button);
    }
  };

  fetch("scenes.json")
    .then(r => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return r.json() as Promise<unknown>;
    })
    .then(data => {
      viewer.load(data);
      addTabs();
      showStatus("Drag to rotate. Double-click to pause or resume auto-rotation.");
    })
    .catch((err: unknown) => {
      const msg = err instanceof Error ? err.message : String(err);
      showStatus(`Could not load scenes.json (${msg}). Serve this folder over HTTP, for example: python -m http.server`);
    });

  // Tap on the canvas moves to the next diagram (works well on phones).
  viewer.onTap(current => {
    const keys = viewer.keys();
    if (!current || keys.length === 0) return;
    const next = keys[(keys.indexOf(current) + 1) % keys.length];
    if (next) viewer.select(next);
  });
  zoomIn?.addEventListener("click", () => viewer.zoomBy(1.2));
  zoomOut?.addEventListener("click", () => viewer.zoomBy(1 / 1.2));
  resetBtn?.addEventListener("click", () => viewer.resetView());
  fullscreen?.addEventListener("click", () => {
    if (document.fullscreenElement) {
      void document.exitFullscreen();
    } else if (wrap) {
      void wrap.requestFullscreen().catch(() => showStatus("Full screen is not available here."));
    }
  });

  const loop = (): void => { viewer.tick(); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
}
