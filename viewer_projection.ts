import type { Camera, Projected, Vec3 } from "./viewer_types.js";

/** Project a 3D point to 2D screen space with a simple rotation and perspective. */
export function project(p: Vec3, camera: Camera, width: number, height: number): Projected {
  const [x, y, z] = p;
  const cy = Math.cos(camera.rotY), sy = Math.sin(camera.rotY);
  const x1 = x * cy + z * sy;
  const z1 = -x * sy + z * cy;
  const cx = Math.cos(camera.rotX), sx = Math.sin(camera.rotX);
  const y1 = y * cx - z1 * sx;
  const z2 = y * sx + z1 * cx;
  const scale = 40 * camera.zoom * (16 / (16 - z2));
  return { sx: width / 2 + x1 * scale, sy: height / 2 - y1 * scale, depth: z2, scale };
}

/** The eight corners of an axis-aligned box. */
export function boxCorners(center: Vec3, size: Vec3): Vec3[] {
  const [cx, cy, cz] = center;
  const [dx, dy, dz] = size.map(v => v / 2) as Vec3;
  const corners: Vec3[] = [];
  for (const a of [-1, 1]) for (const b of [-1, 1]) for (const c of [-1, 1])
    corners.push([cx + a * dx, cy + b * dy, cz + c * dz]);
  return corners;
}

export const MIN_ZOOM = 0.4;
export const MAX_ZOOM = 3.0;

/** Keep zoom inside a usable range. */
export function clampZoom(zoom: number): number {
  return Math.max(MIN_ZOOM, Math.min(MAX_ZOOM, zoom));
}

/** Clamp the vertical tilt so the view never flips over. */
export function clampTilt(rotX: number, limit = 1.2): number {
  return Math.max(-limit, Math.min(limit, rotX));
}
