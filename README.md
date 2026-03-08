# Commit Anti-Poetry Generator

将代码提交信息转化为"反诗歌"（无意义、混乱的文本），探索技术文本的荒谬性。

## 项目简介

这个项目将 GitHub 仓库的 commit messages 转化为荒谬的"反诗歌"。通过随机打乱单词、替换技术术语、添加无意义填充词，揭示技术文本背后的荒谬性。

## 安装步骤

1. 克隆或下载项目
2. 安装依赖：

```bash
pip install -r requirements.txt
```

## 使用示例

```bash
# 基本用法
python -m src.main --repo user/repo --owner user

# 指定输出文件
python -m src.main --repo user/repo --output anti-poetry.txt

# 指定输出格式
python -m src.main --repo user/repo --format json

# 使用配置文件
python -m src.main --repo user/repo --config config.yaml
```

## 配置说明

创建 `config.yaml` 文件来自定义随机化策略：

```yaml
randomization:
  shuffle_words: true
  shuffle_probability: 0.7
  replace_terms: true
  fillers:
    - "quantum"
    - "neural"
    - "cyber"
    - "matrix"
```

## 输出格式

支持多种输出格式：
- **文本**：带颜色和换行的反诗歌
- **JSON**：结构化输出
- **HTML**：HTML 格式输出

## 贡献指南

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
