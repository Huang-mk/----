# 作业三｜本地多模态图片问答

使用 SmolVLM-500M-Instruct 作为视觉语言模型，在 Mac 上通过 PyTorch 进行 CPU 推理，并用 Gradio 制作图片问答界面。输入一张图片和文字问题，模型返回与图像内容相关的回答。整个推理过程在本地完成。

## 运行效果

![本地多模态问答实际运行界面](截屏2026-12-17%2009.49.02.png)

2026-12-17 的运行记录：模型权重下载约 1.02 GB，CPU 加载成功。上传一张聊天应用截图后，模型进行了三轮问答，其中两次回答如下。

| 输入问题 | 模型实际回答 |
| --- | --- |
| describe what you have seen | A webpage that is opened to a chat app. |
| anything else? | There is a chat box at the bottom of the screen. |

最后一次生成耗时 **9.58 s**，生成 13 tokens，速度约 **1.36 tokens/s**。这只是截图中一次 CPU 推理的记录，不代表平均性能；耗时不含权重加载和图文预处理。

## 环境与运行

推荐 Python 3.11，至少预留 8 GB 内存与数 GB 磁盘空间。首次运行需要联网下载预训练权重。macOS、Linux 下进入项目目录执行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python load.py
python app.py
```

Windows PowerShell 激活虚拟环境的命令为 `.\.venv\Scripts\Activate.ps1`。

`load.py` 将权重下载到 `weights/` 并检查 CPU 加载情况。已经下载过模型时，之后直接执行 `python app.py` 即可。打开终端显示的本地网页地址，上传图片后输入问题。若默认端口 7860 已被占用，使用实际显示的端口（本次运行是 7862）。

## 实现过程

```mermaid
flowchart LR
    A[图片] --> B[图像预处理]
    B --> C[视觉编码器]
    C --> D[特征映射]
    E[问题与历史] --> F[Tokenizer]
    D --> G[语言模型]
    F --> G
    G --> H[生成文本回答]
```

SmolVLM 先提取图片特征，再结合文本 token 生成回答。程序使用 Processor 构造图文输入，直接加载本地权重，在 CPU 上执行 `generate()`，只解码新增的 token。温度为 0 时采用贪心解码，大于 0 时使用采样。界面提供生成长度和 Temperature 调节，以及耗时、token 数量和速度统计。

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `app.py` | Gradio 界面、问答交互 |
| `load.py` | 下载和加载模型与 Processor |
| `model.py` | 图片预处理、模型生成及计时 |
| `chat.py` | 最近三轮历史拼接 |
| `config.py` | 模型路径、设备和参数 |
| `requirements.txt` | Python 依赖 |

## 局限性

目前只支持单张图片，多轮提问时复用同一张图片，更换图片会清空对话。500M 模型的资源需求较小，但中文、复杂推理、计数和 OCR 能力有限。建议优先使用英文提问；不能把模型回答直接视为准确识别结果。

参考：[SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct) · [Transformers](https://huggingface.co/docs/transformers/) · [Gradio](https://www.gradio.app/)
