import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";

const path = process.argv[2];
if (!path) {
  process.stderr.write("usage: node check_topology_digest_cross_language.mjs <snapshot.json>\n");
  process.exit(2);
}

const snapshot = JSON.parse(readFileSync(path, "utf8"));
const expected = snapshot.topology_digest;
delete snapshot.topology_digest;

// This topology contract uses ASCII property names and bounded integer values.
// JSON.stringify's string escaping and JS's UTF-16 key sort therefore give the
// RFC 8785 canonical form for this contract subset.
const canonical = (value) => {
  if (value === null || typeof value !== "object") return JSON.stringify(value);
  if (Array.isArray(value)) return `[${value.map(canonical).join(",")}]`;
  return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(",")}}`;
};

const actual = `sha256:${createHash("sha256").update(canonical(snapshot), "utf8").digest("hex")}`;
if (actual !== expected) {
  process.stderr.write(`topology digest mismatch: expected ${expected}, got ${actual}\n`);
  process.exit(1);
}
process.stdout.write(`${actual}\n`);
