#!/usr/bin/env node
/**
 * Zero-dependency CLI for installing, updating, uninstalling, packaging,
 * and syncing Scriptorium and all /scribe-* command skills across AI agents.
 */

import { execFileSync } from "node:child_process";
import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import zlib from "node:zlib";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, "..");

const MARKER_NAME = ".scriptorium-installed";
const REMOVED_COMMANDS = ["scribe-doubt", "scribe-quiz", "scribe-audit", "scribe-ytnotes"];
const EXCLUDED_SEGMENTS = new Set([
  ".git",
  ".github",
  "scripts",
  "tools",
  "tests",
  "evaluations",
  "host_infrastructure",
  ".venv",
  "venv",
  "__pycache__",
  ".pytest_cache",
  "node_modules",
  "dist",
]);
const EXCLUDED_DOC_SUBDIRS = new Set(["design", "specs"]);
const REPO_ONLY_LINK_RE = /\[([^\]]+)\]\(([^)\n]*(?:evaluations\/|design\/|specs\/)[^)\n]*)\)/g;
const FORBIDDEN_PERSONAL_PATTERNS = [/\/home\/main\//, /C:\\\\Users\\\\/, /\.gemini\/antigravity\/brain\//];

const PROFILES = {
  portable: { skillSubdir: "scriptorium", zipName: "scriptorium-portable.zip" },
  codex: { skillSubdir: ".agents/skills/scriptorium", zipName: "scriptorium-codex.zip" },
  claude: { skillSubdir: ".claude/skills/scriptorium", zipName: "scriptorium-claude.zip" },
  gemini: { skillSubdir: ".gemini/skills/scriptorium", zipName: "scriptorium-gemini.zip" },
  copilot: { skillSubdir: ".github/skills/scriptorium", zipName: "scriptorium-copilot.zip" },
};

// Precomputed CRC32 table for deterministic ZIP creation
const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) {
      c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1);
    }
    table[i] = c >>> 0;
  }
  return table;
})();

