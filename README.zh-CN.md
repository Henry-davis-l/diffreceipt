# DiffReceipt

**把 Git 改动交给别人审查时，也把「哪些内容没交」说清楚。**

适合让 Codex、Claude Code 或同事接手复核。默认把已暂存和未暂存改动分开，
汇总每个文件，并列出没装进审查包的原因，例如超预算、二进制、未跟踪或疑似凭据。
工具本地运行，不调用模型，不上传任何文件。[查看示例](examples/demo.md)。

```sh
python /path/to/diffreceipt/diffreceipt.py --repo /path/to/project > review.md
```

需要 Python 3.9+ 和 Git 2.30+。建议将报告输出到被审查仓库以外。

- `--base main`：对照指定提交或分支检查净改动，不会联网更新分支。
- `--max-bytes 12000`：限制补丁内容的总字节数，不限制清单长度。
- `--format json`：输出结构化报告。
- `--require-complete`：有遗漏时仍输出报告，并以状态码 2 退出。

未跟踪文件默认只显示名字，可以暂存后再纳入补丁。这不是密钥扫描器；
文件名和未被识别的敏感内容仍可能出现在报告里，分享前请自己检查。
