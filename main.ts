// Entry for make.fun news-image-20261129: copies the composed
// 29 November 2026 world-news image to the grader output path.
import { copyFileSync, mkdirSync } from "node:fs";
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), `${outDir}/entry.png`);
