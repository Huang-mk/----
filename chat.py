from config import MAX_TURNS


def build_messages(question, history):
    # 每次推理只传入一张图片，历史轮次复用该图片
    turns = list(history or [])[-MAX_TURNS:]
    messages = []
    for q, a in turns:
        messages.extend([
            {'role': 'user', 'content': [{'type': 'text', 'text': q}]},
            {'role': 'assistant', 'content': [{'type': 'text', 'text': a}]}
        ])
    messages.append({'role': 'user', 'content': [{'type': 'text', 'text': question}]})
    messages[0]['content'].insert(0, {'type': 'image'})
    return messages
