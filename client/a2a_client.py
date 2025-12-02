# プロジェクト直下をimport検索パスに追加する
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from a2a_utils import (
    A2AClient, Message, TextContent, MessageRole, pretty_print_message
)

# ユーザー入力を受け付けるクライアント

def main():
    user_text = input("「こんにちは」と入力: ")

    # AI①（Coordinator）に接続
    client = A2AClient("http://localhost:5000/a2a")

    # メッセージ作成
    msg = Message(
        content=TextContent(text=user_text),
        role=MessageRole.USER
    )

    response = client.send_message(msg)
    pretty_print_message(response)


if __name__ == "__main__":
    main()
