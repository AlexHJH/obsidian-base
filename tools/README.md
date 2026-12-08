# 知识库编译与维护

- 原始写入：`inbox/` 收资料，`notes/` 保留专题原文，`chip-map/` 维护唯一规格主表。原文可照常在 Obsidian 编辑。
- 可发布边界：仅自这三个目录读取 **已提交** 的公开 Markdown 和已登记 JSON；不会读取 `daily/`、私有站点、Drive、邮件或工作区文件。不要把内部材料放进上述公开目录。
- 编译产物：`okf/index.md` 入口、`okf/log.md` 日志、`wiki/` 主题/术语/清单、`raw/` 固定来源清单、芯片规格导出和缺失来源审计。导读中的草稿或缺证据，不代表资料不存在于别处，也不是事实复核。
- 维护专题及清单改生成器的 `TOPICS` / `RECIPES`；不要手改生成目录。复核后的主张写回原笔记，保留可定位的出处、适用范围及日期；机器格式校验不等于事实核验，不自动写 `verified`。
- 对旧链接：有原件则在原笔记中恢复真实目标，否则保留缺口。移动或淘汰正式条目时，保留旧概念链接，用 `status: deprecated` 和 `superseded_by` 指向替代条目后再扩展编译器；生成器不会自动删除意外文件。

## 生成与验证

需要 Python 3.10+、Git（完整历史，用于固定每份来源版本）和 PyYAML。先提交源笔记（可以与生成产物分两个提交）。

```sh
python -m pip install 'PyYAML>=6,<7'
python tools/compile_okf.py
python tools/compile_okf.py --check
```

安装固定版 [Knowledge Compiler v1.3.0](https://github.com/GoogleCloudPlatform/knowledge-compiler/releases/tag/v1.3.0) 后：

```sh
vault-lint okf --strict --strict-drift --portable-links
vault-query "推理 P95 TPOT" --vault okf
vault-graph okf --json
```

[OKF v0.3 参考校验器](https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/skills/okf-generate/scripts/validate.py) 可独立校验：`python /path/to/validate.py --strict okf`。不开启自动回写、插件钩子或外部同步。
