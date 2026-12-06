import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = "/output/entry.png";
mkdirSync("/output", { recursive: true });

execFileSync("python3", [join(here, "draw_page.py")], {
  stdio: "inherit",
  env: { ...process.env, OUTPUT: out },
});

if (!existsSync(out)) throw new Error("entry.png was not written");
console.log("entry.png ready at", out);
