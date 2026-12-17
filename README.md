# Local VLM Chat — 本地多模态图片问答助手

本项目使用 Hugging Face 的 SmolVLM-500M-Instruct 预训练视觉语言模型，结合 PyTorch 和 Gradio，实现无需独立显卡的本地图片问答。首次下载权重需要网络，之后模型推理无需调用云端 API。本项目不包含模型训练或文生图功能。

## 原理

```mermaid
flowchart LR
 A[图片] --> B[图像预处理]
 B --> C[视觉编码器]
 C --> D[视觉特征映射]
 E[文字问题与历史] --> F[Tokenizer]
 F --> G[语言模型]
 D --> G
 G --> H[自回归生成回答]
 H --> I[Gradio 页面]
```

SmolVLM 使用视觉编码器提取图像特征，通过连接模块将其与文本表示结合，再由语言模型逐步生成回答。程序通过 Processor 处理图文输入，直接加载本地模型权重，在 CPU 上执行 `generate`，只解码新增 token，避免将输入提示重复显示。Temperature 为 0 时采用贪心生成；大于 0 时使用采样。模型并非自行训练。

## 文件结构

| 文件 | 用途 |
|---|---|
| config.py | 模型路径、CPU 和上下文配置 |
| load.py | 下载模型及加载本地权重 |
| model.py | 图文预处理、生成及速度统计 |
| chat.py | 最近三轮对话历史拼接 |
| app.py | Gradio 交互页面 |

## 安装和运行（推荐 Python 3.11）

建议至少 8 GB 内存并预留数 GB 磁盘空间；实际占用需测试。

macOS / Linux：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python load.py
python app.py
```

Windows PowerShell：将虚拟环境激活命令替换为 `.\.venv\Scripts\Activate.ps1`，创建环境时可使用 `py -3.11 -m venv .venv`。

打开终端显示的本地网址（通常为 http://127.0.0.1:7860）。上传图片，输入英文问题，点击发送。更换图片会清空旧对话。推理期间请勿切换图片或清空会话。

## 实验与展示

使用 `assets/sample.png`（程序绘制的简单几何图形）进行基础测试，也可自行上传实物照片。建议测试：

| 测试问题 | 参考答案（不是模型实测输出） | 实际回答 / 耗时 |
|---|---|---|
| What color is the circle? | Red | 待实测 |
| What shape is on the right? | Blue square / square | 待实测 |
| How many shapes are there? | Two | 待实测 |

运行后记录真实回答和页面显示的耗时、生成速度，并保存实际页面截图至 `assets/demo.png`，可在此处加入 `![运行截图](assets/demo.png)`。目前未完成真实权重推理测试，不虚构性能数据。统计时间为 generate 调用耗时，不包括模型加载、预处理和解码。

## 局限性

小模型可能出现错误识别、计数错误或幻觉，英文提问通常更适合该模型。当前只支持单张图片及最近三轮上下文，非流式生成，不适合复杂数学题和精确 OCR。CPU 速度依赖硬件与图片大小。

## 参考资料

- 模型：https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Transformers：https://huggingface.co/docs/transformers/
- Gradio：https://www.gradio.app/docs/

模型权重不上传至 GitHub，使用 load.py 单独下载，并遵循原模型许可。
