import torch
from transformers import AutoProcessor, AutoModelForVision2Seq
from config import MODEL_ID, MODEL_DIR, DEVICE


def download():
    from huggingface_hub import snapshot_download
    snapshot_download(MODEL_ID, local_dir=MODEL_DIR,
                      ignore_patterns=['*.bin', '*.onnx', '*.gguf'])
    print(f'模型已下载至 {MODEL_DIR}')


def load_model():
    if not MODEL_DIR.exists():
        raise FileNotFoundError('请先运行 python load.py 下载模型')
    processor = AutoProcessor.from_pretrained(MODEL_DIR, local_files_only=True)
    model = AutoModelForVision2Seq.from_pretrained(
        MODEL_DIR, torch_dtype=torch.float32, local_files_only=True,
        attn_implementation='eager').to(DEVICE).eval()
    return processor, model


if __name__ == '__main__':
    download()
    processor, model = load_model()
    print('CPU 权重加载成功')