function crc32(buf) {
  let c = 0xffffffff;
  for (let i = 0; i < buf.length; i++) {
    c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function readSkillMeta(repoRoot) {
  const metaPath = path.join(repoRoot, ".skills.json");
  if (fs.existsSync(metaPath) && fs.statSync(metaPath).isFile()) {
    return JSON.parse(fs.readFileSync(metaPath, "utf8"));
  }
  return {
    name: "scriptorium",
    version: "2.1.0-rc.1",
    description: "Create and organize Obsidian learning notes with Scriptorium (/scribe-notes and /scribe-setfolder).",
  };
}

function frontmatterDescription(skillMdPath) {
  const raw = fs.readFileSync(skillMdPath, "utf8");
  const m = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return "";
  for (const line of m[1].split(/\r?\n/)) {
    if (line.startsWith("description:")) {
      return line.slice("description:".length).trim();
    }
  }
  return "";
}

function agentCandidates(homeDir) {
  return [
    { label: "Antigravity / Universal (.agents)", dir: path.join(homeDir, ".agents", "skills"), exists: fs.existsSync(path.join(homeDir, ".agents")) },
    { label: "OpenAI Codex (.codex)", dir: path.join(homeDir, ".codex", "skills"), exists: fs.existsSync(path.join(homeDir, ".codex")) },
    { label: "Claude Code (.claude)", dir: path.join(homeDir, ".claude", "skills"), exists: fs.existsSync(path.join(homeDir, ".claude")) },
    { label: "Gemini CLI (.gemini)", dir: path.join(homeDir, ".gemini", "skills"), exists: fs.existsSync(path.join(homeDir, ".gemini")) },
    {
      label: "Antigravity (.gemini/antigravity)",
      dir: path.join(homeDir, ".gemini", "antigravity", "skills"),
      exists: fs.existsSync(path.join(homeDir, ".gemini", "antigravity")),
    },
    { label: "GitHub Copilot (.copilot)", dir: path.join(homeDir, ".copilot", "skills"), exists: fs.existsSync(path.join(homeDir, ".copilot")) },
    { label: "Cursor (.cursor)", dir: path.join(homeDir, ".cursor", "skills"), exists: fs.existsSync(path.join(homeDir, ".cursor")) },
    { label: "Windsurf (.windsurf)", dir: path.join(homeDir, ".windsurf", "skills"), exists: fs.existsSync(path.join(homeDir, ".windsurf")) },
    { label: "OpenCode (.opencode)", dir: path.join(homeDir, ".opencode", "skills"), exists: fs.existsSync(path.join(homeDir, ".opencode")) },
  ];
}

function detectDestinations(homeDir, { includeAll = false, extraDests = [] } = {}) {
  if (extraDests.length > 0) {
    return [...new Set(extraDests.map((d) => path.resolve(expandHome(d, homeDir))))];
  }
  const candidates = agentCandidates(homeDir);
  let selected;
  if (includeAll) {
    const coreTags = [".agents", ".codex", ".claude", ".gemini", ".copilot"];
    selected = candidates
      .filter((c) => c.exists || coreTags.some((tag) => c.label.includes(tag)))
      .map((c) => c.dir);
  } else {
    selected = candidates
      .filter((c) => c.exists || fs.existsSync(path.join(c.dir, "scriptorium", MARKER_NAME)))
      .map((c) => c.dir);
    if (selected.length === 0) {
      selected = [path.join(homeDir, ".agents", "skills")];
    }
  }
  return [...new Set(selected.map((d) => path.resolve(d)))];
}

function expandHome(p, homeDir) {
  if (p === "~") return homeDir;
  if (p.startsWith("~/") || p.startsWith("~\\")) {
    return path.join(homeDir, p.slice(2));
  }
  return p;
}

function ensureNoSymlinks(targetPath, stopAt) {
  const stopResolved = path.resolve(stopAt);
  let cur = path.resolve(targetPath);
  while (true) {
    if (fs.existsSync(cur)) {
      const lst = fs.lstatSync(cur);
      if (lst.isSymbolicLink()) {
        throw new Error(`Refusing to follow or overwrite symlink: ${cur}`);
      }
    }
    if (cur === stopResolved || path.dirname(cur) === cur) break;
    cur = path.dirname(cur);
  }
}

function atomicWriteBytes(dest, data, stopAt) {
  ensureNoSymlinks(path.dirname(dest), stopAt);
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  ensureNoSymlinks(dest, stopAt);
  const tmpName = `.tmp-${process.pid}-${crypto.randomBytes(6).toString("hex")}`;
  const tmpPath = path.join(path.dirname(dest), tmpName);
  try {
    fs.writeFileSync(tmpPath, data);
    fs.renameSync(tmpPath, dest);
  } catch (err) {
    if (fs.existsSync(tmpPath)) {
      fs.unlinkSync(tmpPath);
    }
    throw err;
  }
}

function removeManagedDir(target, { force = false } = {}) {
  if (!fs.existsSync(target)) {
    try {
      const lst = fs.lstatSync(target);
      if (lst.isSymbolicLink()) {
        throw new Error(`Refusing to remove symlink target: ${target}`);
      }
    } catch {
      return false;
    }
    return false;
  }
  const lst = fs.lstatSync(target);
  if (lst.isSymbolicLink()) {
    throw new Error(`Refusing to remove symlink target: ${target}`);
  }
  const marker = path.join(target, MARKER_NAME);
  if (!fs.existsSync(marker) && !force) {
    throw new Error(
      `Refusing to overwrite/remove unmanaged directory '${target}'. Re-run with --force to replace it.`
    );
  }
  fs.rmSync(target, { recursive: true, force: true });
  return true;
}

function walkFiles(dirPath, repoRoot, out = []) {
  for (const entry of fs.readdirSync(dirPath, { withFileTypes: true })) {
    const full = path.join(dirPath, entry.name);
    const rel = path.relative(repoRoot, full).split(path.sep).join("/");
    const parts = rel.split("/");
    if (parts.some((p) => EXCLUDED_SEGMENTS.has(p))) continue;
    if (parts.length >= 2 && parts[0] === "docs" && EXCLUDED_DOC_SUBDIRS.has(parts[1])) continue;
    if (entry.isDirectory()) {
      walkFiles(full, repoRoot, out);
    } else if (entry.isFile()) {
      out.push(rel);
    }
  }
  return out;
}

function collectRuntimeFiles(repoRoot, { includeSkillsJson = true } = {}) {
  const files = [];
  const topFiles = includeSkillsJson ? ["SKILL.md", "router.md", ".skills.json"] : ["SKILL.md", "router.md"];
  for (const top of topFiles) {
    const full = path.join(repoRoot, top);
    if (fs.existsSync(full) && fs.statSync(full).isFile()) {
      files.push(top);
    }
  }
  for (const dname of ["core", "skills", "docs", "config"]) {
    const fullDir = path.join(repoRoot, dname);
    if (fs.existsSync(fullDir) && fs.statSync(fullDir).isDirectory()) {
      walkFiles(fullDir, repoRoot, files);
    }
  }
  return files.sort();
}

function listCommands(repoRoot) {
  const skillsDir = path.join(repoRoot, "skills");
  if (!fs.existsSync(skillsDir)) return [];
  return fs
    .readdirSync(skillsDir, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(skillsDir, d.name, "SKILL.md")))
    .map((d) => d.name)
    .sort();
}

function tryGitPull(repoRoot) {
  if (!fs.existsSync(path.join(repoRoot, ".git"))) {
    return;
  }
  try {
    const status = execFileSync("git", ["-C", repoRoot, "status", "--porcelain"], { encoding: "utf8" });
    if (status.trim()) {
      console.log("[update] Working tree has local changes; skipping git pull and updating agents from local files.");
      return;
    }
    const pullOut = execFileSync("git", ["-C", repoRoot, "pull", "--ff-only"], {
      encoding: "utf8",
      stdio: ["ignore", "pipe", "pipe"],
    });
    console.log(`[update] git pull: ${pullOut.trim() || "Already up to date."}`);
  } catch (err) {
    const msg = err?.stderr ? String(err.stderr).trim() : "offline/no upstream";
    console.log(`[update] git pull skipped (${msg}); updating from local files.`);
  }
}

function installToDest(repoRoot, destDir, { force = false, dryRun = false } = {}) {
  const meta = readSkillMeta(repoRoot);
  const version = String(meta.version || "unknown");
  const runtimeFiles = collectRuntimeFiles(repoRoot, { includeSkillsJson: true });
  const commands = listCommands(repoRoot);

  if (dryRun) {
    console.log(`[dry-run] Would install scriptorium (${version}) + ${commands.length} commands -> ${destDir}`);
    return;
  }

  fs.mkdirSync(destDir, { recursive: true });
  const scriptoriumRoot = path.join(destDir, "scriptorium");
  removeManagedDir(scriptoriumRoot, { force });
  fs.mkdirSync(scriptoriumRoot, { recursive: true });

  for (const rel of runtimeFiles) {
    const src = path.join(repoRoot, rel);
    let data;
    if (rel.endsWith(".md")) {
      const txt = fs
        .readFileSync(src, "utf8")
        .replace(REPO_ONLY_LINK_RE, (_, label) => `${label} (repository-only reference)`);
      data = Buffer.from(txt, "utf8");
    } else {
      data = fs.readFileSync(src);
    }
    atomicWriteBytes(path.join(scriptoriumRoot, rel), data, scriptoriumRoot);
  }

  atomicWriteBytes(
    path.join(scriptoriumRoot, MARKER_NAME),
    Buffer.from(JSON.stringify({ name: "scriptorium", version }, null, 2) + "\n", "utf8"),
    scriptoriumRoot
  );

  for (const cmd of commands) {
    const cmdDir = path.join(destDir, cmd);
    removeManagedDir(cmdDir, { force });
    fs.mkdirSync(cmdDir, { recursive: true });
    const desc = frontmatterDescription(path.join(repoRoot, "skills", cmd, "SKILL.md"));
    const wrapper =
      `---\nname: ${cmd}\ndescription: ${desc}\n---\n\n` +
      `# ${cmd}\n\n` +
      `Read [the complete skill](../scriptorium/skills/${cmd}/SKILL.md) before starting the task. ` +
      `Follow its instructions and resolve its references from its own location.\n`;
    atomicWriteBytes(path.join(cmdDir, "SKILL.md"), Buffer.from(wrapper, "utf8"), cmdDir);
    atomicWriteBytes(
      path.join(cmdDir, MARKER_NAME),
      Buffer.from(JSON.stringify({ name: cmd, parent: "scriptorium", version }, null, 2) + "\n", "utf8"),
      cmdDir
    );
  }

  for (const oldCmd of REMOVED_COMMANDS) {
    const oldDir = path.join(destDir, oldCmd);
    if (fs.existsSync(oldDir) && fs.existsSync(path.join(oldDir, MARKER_NAME))) {
      removeManagedDir(oldDir, { force: true });
    }
  }

  console.log(`Installed scriptorium (${version}) + ${commands.length} commands (${commands.join(", ")}) -> ${destDir}`);
}

function uninstallFromDest(repoRoot, destDir, { force = false, dryRun = false } = {}) {
  const commands = listCommands(repoRoot);
  let removed = 0;
  for (const name of ["scriptorium", ...commands, ...REMOVED_COMMANDS]) {
    const target = path.join(destDir, name);
    if (!fs.existsSync(target)) continue;
    if (dryRun) {
      console.log(`[dry-run] Would remove ${target}`);
      removed += 1;
      continue;
    }
    if (removeManagedDir(target, { force })) {
      removed += 1;
    }
  }
  if (!dryRun) {
    console.log(`Removed ${removed} Scriptorium folder(s) from ${destDir}`);
  }
}

function writeDeterministicZip(sourceDir, zipPath) {
  const entries = [];
  function walk(curDir) {
    for (const entry of fs.readdirSync(curDir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
      const full = path.join(curDir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else if (entry.isFile()) {
        const rel = path.relative(sourceDir, full).split(path.sep).join("/");
        entries.push({ rel, data: fs.readFileSync(full) });
      }
    }
  }
  walk(sourceDir);
  entries.sort((a, b) => a.rel.localeCompare(b.rel));

  // Fixed DOS time/date: 1980-01-01 00:00:00 -> dosTime=0, dosDate=0x0021
  const dosTime = 0x0000;
  const dosDate = 0x0021;
  const externalAttr = (0o644 & 0xffff) << 16;

  const localParts = [];
  const centralParts = [];
  let offset = 0;

  for (const item of entries) {
    const nameBuf = Buffer.from(item.rel, "utf8");
    const raw = item.data;
    const compressed = zlib.deflateRawSync(raw, { level: 9 });
    const crc = crc32(raw);

    const localHeader = Buffer.alloc(30);
    localHeader.writeUInt32LE(0x04034b50, 0);
    localHeader.writeUInt16LE(20, 4); // version needed
    localHeader.writeUInt16LE(0x0800, 6); // UTF-8 flag
    localHeader.writeUInt16LE(8, 8); // deflate
    localHeader.writeUInt16LE(dosTime, 10);
    localHeader.writeUInt16LE(dosDate, 12);
    localHeader.writeUInt32LE(crc, 14);
    localHeader.writeUInt32LE(compressed.length, 18);
    localHeader.writeUInt32LE(raw.length, 22);
    localHeader.writeUInt16LE(nameBuf.length, 26);
    localHeader.writeUInt16LE(0, 28);

    localParts.push(localHeader, nameBuf, compressed);

    const centralHeader = Buffer.alloc(46);
    centralHeader.writeUInt32LE(0x02014b50, 0);
    centralHeader.writeUInt16LE((3 << 8) | 20, 4); // UNIX + v2.0
    centralHeader.writeUInt16LE(20, 6);
    centralHeader.writeUInt16LE(0x0800, 8);
    centralHeader.writeUInt16LE(8, 10);
    centralHeader.writeUInt16LE(dosTime, 12);
    centralHeader.writeUInt16LE(dosDate, 14);
    centralHeader.writeUInt32LE(crc, 16);
    centralHeader.writeUInt32LE(compressed.length, 20);
    centralHeader.writeUInt32LE(raw.length, 24);
    centralHeader.writeUInt16LE(nameBuf.length, 28);
    centralHeader.writeUInt16LE(0, 30);
    centralHeader.writeUInt16LE(0, 32);
    centralHeader.writeUInt16LE(0, 34);
    centralHeader.writeUInt16LE(0, 36);
    centralHeader.writeUInt32LE(externalAttr >>> 0, 38);
    centralHeader.writeUInt32LE(offset, 42);

    centralParts.push(centralHeader, nameBuf);
    offset += localHeader.length + nameBuf.length + compressed.length;
  }

  const centralSize = centralParts.reduce((acc, b) => acc + b.length, 0);
  const eocd = Buffer.alloc(22);
  eocd.writeUInt32LE(0x06054b50, 0);
  eocd.writeUInt16LE(0, 4);
  eocd.writeUInt16LE(0, 6);
  eocd.writeUInt16LE(entries.length, 8);
  eocd.writeUInt16LE(entries.length, 10);
  eocd.writeUInt32LE(centralSize, 12);
  eocd.writeUInt32LE(offset, 16);
  eocd.writeUInt16LE(0, 20);

  fs.mkdirSync(path.dirname(zipPath), { recursive: true });
  fs.writeFileSync(zipPath, Buffer.concat([...localParts, ...centralParts, eocd]));
}

function sourceCommit(repoRoot) {
  try {
    return execFileSync("git", ["-C", repoRoot, "rev-parse", "HEAD"], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
  } catch {
    return "unknown";
  }
}

function buildProfile(repoRoot, outputDir, profile) {
  const spec = PROFILES[profile];
  if (!spec) throw new Error(`Unknown distribution profile: ${profile}`);
  const meta = readSkillMeta(repoRoot);
  const commit = sourceCommit(repoRoot);
  const profileRoot = path.join(outputDir, profile);
  if (fs.existsSync(profileRoot)) {
    fs.rmSync(profileRoot, { recursive: true, force: true });
  }
  const skillRoot = path.join(profileRoot, spec.skillSubdir);
  fs.mkdirSync(skillRoot, { recursive: true });

  const runtimeFiles = collectRuntimeFiles(repoRoot, { includeSkillsJson: false });
  const manifestFiles = [];
  for (const rel of runtimeFiles) {
    const src = path.join(repoRoot, rel);
    const dst = path.join(skillRoot, rel);
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    let data;
    if (rel.endsWith(".md")) {
      const txt = fs
        .readFileSync(src, "utf8")
        .replace(REPO_ONLY_LINK_RE, (_, label) => `${label} (repository-only reference)`);
      data = Buffer.from(txt, "utf8");
    } else {
      data = fs.readFileSync(src);
    }
    fs.writeFileSync(dst, data);
    const sha256 = crypto.createHash("sha256").update(data).digest("hex");
    manifestFiles.push({ path: rel, sha256, size: data.length });
  }

  const manifest = {
    package_name: meta.name || "scriptorium",
    version: meta.version || "2.1.0-rc.1",
    distribution_profile: profile,
    source_commit: commit,
    commands: listCommands(repoRoot),
    files: manifestFiles,
  };
  fs.writeFileSync(path.join(skillRoot, "scriptorium-manifest.json"), JSON.stringify(manifest, null, 2) + "\n", "utf8");

  const zipPath = path.join(profileRoot, spec.zipName);
  writeDeterministicZip(profileRoot, zipPath);
  return {
    profile,
    profileRoot,
    skillRoot,
    zipPath,
    fileCount: manifestFiles.length,
    zipBytes: fs.statSync(zipPath).size,
  };
}

function findDuplicateYamlKeys(yamlText) {
  const dupes = [];
  const stack = [{ indent: -1, keys: new Set(), isSeqItem: false }];
  let blockScalarIndent = null;

  for (const rawLine of yamlText.split(/\r?\n/)) {
    const lineNoComment = rawLine.replace(/\s+#.*$/, "");
    if (!lineNoComment.trim() || /^\s*#/.test(rawLine) || lineNoComment.trim() === "---" || lineNoComment.trim() === "...") {
      continue;
    }
    const indent = rawLine.match(/^ */)[0].length;
    const trimmed = lineNoComment.trim();

    if (blockScalarIndent !== null) {
      if (indent > blockScalarIndent) continue;
      blockScalarIndent = null;
    }

    if (trimmed.startsWith("- ")) {
      while (stack.length > 1 && stack[stack.length - 1].indent >= indent) {
        stack.pop();
      }
      const afterDash = trimmed.slice(2).trim();
      const seqScope = { indent: indent + 1, keys: new Set(), isSeqItem: true };
      stack.push(seqScope);
      const km = afterDash.match(/^([A-Za-z0-9_.-]+|"[^"]+"|'[^']+')\s*:(?:\s|$)/);
      if (km) {
        const key = km[1].replace(/^['"]|['"]$/g, "");
        seqScope.keys.add(key);
        const rest = afterDash.slice(km[0].length).trim();
        if (rest === "|" || rest === ">" || rest === "|-" || rest === ">-") {
          blockScalarIndent = indent + 2;
        }
      }
      continue;
    }

    const km = trimmed.match(/^([A-Za-z0-9_.-]+|"[^"]+"|'[^']+')\s*:(?:\s|$)/);
    if (!km) continue;

    while (stack.length > 1 && stack[stack.length - 1].indent > indent) {
      stack.pop();
    }
    if (stack[stack.length - 1].indent < indent) {
      stack.push({ indent, keys: new Set(), isSeqItem: false });
    }
    const scope = stack[stack.length - 1];
    const key = km[1].replace(/^['"]|['"]$/g, "");
    if (scope.keys.has(key)) {
      dupes.push(key);
    } else {
      scope.keys.add(key);
    }

    const rest = trimmed.slice(km[0].length).trim();
    if (rest === "|" || rest === ">" || rest === "|-" || rest === ">-") {
      blockScalarIndent = indent;
    } else if (rest.startsWith("{") && rest.endsWith("}")) {
      const flowKeys = new Set();
      for (const part of rest.slice(1, -1).split(",")) {
        const fm = part.trim().match(/^([A-Za-z0-9_.-]+|"[^"]+"|'[^']+')\s*:/);
        if (fm) {
          const fk = fm[1].replace(/^['"]|['"]$/g, "");
          if (flowKeys.has(fk)) dupes.push(fk);
          flowKeys.add(fk);
        }
      }
    }
  }
  return dupes;
}

function stripFencesAndInlineCode(text) {
  const out = [];
  let inFence = false;
  let fenceChar = "";
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trimStart();
    const m = trimmed.match(/^(`{3,}|~{3,})/);
    if (m) {
      const ch = m[1][0];
      if (!inFence) {
        inFence = true;
        fenceChar = ch;
      } else if (ch === fenceChar) {
        inFence = false;
        fenceChar = "";
      }
      out.push("");
      continue;
    }
    out.push(inFence ? "" : line.replace(/(`+)(?:(?!\1).)+?\1/g, ""));
  }
  return out;
}

function verifyPackage(skillRoot) {
  const errors = [];
  const manifestPath = path.join(skillRoot, "scriptorium-manifest.json");
  if (!fs.existsSync(manifestPath)) {
    return [`missing manifest: ${manifestPath}`];
  }
  let manifest;
  try {
    manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
  } catch (err) {
    return [`invalid manifest JSON: ${err.message}`];
  }

  for (const req of [
    "SKILL.md",
    "router.md",
    "core/runtime_pipeline.md",
    "docs/dispatch/master-registry.yaml",
    "docs/dispatch/policy-registry.yaml",
  ]) {
    if (!fs.existsSync(path.join(skillRoot, req))) {
      errors.push(`missing required package file: ${req}`);
    }
  }

  for (const entry of manifest.files || []) {
    const rel = entry.path || "";
    if (rel.split("/").some((seg) => EXCLUDED_SEGMENTS.has(seg))) {
      errors.push(`excluded maintainer/repo path packaged: ${rel}`);
    }
    const fp = path.join(skillRoot, rel);
    if (!fs.existsSync(fp)) {
      errors.push(`manifest file missing on disk: ${rel}`);
      continue;
    }
    const data = fs.readFileSync(fp);
    const actualHash = crypto.createHash("sha256").update(data).digest("hex");
    if (actualHash !== entry.sha256) {
      errors.push(`hash mismatch for ${rel}`);
    }
    if (/\.(md|ya?ml|json)$/.test(rel)) {
      const txt = data.toString("utf8");
      for (const pat of FORBIDDEN_PERSONAL_PATTERNS) {
        if (pat.test(txt)) {
          errors.push(`personal/machine path leaked in ${rel}: ${pat.source}`);
        }
      }
      if (/\.ya?ml$/.test(rel)) {
        for (const dup of findDuplicateYamlKeys(txt)) {
          errors.push(`duplicate YAML key in ${rel}: ${dup}`);
        }
      }
      if (rel.endsWith(".md")) {
        const fmMatch = txt.match(/^---\r?\n([\s\S]*?)\r?\n---/);
        if (fmMatch) {
          for (const dup of findDuplicateYamlKeys(fmMatch[1])) {
            errors.push(`duplicate YAML frontmatter key in ${rel}: ${dup}`);
          }
        }
        const lines = stripFencesAndInlineCode(txt);
        const relDir = path.dirname(fp);
        lines.forEach((line, idx) => {
          const linkRe = /(?<!\\)!?(?<!\\)\[[^\]]*\]\(([^)\n]+?)(?:\s+"[^"]*")?\)/g;
          let m;
          while ((m = linkRe.exec(line)) !== null) {
            const rawTgt = m[1];
            if (/^(https?:\/\/|mailto:|#)/.test(rawTgt) || rawTgt.includes("<") || rawTgt.includes(">")) continue;
            const pathPart = decodeURIComponent(rawTgt.split("#", 1)[0]);
            if (!pathPart) continue;
            const resolved = pathPart.startsWith("/") ? path.resolve(skillRoot, pathPart.slice(1)) : path.resolve(relDir, pathPart);
            if (!resolved.startsWith(path.resolve(skillRoot))) {
              errors.push(`(links) ${rel}:${idx + 1} - link escapes package root: ${rawTgt}`);
            } else if (!fs.existsSync(resolved)) {
              errors.push(`(links) ${rel}:${idx + 1} - broken local link: ${rawTgt}`);
            }
          }
        });
      }
    }
  }
  return errors;
}

function syncAdapters(repoRoot) {
  const updated = [];
  const prefixes = [".agents/skills", ".claude/skills", ".gemini/skills", ".github/skills"];
  const rootDesc = frontmatterDescription(path.join(repoRoot, "SKILL.md"));
  const rootWrapper =
    `---\nname: scriptorium\ndescription: ${rootDesc}\n---\n\n` +
    `# scriptorium\n\n` +
    `Read [the complete skill](../../../SKILL.md) before starting the task. ` +
    `Follow its instructions and resolve its references from its own location.\n`;

  for (const pref of prefixes) {
    const target = path.join(repoRoot, pref, "scriptorium", "SKILL.md");
    fs.mkdirSync(path.dirname(target), { recursive: true });
    if (!fs.existsSync(target) || fs.readFileSync(target, "utf8") !== rootWrapper) {
      fs.writeFileSync(target, rootWrapper, "utf8");
      updated.push(path.relative(repoRoot, target).split(path.sep).join("/"));
    }
  }

  for (const cmd of listCommands(repoRoot)) {
    const desc = frontmatterDescription(path.join(repoRoot, "skills", cmd, "SKILL.md"));
    const wrapper =
      `---\nname: ${cmd}\ndescription: ${desc}\n---\n\n` +
      `# ${cmd}\n\n` +
      `Read [the complete skill](../../../skills/${cmd}/SKILL.md) before starting the task. ` +
      `Follow its instructions and resolve its references from its own location.\n`;
    for (const pref of prefixes) {
      for (const oldCmd of REMOVED_COMMANDS) {
        const oldTarget = path.join(repoRoot, pref, oldCmd);
        if (fs.existsSync(oldTarget)) {
          fs.rmSync(oldTarget, { recursive: true, force: true });
        }
      }
      const target = path.join(repoRoot, pref, cmd, "SKILL.md");
      fs.mkdirSync(path.dirname(target), { recursive: true });
      if (!fs.existsSync(target) || fs.readFileSync(target, "utf8") !== wrapper) {
        fs.writeFileSync(target, wrapper, "utf8");
        updated.push(path.relative(repoRoot, target).split(path.sep).join("/"));
      }
    }
  }
  return updated;
}

function printHelp() {
  console.log(`Scriptorium CLI — install, update, uninstall, and package Scriptorium skills

Usage:
  npx --yes github:AayushPandey2/notes-skill install [--all] [--dest <dir>] [--force] [--dry-run]
  npx --yes github:AayushPandey2/notes-skill update  [--all] [--dest <dir>] [--force] [--dry-run]
  npx --yes github:AayushPandey2/notes-skill uninstall [--all] [--dest <dir>] [--force] [--dry-run]

Local npm scripts:
  npm run skill:install       Auto-detect agent folders and install
  npm run skill:install:all   Install into all standard agent folders
  npm run skill:update        Pull latest checkout (if clean git) and update all agents
  npm run skill:uninstall     Remove Scriptorium from all detected agent folders
  npm run skill:dry-run       Preview detected agent folders without modifying files
  npm run skill:package       Build and verify standalone distribution zip archives
  npm run sync-adapters       Synchronize platform discovery wrappers

Options:
  --all                 Target all standard core agent folders even if not yet created
  --dest <dir>          Explicit target skills directory (repeatable)
  --force               Overwrite or remove unmanaged existing scriptorium/scribe-* folders
  --dry-run             Show detected folders and planned actions without writing
  --target <name>       Package target: portable | codex | claude | gemini | copilot | all
  --output-dir <dir>    Package output directory (default: ./dist)
  --check               Verify built distribution packages
  -h, --help            Show this help text`);
}

function parseArgs(argv) {
  const opts = {
    command: null,
    all: false,
    force: false,
    dryRun: false,
    dests: [],
    target: "all",
    outputDir: null,
    check: false,
    help: false,
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith("-") && !opts.command) {
      opts.command = a;
    } else if (a === "--all") {
      opts.all = true;
    } else if (a === "--force") {
      opts.force = true;
    } else if (a === "--dry-run") {
      opts.dryRun = true;
    } else if (a === "--update") {
      opts.command = "update";
    } else if (a === "--uninstall") {
      opts.command = "uninstall";
    } else if (a === "--dest" && i + 1 < argv.length) {
      opts.dests.push(argv[++i]);
    } else if (a === "--target" && i + 1 < argv.length) {
      opts.target = argv[++i];
    } else if (a === "--output-dir" && i + 1 < argv.length) {
      opts.outputDir = argv[++i];
    } else if (a === "--check") {
      opts.check = true;
    } else if (a === "-h" || a === "--help") {
      opts.help = true;
    } else {
      throw new Error(`Unknown or incomplete argument: ${a}`);
    }
  }
  if (!opts.command) opts.command = "install";
  return opts;
}

function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(`Error: ${err.message}`);
    process.exit(2);
  }

  if (opts.help || opts.command === "help") {
    printHelp();
    return;
  }

  if (!fs.existsSync(path.join(REPO_ROOT, "SKILL.md")) || !fs.existsSync(path.join(REPO_ROOT, "skills"))) {
    console.error("Error: Scriptorium SKILL.md or skills/ directory missing.");
    process.exit(1);
  }

  if (opts.command === "sync-adapters") {
    const changed = syncAdapters(REPO_ROOT);
    console.log(`Adapter sync complete: ${changed.length} file(s) updated.`);
    return;
  }

  if (opts.command === "package") {
    const outputDir = path.resolve(opts.outputDir || path.join(REPO_ROOT, "dist"));
    const targets = opts.target === "all" ? Object.keys(PROFILES) : [opts.target];
    const built = targets.map((t) => buildProfile(REPO_ROOT, outputDir, t));
    for (const info of built) {
      console.log(`Built ${info.profile}: ${info.fileCount} files -> ${info.zipPath} (${info.zipBytes} B)`);
    }
    if (opts.check) {
      const allErrors = [];
      for (const info of built) {
        const errs = verifyPackage(info.skillRoot);
        for (const e of errs) allErrors.push(`[${info.profile}] ${e}`);
      }
      if (allErrors.length > 0) {
        for (const e of allErrors) console.error(`[ERROR] ${e}`);
        process.exit(1);
      }
      console.log(`Verified ${built.length} package(s): 0 errors.`);
    }
    return;
  }

  if (!["install", "update", "uninstall"].includes(opts.command)) {
    console.error(`Unknown command: ${opts.command}. Run with --help for usage.`);
    process.exit(2);
  }

  if (opts.command === "update" && !opts.dryRun) {
    tryGitPull(REPO_ROOT);
  }

  const destinations = detectDestinations(os.homedir(), {
    includeAll: opts.all,
    extraDests: opts.dests,
  });
  console.log(`Detected ${destinations.length} agent skills folder(s):`);
  for (const d of destinations) {
    console.log(`  - ${d}`);
  }

  for (const dest of destinations) {
    if (opts.command === "uninstall") {
      uninstallFromDest(REPO_ROOT, dest, { force: opts.force, dryRun: opts.dryRun });
    } else {
      installToDest(REPO_ROOT, dest, { force: opts.force, dryRun: opts.dryRun });
    }
  }
}

main();
