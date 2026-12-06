function isVec3(v) {
    return Array.isArray(v) && v.length === 3 && v.every(n => typeof n === "number" && Number.isFinite(n));
}
/** Runtime check for JSON loaded from disk or network. Throws on bad data. */
export function parseSceneMap(data) {
    if (typeof data !== "object" || data === null)
        throw new Error("scene data must be an object");
    const out = {};
    for (const [key, value] of Object.entries(data)) {
        const s = value;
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
            edges: s.edges,
            boxes: (s.boxes ?? []),
            bars: (s.bars ?? []),
            labels: (s.labels ?? []),
        };
    }
    if (Object.keys(out).length === 0)
        throw new Error("no scenes found");
    return out;
}
