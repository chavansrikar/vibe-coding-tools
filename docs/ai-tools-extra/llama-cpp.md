# 12. llama.cpp

> A C/C++ inference engine for running quantized language models locally with minimal resources.

| | |
|---|---|
| **Rank** | 12 of 25 |
| **Track** | [3. Local & open source](../AI-TOOLS-EXTRA.md) |
| **Free status** | Open source |
| **Best for** | Running local models on ordinary hardware |
| **Official site** | [https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) |
| **Pricing / limits** | [Check current pricing](https://github.com/ggml-org/llama.cpp) |

## Why this tool is included

Explains what tools like Ollama do underneath and works on low-spec machines.

## Free plan & limits

- **Status:** Open source
- **Details:** Free and open source; you supply the hardware and a compatible model file.
- Verify on the [official pricing page](https://github.com/ggml-org/llama.cpp) — free tiers change often.

## How to get started

1. Clone the repository and follow the build instructions for your OS.
2. Download a small quantized model in GGUF format.
3. Run the CLI with the model path and a short prompt.
4. Compare its answer with a hosted model.

## Example prompt

```text
Explain in simple terms what a quantized model is and why it needs less memory.
```

## Tips for beginners

- Start with one small task and change one thing at a time.
- Never place an API key or token in source code — use an environment variable.
- Check the license and free limits before using a generated asset commercially.

## See also

- [All 25 extra tools](../AI-TOOLS-EXTRA.md)
- [Priority 30 track](../PRIORITY-30.md)
- [Full directory](../../README.md)
