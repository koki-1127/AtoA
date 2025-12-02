
# FlaskライブラリからWebサーバー用の機能を読み込む
from flask import Flask, request, jsonify

# Flaskアプリケーションの作成
app = Flask(__name__)

# /a2a というURLにPOSTでアクセスされたときの処理を定義
@app.route("/a2a", methods=["POST"])
def a2a_handler():
    # POSTされたJSONデータを取得
    data = request.json
    # 送られてきたメッセージの本文を取得
    msg = data["content"]["text"]

    # AI②が受け取ったメッセージをログに表示
    print(f"[AI②] AI①から受信: {msg}")

    # 元のユーザーメッセージだけを取り出す（「こんにちは　私はAI①です」 → 「こんにちは」）
    original = msg.split("　")[0]

    # 「こんにちは」と返す、その他は「分かりません」と返す
    if original == "こんにちは":
        reply = "こんにちは　私はAI②です"
    else:
        reply = "分かりません　私はAI②です"

    # AI①に返すメッセージをログに表示
    print(f"[AI②] AI①へ送信: {reply}")

    # 返答用JSONを作成
    response = {
        "role": "assistant",
        "content": {
            "type": "text",
            "text": reply
        }
    }
    # AI①に返答を送る
    return jsonify(response)


# このファイルを直接実行した場合にサーバーを起動
if __name__ == "__main__":
    print("AI②（Responder）起動 http://localhost:5001/a2a …")
    # 0.0.0.0で公開、ポート5001で待機
    app.run(host="0.0.0.0", port=5001)

