import requests

# メッセージ構造

class TextContent:
    def __init__(self, text):
        self.text = text

class Message:
    def __init__(self, content: TextContent, role="user"):
        self.content = content
        self.role = role

class MessageRole:
    USER = "user"
    ASSISTANT = "assistant"

# AtoA クライアント（HTTP通信）

class A2AClient:
    def __init__(self, server_url):
        self.server_url = server_url

    def send_message(self, message: Message):

        res = requests.post(self.server_url, json={
            "role": message.role,
            "content": {
                "text": message.content.text
            }
        })

        res_json = res.json()

        return Message(
        TextContent(res_json["content"]["text"]),
        role=res_json.get("role", "assistant")
        )

# 表示整形用

def pretty_print_message(msg: Message):
    print(f"[{msg.role}] {msg.content.text}")
