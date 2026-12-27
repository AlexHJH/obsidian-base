#!/usr/bin/env python3
"""Build the public-source OKF view. Never edit original notes or access the network."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import posixpath
import re
import subprocess
import tempfile
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parents[1]
REMOTE = "https://github.com/AlexHJH/obsidian-base/blob/"
GEN = "process:obsidian-okf-import"
VERSION = "2026-12-08T06:30:00Z"
WIKI_LINK = re.compile(r"\[\[([^\]#|]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
URL = re.compile(r'https://[^\s<>\[\]"`；，。）]+')
TOPICS = {
    "agentic-ic": ("Agentic IC · 大模型参与芯片研发", "按人类输入、Agent 可改动的设计、验证方式和最终产物比较研究进展。先读知识地图，再查案例编号和公开来源。"),
    "accelerators": ("AI 芯片与硅架构", "先区分单芯片、整卡和整机，再看精度、稀疏和内存层级。芯片地图用于规格筛选，不能直接预测推理吞吐。"),
    "serving": ("大模型推理、内存与成本", "先验证容量、拓扑和运行时能力，再用每请求 P95 TPOT <100 ms 与达标输出 token 算成本。W4/W8、冷/热前缀、预填充/解码分开对照。"),
    "riscv": ("RISC-V、K1/K3 与编译器", "矩阵扩展的标准状态、编译器派发与真机执行分别验证。回归证据区分原始输出一致性、算子正确性和性能。"),
    "gpu": ("GPU、Tile 编程与低精度", "指令能力、库实际派发及性能分三层核对。比量化时保留组大小、尺度、舍入、稀疏口径与实际任务精度。"),
    "industry": ("产业、量化与阅读研究", "保留发布日期和原始口径，区分来源自述、公开材料和研究判断；历史文章不自动当作当前结论。"),
}
RECIPES = {
    "agentic-ic-evidence": (
        "Agentic IC 研究证据核对清单", "agentic-ic",
        "1. 记录团队事先给出的算法、架构规格、参考实现、测试环境和可复用 IP。\n"
        "2. 追踪 Agent 实际修改的对象，区分软件映射、微架构、RTL、验证脚本和 EDA 算法。\n"
        "3. 查独立检查器、隐藏输入、形式证明的约束和未覆盖场景。FPGA 映射、上板运行、GDS、送制造和回片分列。\n"
        "4. 确认分母和对照组，分别记录人时、工期、推理与 EDA 成本、PPA 和系统实测。保留反例与版本。",
        ("Agentic-IC-知识地图", "Agentic-IC-评测与研发成本", "2026-12-27-Agentic-IC-案例与证据"),
    ),
    "serving-review": (
        "大模型推理方案评估清单", "serving",
        "1. 锁定具体模型版本、权重格式、真实分片大小、输入和输出长度。\n"
        "2. 按最紧张的 rank 计算权重、实际分配的 KV、图和工作区。互联核对方向、拓扑与实测有效带宽。\n"
        "3. 用同一请求分布报告 TTFT、请求级 P95 TPOT、达标输出吞吐，失败及预填充混跑单列。\n"
        "4. 先筛掉不满足 P95 TPOT <100 ms 的方案，再计算购置摊销、电与运维；和 API 比时对齐可见输出、缓存命中和账单 token。",
        ("大模型推理性能与成本基线", "推理引擎格局-vLLM-SGLang", "AI 芯片地图"),
    ),
    "k3-regression": (
        "K1/K3 后端变更回归清单", "riscv",
        "1. 锁定提交、GGUF、编译器 flags、设备和实际核组/worker。\n"
        "2. 先查通用参考与优化路径；记录真正命中的 dtype、shape、边界和 fallback。\n"
        "3. MTP 关闭与 draft 2/3 分开，验逐 token greedy 和拒绝后的状态回滚。\n"
        "4. 正确性通过后再测草稿、验证、回滚分项耗时；模拟器与真机、代码路径与硬件结果分别记录。",
        ("K1-K3上游变更与回归档案", "RISC-V矩阵扩展两年进展-2024-2026", "低精度量化格式与硬件实现"),
    ),
    "chip-screening": (
        "芯片地图收录与复核清单", "accelerators",
        "1. 同一配置同时满足 AI ≥80 TOPS（或按公开精度标注的矩阵 ≥80 TFLOPS）和外部/统一内存 ≥128 GB/s。\n"
        "2. 不把不同核的峰值相加；保留精度、稀疏、计量范围与理论/实测标签。\n"
        "3. 互联、SRAM 带宽和节点聚合不替代外部内存带宽；量产、官方披露、云端和路线图分别标识。\n"
        "4. 规格与板测分开；缺口保持待核，不猜值、不跨 SKU 补齐。",
        ("AI 芯片地图", "芯片架构与实测数据源", "AI芯片推理硬件2026全景"),
    ),
}
TYPES = {"concepts": "technical-note", "sources": "source-summary", "entities": "hardware-catalog",
         "synthesis": "synthesis", "patterns": "playbook"}
FOLDERS = {
    "synthesis": "专题综述", "patterns": "验证清单", "entities": "芯片与规格",
    "concepts": "技术与研究笔记", "sources": "资料与来源",
}


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", ROOT, *args], text=True).strip()


def doc(dest: Path, path: str, body: str, meta: dict | None = None) -> None:
    out = dest / path
    out.parent.mkdir(parents=True, exist_ok=True)
    h = "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n\n" if meta else ""
    out.write_text(h + body.rstrip() + "\n", encoding="utf-8")


def link(label: str, target: str, source: str) -> str:
    path = posixpath.relpath(target, posixpath.dirname(source) or ".")
    return "[" + label.replace("[", "［").replace("]", "］") + "](" + quote(path, safe="/-._~") + ")"


def metadata(kind, title, description, topic, sources, *, draft=False, edges=(), at=VERSION):
    data = dict(type=kind, title=title, description=description,
                status="draft" if draft else "stable", tags=[topic],
                sources=sources, generated={"by": GEN, "at": at})
    if edges:
        data["x-kc-complements"] = ["/" + quote(x, safe="/-._~") for x in edges]
    return data


def area(name: str) -> str:
    if re.match(r"^(?:\d{4}-\d{2}-\d{2}-)?Agentic-IC-", name, re.I):
        return "agentic-ic"
    if re.search(r"RISC-V|K1-K3|AI编译器|Triton390", name):
        return "riscv"
    if re.search(r"3D键合|芯片|昇腾|TPU", name):
        return "accelerators"
    if re.search(r"推理|HBF|LMTracer|LLM42|MLSys", name):
        return "serving"
    if re.search(r"NVIDIA|Nvidia|MLX|低精度|Tensor|SASS", name):
        return "gpu"
    return "industry"


def clean(text: str) -> str:
    text = WIKI_LINK.sub(lambda m: m[1].rsplit("/", 1)[-1], text)
    text = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = URL.sub("", text)
    return re.sub(r"\s+", " ", text).strip(" #>*-\t")


def descr(title, body):
    for line in body.splitlines():
        if (not line.strip() or line.lstrip().startswith(("#", "|", "```", "---", "- ", "!")) or re.match(r"核查日期|本文为|时间窗|最近增量", line)):
            continue
        s = clean(line)
        if len(s) >= 22:
            end = re.search(r"[。！？]", s)
            return (s[:end.end()] if end else s)[:146]
    return "索引原笔记《" + title + "》；详见所链接的来源。"


def urls(text):
    return list(dict.fromkeys(u.rstrip(").,;:") for u in URL.findall(text)
                              if u.startswith("https://")))[:5]


def source(path, title, id="legacy"):
    return {"id": id, "resource": path, "title": title}


def compile_bundle(dst: Path) -> None:
    paths = [Path(x) for x in git("-c", "core.quotepath=false", "ls-files", "notes", "inbox", "chip-map").splitlines()
             if Path(x).suffix in {".md", ".json"} and Path(x).name != "README.md"]
    original, catalog, missing = [], [], {}
    for p in paths:
        f = ROOT / p
        if not f.is_file() or f.is_symlink():
            raise ValueError(f"Missing or unsafe input: {p}")
        rev = git("log", "-1", "--format=%H", "--", str(p))
        at = git("show", "-s", "--format=%cI", rev)
        canonical = REMOTE + rev + "/" + quote(p.as_posix(), safe="/-._~")
        committed = subprocess.check_output(["git", "-C", ROOT, "show", f"{rev}:{p.as_posix()}"])
        if f.read_bytes() != committed:
            raise ValueError(f"Commit public input first to pin matching provenance: {p}")
        digest = hashlib.sha256(committed).hexdigest()
        catalog.append({"path": p.as_posix(), "revision": rev, "sha256_current": digest, "resource": canonical})
        if p.suffix != ".md":
            continue
        raw = f.read_text(encoding="utf-8")
        raw_body = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", raw, count=1, flags=re.S)
        headings = re.findall(r"^#{1,6} +(.+?)\s*$", raw_body, re.M)
        title = clean(headings[0]) if headings else p.stem
        folder = ("entities" if p.parts[0] == "chip-map" else
                  "sources" if p.parts[0] == "inbox" or "sources" in p.parts else "concepts")
        original.append(dict(p=p, title=title, folder=folder, topic=area(p.stem),
                             path=f"wiki/{folder}/{p.stem}.md", canonical=canonical,
                             at=at, body=raw_body, headings=headings, digest=digest))
    stem = {o["p"].stem: o for o in original}
    if len(stem) != len(original):
        raise ValueError("Duplicate input stems: assign explicit stable destinations")
    entries = []

    def put(path, title, description, topic, folder, body, sources, **kw):
        doc(dst, path, "# " + title + "\n\n" + body,
            metadata(TYPES[folder], title, description, topic, sources, **kw))
        entries.append((path, title, topic, folder))

    for o in original:
        found, absent = [], []
        text = re.sub(r"`{3}.*?`{3}|`[^`\n]+`|<!--.*?-->", "", o["body"], flags=re.S)
        for name in dict.fromkeys(x.strip() for x in WIKI_LINK.findall(text)):
            target = name.split("/")[-1].removesuffix(".md")
            if target in stem and target != o["p"].stem:
                found.append(stem[target])
            elif target not in stem:
                absent.append(name)
        if absent:
            missing[o["p"].as_posix()] = absent
        s = [source(o["canonical"], o["p"].as_posix())]
        s += [source(u, "原笔记引用（迁移时未复核）", f"ref-{i}")
              for i, u in enumerate(urls(text), 1)]
        d = descr(o["title"], o["body"])
        topic_link = link(TOPICS[o["topic"]][0], f"wiki/synthesis/{o['topic']}.md", o["path"])
        body = (
            "## 摘要\n\n" + d + "\n\n"
            "这是原库的结构化导读；原文保留，历史数字和主张未重新背书。\n\n"
            "- [" + "打开原笔记" + "](" + o["canonical"] + ")（Git 版本固定）\n"
            "- 所属专题：" + topic_link + "\n"
        )
        if len(o["headings"]) > 1:
            body += "\n## 原文内容\n\n" + "\n".join("- " + clean(h) for h in o["headings"][1:9]) + "\n"
        if found:
            body += "\n## 相关知识条目\n\n" + "\n".join("- " + link(x["title"], x["path"], o["path"]) for x in found) + "\n"
        if absent:
            body += f"\n## 证据缺口\n\n原笔记中有 {len(absent)} 个仓库内无法解析的旧链接；见 [迁移审计](../../raw/legacy-link-gaps.json)。\n"
        if o["folder"] == "entities":
            rows = []
            section = ""
            for line in text.splitlines():
                if line.startswith("## "):
                    section = line[3:]
                if not line.startswith("|"):
                    continue
                cells = [x.strip() for x in re.split(r"(?<!\\)\|", line.strip("|"))]
                if len(cells) < 5 or re.fullmatch(r"[-: ]+", cells[0]) or cells[0] in {"型号", "产品", "平台", "条目", "厂商 / 型号", "厂商／型号"}:
                    continue
                rows.append(dict(section=section, cells=cells))
            (dst / "raw").mkdir(exist_ok=True)
            (dst / "raw/chip-map-rows.json").write_text(json.dumps(
                {"source": o["canonical"], "documentation": "第一列为记录名称；cells 保留原表各列 Markdown 和各自口径，不重算门槛。不同分组列定义可能不同。", "rows": rows},
                ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            body += "\n## 数据索引\n\n- [逐行结构化导出](../../raw/chip-map-rows.json)：保留原始字段、分区及来源；就绪／待核和峰值口径以原表为准。\n"
        put(o["path"], o["title"], d, o["topic"], o["folder"], body, s,
            draft=o["folder"] == "sources" or bool(absent),
            edges=[x["path"] for x in found], at=max(VERSION, o["at"]))

    # Keep the original edition dates for old topics, and pin new ones to their inputs.
    topic_dates = {"agentic-ic": max((x["at"] for x in original if x["topic"] == "agentic-ic"), default=VERSION)}
    for slug, (title, rule) in TOPICS.items():
        path = f"wiki/synthesis/{slug}.md"
        matched = [x for x in original if x["topic"] == slug]
        recipes = [(key, rec[0]) for key, rec in RECIPES.items() if rec[1] == slug]
        body = "## 如何使用\n\n" + rule + "\n\n"
        if recipes:
            body += "## 验证清单\n\n" + "\n".join("- " + link(t, f"wiki/patterns/{k}.md", path) for k, t in recipes) + "\n\n"
        for folder, label in FOLDERS.items():
            subset = [x for x in matched if x["folder"] == folder]
            if subset:
                body += "## " + label + "\n\n" + "\n".join("- " + link(x["title"], x["path"], path) for x in subset) + "\n\n"
        put(path, title, rule, slug, "synthesis", body,
            [source("/" + quote(x["path"], safe="/-._~"), x["title"], f"note-{i}")
             for i, x in enumerate(matched, 1)], at=topic_dates.get(slug, VERSION))

    for slug, (title, topic, steps, names) in RECIPES.items():
        path = f"wiki/patterns/{slug}.md"
        refs = [stem[name] for name in names]
        body = "## 操作顺序\n\n" + steps + "\n\n## 依据\n\n" + "\n".join(
            "- " + link(x["title"], x["path"], path) for x in refs)
        put(path, title, steps.splitlines()[0][3:], topic, "patterns", body,
            [source("/" + quote(x["path"], safe="/-._~"), x["title"], f"note-{i}")
             for i, x in enumerate(refs, 1)], at=topic_dates.get(topic, VERSION))
    for f, label in FOLDERS.items():
        path = f"wiki/{f}/index.md"
        doc(dst, path, "# " + label + "\n\n" + "\n".join("- " + link(t, p, path) for p, t, _, group in entries if group == f))
    doc(dst, "wiki/index.md", "# 编译知识层\n\n" + "\n".join(
        "- " + link(label, f"wiki/{f}/index.md", "wiki/index.md") for f, label in FOLDERS.items()))
    out = "# Jinghui 的技术知识库\n\n从专题或验证清单进入；原始笔记保留在 Obsidian。来源不完整的导读标记为草稿。\n\n"
    for f, label in FOLDERS.items():
        out += "## " + label + "\n\n" + "\n".join(
            "- " + link(t, p, "index.md") for p, t, _, grp in entries if grp == f) + "\n\n"
    out += "## 审计与更新\n\n- [变更日志](log.md)\n- [原始输入清单](raw/sources.json)\n- [历史链接缺口](raw/legacy-link-gaps.json)\n"
    doc(dst, "index.md", out, {"okf_version": "0.3", "title": "Jinghui 的技术知识库",
                               "description": "Obsidian 原笔记的公开、可追溯技术知识索引与验证清单。"})
    log = "## 2026-12-08\n\n- **初始化**：建立 OKF v0.3 公开知识层，保留原库路径与历史。\n- **分层**：编译专题、清单与导读；迁移不制造已验证事实。\n"
    log = "## 2026-12-27\n\n- 新增 [Agentic IC](wiki/synthesis/agentic-ic.md) 专题、案例档案和研究证据核对清单。\n\n" + log
    doc(dst, "log.md", "# 编译知识库变更日志\n\n" + log)
    doc(dst, "raw/README.txt", "# 公开输入与迁移审计\n\n原始内容由原 vault 持有。sources.json 记录固定版本的 GitHub 链接和内容哈希，避免复制日记、Obsidian 运行状态或私有工作材料。\n\n历史缺口表不是新证据；不要猜测或自动创建缺失笔记。芯片表导出只保存原公开表的字面列值。")
    for name, data in {"sources.json": catalog, "legacy-link-gaps.json": missing}.items():
        (dst / "raw" / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(original)} imported notes; {len(entries)} OKF concepts; {sum(map(len,missing.values()))} unresolved legacy references across {len(missing)} inputs")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Fail if committed output differs from current inputs")
    cli.add_argument("--output", type=Path, default=ROOT / "okf")
    args = cli.parse_args()
    managed = ("index.md", "log.md", "wiki", "raw")
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        compile_bundle(tmp)
        generated = {p.relative_to(tmp): p.read_bytes() for p in tmp.rglob("*") if p.is_file()}
        current = set()
        dest = args.output.resolve()
        if dest == ROOT or ROOT in dest.parents and dest != ROOT / "okf":
            raise SystemExit("Use the managed okf/ path or a separate staging directory.")
        for item in managed:
            f = dest / item
            if f.is_file():
                current.add(f.relative_to(dest))
            elif f.is_dir():
                current.update(x.relative_to(dest) for x in f.rglob("*") if x.is_file())
        changed = [p for p, b in generated.items() if p not in current or (dest / p).read_bytes() != b]
        removed = current - generated.keys()
        if args.check:
            if changed or removed:
                raise SystemExit(f"OKF output drift: {len(changed)} changed, {len(removed)} no longer generated")
            return
        if removed:
            raise SystemExit("Refusing to delete unexpected files; review manually: " + ", ".join(map(str, sorted(removed))))
        for p in changed:
            f = dest / p
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(generated[p])


if __name__ == "__main__":
    main()
