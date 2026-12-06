/** Shape of one scene as written by `dl3d-generate --json`. */
export type Vec3 = [number, number, number];

export interface Box {
  center: Vec3;
  size: Vec3;
  label: string;
}

export interface Bar {
  x: number;
  y: number;
  height: number;
  label: string;
}

export interface Label {
  at: Vec3;
  text: string;
}

export interface Scene {
  name: string;
  title: string;
  description: string;
  nodes: Vec3[];
  edges: [Vec3, Vec3][];
  boxes: Box[];
  bars: Bar[];
  labels: Label[];
}

export type SceneMap = Record<string, Scene>;

export interface Projected {
  sx: number;
  sy: number;
  depth: number;
  scale: number;
}

export interface Camera {
  rotY: number;
  rotX: number;
  zoom: number;
}

function isVec3(v: unknown): v is Vec3 {
  return Array.isArray(v) && v.length === 3 && v.every(n => typeof n === "number" && Number.isFinite(n));
}

/** Runtime check for JSON loaded from disk or network. Throws on bad data. */
export function parseSceneMap(data: unknown): SceneMap {
  if (typeof data !== "object" || data === null) throw new Error("scene data must be an object");
  const out: SceneMap = {};
  for (const [key, value] of Object.entries(data as Record<string, unknown>)) {
    const s = value as Partial<Scene>;
    if (typeof s.title !== "string" || typeof s.description !== "string")
      throw new Error(`scene "${key}" is missing title or description`);
    if (!Array.isArray(s.nodes) || !s.nodes.every(isVec3))
      throw new Error(`scene "${key}" has invalid nodes`);
    if (!Array.isArray(s.edges) || !s.edges.every(e => Array.isArray(e) && isVec3(e[0]) && isVec3(e[1])))
      throw new Error(`scene "${key}" has invalid edges`);
    out[key] = {
      name: key,
      title: s.title,
      description: s.description,
      nodes: s.nodes,
      edges: s.edges as [Vec3, Vec3][],
      boxes: (s.boxes ?? []) as Box[],
      bars: (s.bars ?? []) as Bar[],
      labels: (s.labels ?? []) as Label[],
    };
  }
  if (Object.keys(out).length === 0) throw new Error("no scenes found");
  return out;
}
