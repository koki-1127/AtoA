
# FlaskライブラリでWebサーバー、requestsライブラリでAI②にHTTPリクエストを送る
from flask import Flask, request, jsonify
import requests

# AI②サーバーのURL
AI2_URL = "http://localhost:5001/a2a"

# Flaskアプリケーションを作成
app = Flask(__name__)

# /a2a というURLにPOSTでアクセスされたときの処理
@app.route("/a2a", methods=["POST"])
def a2a_handler():
    # POSTされたJSONデータを取得
    data = request.json
    # ユーザーが送ったメッセージを取得
    user_msg = data["content"]["text"]

    # ログに表示
    print(f"[AI①] ユーザーから受信: {user_msg}")

    # AI②に送信するメッセージを作成
    # 「私はAI①です」を付けて識別できるようにする
    msg_to_ai2 = f"{user_msg}　私はAI①です"
    print(f"[AI①] AI②へ送信: {msg_to_ai2}")

    # AI②に送るためのJSONを作成
    payload = {
        "role": "user",
        "content": {
            "type": "text",
            "text": msg_to_ai2
        }
    }

    # AI②にHTTPリクエストで送信して返答を受け取る
    ai2_response = requests.post(AI2_URL, json=payload).json()
    # AI②の返答メッセージだけを取り出す
    ai2_msg = ai2_response["content"]["text"]

    # ログに表示
    print(f"[AI①] AI②から受信: {ai2_msg}")
    print(f"[AI①] ユーザーへ送信: {ai2_msg}")

    # 返答をそのままユーザーに返す
    return jsonify(ai2_response)


# このファイルを直接実行した場合にサーバーを起動
if __name__ == "__main__":
    print("AI①（Coordinator）起動 http://localhost:5000/a2a …")
    # 0.0.0.0で公開、ポート5000で待機
    app.run(host="0.0.0.0", port=5000)