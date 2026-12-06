import { boxCorners, clampTilt, clampZoom, project } from "./viewer_projection.js";
import { parseSceneMap } from "./viewer_types.js";
export class DiagramViewer {
    constructor(canvas, onSelect) {
        this.canvas = canvas;
        this.onSelect = onSelect;
        this.scenes = {};
        this.current = null;
        this.camera = { rotY: -0.6, rotX: 0.25, zoom: 1 };
        this.tapHandler = null;
        this.pressX = 0;
        this.pressY = 0;
        this.pressTime = 0;
        this.moved = false;
        this.autoRotate = true;
        this.dragging = false;
        this.lastX = 0;
        this.lastY = 0;
        const ctx = canvas.getContext("2d");
        if (!ctx)
            throw new Error("2D canvas is not supported in this browser");
        this.ctx = ctx;
        this.bindEvents();
        this.resize();
        window.addEventListener("resize", () => this.resize());
    }
    load(data) {
        this.scenes = parseSceneMap(data);
        this.select(Object.keys(this.scenes)[0] ?? "");
    }
    keys() {
        return Object.keys(this.scenes);
    }
    /** Called on a short tap without drag. Receives the current key. */
    onTap(handler) {
        this.tapHandler = handler;
    }
    zoomBy(factor) {
        this.camera.zoom = clampZoom(this.camera.zoom * factor);
    }
    resetView() {
        this.camera = { rotY: -0.6, rotX: 0.25, zoom: 1 };
    }
    titleOf(key) {
        return this.scenes[key]?.title ?? key;
    }
    select(key) {
        const scene = this.scenes[key];
        if (!scene)
            return;
        this.current = key;
        this.onSelect(key, scene);
    }
    /** Advance one animation frame. Call from requestAnimationFrame. */
    tick() {
        if (this.autoRotate && !this.dragging)
            this.camera.rotY += 0.003;
        this.draw();
    }
    resize() {
        const r = this.canvas.getBoundingClientRect();
        const dpr = window.devicePixelRatio || 1;
        this.canvas.width = r.width * dpr;
        this.canvas.height = r.height * dpr;
        this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    css(name) {
        return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    }
    draw() {
        const scene = this.current ? this.scenes[this.current] : undefined;
        const { width: w, height: h } = this.canvas.getBoundingClientRect();
        const ctx = this.ctx;
        ctx.clearRect(0, 0, w, h);
        if (!scene)
            return;
        ctx.strokeStyle = this.css("--line");
        ctx.lineWidth = 1;
        for (const [a, b] of scene.edges) {
            const pa = project(a, this.camera, w, h), pb = project(b, this.camera, w, h);
            ctx.beginPath();
            ctx.moveTo(pa.sx, pa.sy);
            ctx.lineTo(pb.sx, pb.sy);
            ctx.stroke();
        }
        const items = [];
        for (const p of scene.nodes) {
            const q = project(p, this.camera, w, h);
            items.push({ depth: q.depth, draw: c => {
                    c.beginPath();
                    c.arc(q.sx, q.sy, Math.max(4, 0.45 * q.scale), 0, Math.PI * 2);
                    c.fillStyle = this.css("--accent");
                    c.fill();
                } });
        }
        for (const b of scene.boxes) {
            const pts = boxCorners(b.center, b.size).map(p => project(p, this.camera, w, h));
            const xs = pts.map(p => p.sx), ys = pts.map(p => p.sy);
            const x0 = Math.min(...xs), y0 = Math.min(...ys);
            const bw = Math.max(...xs) - x0, bh = Math.max(...ys) - y0;
            const depth = pts.reduce((s, q) => s + q.depth, 0) / pts.length;
            items.push({ depth, draw: c => {
                    c.globalAlpha = 0.45;
                    c.fillStyle = this.css("--accent");
                    c.fillRect(x0, y0, bw, bh);
                    c.globalAlpha = 1;
                    c.strokeStyle = this.css("--accent");
                    c.strokeRect(x0, y0, bw, bh);
                } });
        }
        for (const b of scene.bars) {
            const base = project([b.x, b.y, 0], this.camera, w, h);
            const top = project([b.x, b.y, b.height], this.camera, w, h);
            const bw = 0.6 * base.scale;
            items.push({ depth: base.depth, draw: c => {
                    c.fillStyle = this.css("--accent");
                    c.fillRect(top.sx - bw / 2, top.sy, bw, base.sy - top.sy);
                } });
        }
        items.sort((a, b) => b.depth - a.depth).forEach(it => it.draw(ctx));
        ctx.fillStyle = this.css("--muted");
        ctx.font = "12px system-ui";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        for (const l of scene.labels) {
            const p = project(l.at, this.camera, w, h);
            ctx.fillText(l.text, p.sx, p.sy);
        }
    }
    bindEvents() {
        const c = this.canvas;
        c.addEventListener("pointerdown", e => {
            this.dragging = true;
            this.lastX = e.clientX;
            this.lastY = e.clientY;
            this.pressX = e.clientX;
            this.pressY = e.clientY;
            this.pressTime = performance.now();
            this.moved = false;
            c.setPointerCapture(e.pointerId);
        });
        c.addEventListener("pointermove", e => {
            if (!this.dragging)
                return;
            if (Math.hypot(e.clientX - this.pressX, e.clientY - this.pressY) > 6)
                this.moved = true;
            this.camera.rotY += (e.clientX - this.lastX) * 0.01;
            this.camera.rotX = clampTilt(this.camera.rotX + (e.clientY - this.lastY) * 0.01);
            this.lastX = e.clientX;
            this.lastY = e.clientY;
        });
        const stop = () => { this.dragging = false; };
        c.addEventListener("pointerup", e => {
            const quick = performance.now() - this.pressTime < 350;
            if (!this.moved && quick && this.tapHandler)
                this.tapHandler(this.current);
            void e;
            stop();
        });
        c.addEventListener("wheel", e => {
            e.preventDefault();
            this.zoomBy(e.deltaY < 0 ? 1.1 : 1 / 1.1);
        }, { passive: false });
        c.addEventListener("pointercancel", stop);
        c.addEventListener("dblclick", () => { this.autoRotate = !this.autoRotate; });
    }
}
