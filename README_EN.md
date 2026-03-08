# Commit Anti-Poetry Generator

Transform code commit messages into "anti-poetry" (meaningless, chaotic text) to explore the absurdity of technical text.

## Project Introduction

This project transforms GitHub repository commit messages into absurd "anti-poetry". By randomly shuffling words, replacing technical terms, and adding meaningless filler words, it reveals the absurdity behind technical text.

## Installation

1. Clone or download the project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage Examples

```bash
# Basic usage
python -m src.main --repo user/repo --owner user

# Specify output file
python -m src.main --repo user/repo --output anti-poetry.txt

# Specify output format
python -m src.main --repo user/repo --format json

# Use configuration file
python -m src.main --repo user/repo --config config.yaml
```

## Configuration

Create a `config.yaml` file to customize randomization strategies:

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

## Output Formats

Supports multiple output formats:
- **Text**: Anti-poetry with colors and line breaks
- **JSON**: Structured output
- **HTML**: HTML formatted output

## Contributing

Issues and Pull Requests are welcome!

## License

MIT License

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
