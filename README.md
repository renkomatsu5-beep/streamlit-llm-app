# BMI計算・健康アドバイスアプリ

このアプリは、身長と体重からBMI（Body Mass Index）を計算し、AIを活用した専門家による健康アドバイスを提供するStreamlitアプリケーションです。

## 機能

- **BMI自動計算**: 身長と体重から自動的にBMIを算出
- **AI健康アドバイス**: OpenAI GPT-3.5を使用した個別化されたアドバイス
- **2種類の専門家**: 運動面の専門家と食事面の専門家から選択可能
- **性別対応**: 男性・女性それぞれに適したアドバイス
- **4段階の判定**: 低体重、普通体重、肥満(1度)、肥満(2度以上)に対応

## 必要要件

- Python 3.11以上
- OpenAI APIキー

## インストール方法

1. リポジトリをクローン
```bash
git clone https://github.com/renkomatsu5-beep/streamlit-llm-app.git
cd streamlit-llm-app
```

2. 仮想環境を作成して有効化
```bash
python -m venv env
# Windowsの場合
env\Scripts\activate
# macOS/Linuxの場合
source env/bin/activate
```

3. 必要なパッケージをインストール
```bash
pip install -r requirements.txt
```

4. `.env`ファイルを作成し、OpenAI APIキーを設定
```bash
OPENAI_API_KEY=your_api_key_here
```

## 使い方

1. アプリを起動
```bash
streamlit run app.py
```

2. ブラウザが自動的に開きます（開かない場合は http://localhost:8501 にアクセス）

3. 以下の情報を入力
   - 性別を選択
   - 身長（cm）を入力
   - 体重（kg）を入力
   - アドバイザー（運動面の専門家 or 食事面の専門家）を選択

4. 「BMIを計算」ボタンをクリック

5. AIによる個別化された健康アドバイスが表示されます

## ファイル構成

```
streamlit-llm-app/
├── app.py              # メインアプリケーション
├── requirements.txt    # 必要なパッケージリスト
├── .env               # 環境変数（APIキー）
└── README.md          # このファイル
```

## 注意事項

- このアプリは一般的な健康情報を提供するものであり、医学的診断や治療に代わるものではありません
- 健康上の懸念がある場合は、必ず医療専門家にご相談ください
- OpenAI APIの利用には料金が発生する場合があります

## ライセンス

MIT License

## 作成者

renkomatsu5-beep