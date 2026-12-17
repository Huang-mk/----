import gradio as gr
from model import VisionAssistant


def create_app(engine):
    def respond(image, question, history, limit, temperature):
        history = list(history or [])
        if image is None or not question.strip():
            raise gr.Error('请上传图片并输入问题')
        answer, stats = engine.answer(image, question.strip(), history, limit, temperature)
        history.append((question.strip(), answer))
        display = [{'role': role, 'content': content} for q, a in history
                   for role, content in [('user', q), ('assistant', a)]]
        return display, history, '', stats

    def reset():
        return [], [], '', ''

    with gr.Blocks(title='Local VLM Chat', theme=gr.themes.Soft()) as demo:
        gr.Markdown('# 本地多模态图片问答助手\nSmolVLM-500M · CPU 推理 · 无商业 API\n建议优先使用英文提问，小模型中文能力有限。')
        state = gr.State([])
        with gr.Row():
            with gr.Column(scale=1):
                image = gr.Image(type='pil', label='上传图片', sources=['upload'])
                limit = gr.Slider(32, 256, value=128, step=32, label='最大生成 tokens')
                temperature = gr.Slider(0, 1, value=0, step=0.1, label='Temperature（0 为贪心解码）')
                clear = gr.Button('清空对话')
            with gr.Column(scale=2):
                bot = gr.Chatbot(type='messages', label='图片问答', height=420)
                question = gr.Textbox(label='问题', placeholder='What can you see in this image?')
                send = gr.Button('发送', variant='primary')
                stats = gr.Textbox(label='推理统计', interactive=False)
        inputs = [image, question, state, limit, temperature]
        outputs = [bot, state, question, stats]
        send.click(respond, inputs, outputs, concurrency_limit=1, concurrency_id='inference')
        question.submit(respond, inputs, outputs, concurrency_limit=1, concurrency_id='inference')
        clear.click(reset, outputs=outputs)
        image.change(reset, outputs=outputs)
    return demo


if __name__ == '__main__':
    create_app(VisionAssistant()).queue().launch(server_name='127.0.0.1', share=False)
