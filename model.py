import time
import torch
from PIL import ImageOps
from config import MAX_IMAGE_SIZE, DEVICE
from load import load_model
from chat import build_messages


class VisionAssistant:
    def __init__(self):
        self.processor, self.model = load_model()

    @torch.inference_mode()
    def answer(self, image, question, history=None, max_tokens=128, temperature=0.0):
        image = ImageOps.exif_transpose(image).convert('RGB')
        image.thumbnail((MAX_IMAGE_SIZE, MAX_IMAGE_SIZE))
        messages = build_messages(question, history)
        prompt = self.processor.apply_chat_template(messages, add_generation_prompt=True)
        inputs = self.processor(text=prompt, images=[image], return_tensors='pt').to(DEVICE)
        options = {'max_new_tokens': int(max_tokens), 'do_sample': temperature > 0}
        if temperature > 0:
            options.update(temperature=float(temperature), top_p=0.9)
        start = time.perf_counter()
        output = self.model.generate(**inputs, **options)
        elapsed = time.perf_counter() - start
        generated = output[:, inputs['input_ids'].shape[1]:]
        answer = self.processor.batch_decode(generated, skip_special_tokens=True)[0].strip()
        count = generated.shape[1]
        return answer, f'耗时 {elapsed:.2f} s | 生成 {count} tokens | {count/max(elapsed, 1e-9):.2f} tokens/s'
