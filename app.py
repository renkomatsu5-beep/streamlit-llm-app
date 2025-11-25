from dotenv import load_dotenv
import streamlit as st
import os
from openai import OpenAI

load_dotenv()

# OpenAI クライアントの初期化
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ページ設定
st.set_page_config(
    page_title="BMI計算・健康アドバイス",
    page_icon="⚕️",
    layout="centered"
)

# タイトル
st.title("⚕️ BMI計算・健康アドバイスアプリ")

# アプリの概要
st.markdown("""
### 📋 アプリの概要
このアプリでは、あなたの身長と体重からBMI（Body Mass Index：体格指数）を計算し、
運動面または食事面の専門家から健康に関するアドバイスを受けることができます。
""")

# 操作方法
with st.expander("📖 操作方法を見る", expanded=False):
    st.markdown("""
    #### 使い方
    1. **性別を選択** - 男性または女性を選んでください
    2. **身長を入力** - あなたの身長をセンチメートル（cm）で入力してください
    3. **体重を入力** - あなたの体重をキログラム（kg）で入力してください
    4. **アドバイザーを選択** - 運動面の専門家(A)または食事面の専門家(B)を選んでください
    5. **「BMIを計算」ボタンをクリック** - BMI値と健康アドバイスが表示されます
    
    #### BMI（体格指数）とは？
    BMIは、身長と体重から算出される肥満度を表す指標です。
    
    **計算式:** BMI = 体重(kg) ÷ {身長(m) × 身長(m)}
    
    #### アドバイザーについて
    - **A：運動面の専門家** - 運動やトレーニングに関する具体的なアドバイスを提供
    - **B：食事面の専門家** - 食事や栄養に関する具体的なアドバイスを提供
    """)

st.markdown("---")

# 入力フォーム
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox(
        "性別を選択してください",
        ["男性", "女性"]
    )
    
    height = st.number_input(
        "身長 (cm)",
        min_value=100.0,
        max_value=250.0,
        value=170.0,
        step=0.1
    )

with col2:
    st.write("")  # スペース調整
    st.write("")  # スペース調整
    
    weight = st.number_input(
        "体重 (kg)",
        min_value=30.0,
        max_value=200.0,
        value=60.0,
        step=0.1
    )

# アドバイザー選択
st.markdown("### 👥 アドバイザーを選択してください")
advisor = st.radio(
    "どちらの専門家からアドバイスを受けますか？",
    ["A：運動面の専門家", "B：食事面の専門家"],
    horizontal=True
)

# 計算ボタン
if st.button("BMIを計算", type="primary", use_container_width=True):
    # BMI計算
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    
    # BMI判定
    if bmi < 18.5:
        category = "低体重"
        color = "blue"
    elif 18.5 <= bmi < 25:
        category = "普通体重"
        color = "green"
    elif 25 <= bmi < 30:
        category = "肥満(1度)"
        color = "orange"
    else:  # bmi >= 30
        category = "肥満(2度以上)"
        color = "red"
    
    # LLMプロンプトの作成
    advisor_type = "運動面" if "A：運動面の専門家" in advisor else "食事面"
    
    # BMI判定に応じた詳細なガイダンス
    if category == "低体重":
        category_guidance = """
低体重の方へのアドバイス：
- 健康的に体重を増やす方法に焦点を当ててください
- 無理なく継続できる方法を提案してください
- 栄養不足や筋力低下のリスクについて言及してください
"""
        if advisor_type == "運動面":
            specific_guidance = """
- 筋力トレーニングの具体的なメニュー（スクワット、腕立て伏せなど）
- 週何回、何分程度の運動が適切か
- 負荷の設定方法（回数、セット数）
- 運動後の栄養補給の重要性
- 急激な運動を避ける理由
"""
        else:
            specific_guidance = """
- 1日の食事回数と間食の取り入れ方
- 必要なタンパク質量（体重×何g）と食材例
- エネルギー源となる炭水化物の摂取方法
- 良質な脂質の食材（ナッツ、アボカドなど）
- 食事量を増やすための具体的な工夫
"""
    
    elif category == "普通体重":
        category_guidance = """
普通体重の方へのアドバイス：
- 現在の健康的な体重を維持する方法を提案してください
- 今後も健康を保つための習慣づくりに焦点を当ててください
- バランスの取れた生活習慣を奨励してください
"""
        if advisor_type == "運動面":
            specific_guidance = """
- 週何回の有酸素運動が推奨されるか（ウォーキング、ジョギングなど）
- 筋力トレーニングの頻度と全身運動の重要性
- ストレッチやヨガで柔軟性を高める方法
- 日常生活での活動量を増やすコツ（階段利用など）
- 運動を習慣化するためのアドバイス
"""
        else:
            specific_guidance = """
- バランスの良い食事の基本（主食・主菜・副菜）
- 毎食の野菜摂取目安量（手のひら何個分など）
- タンパク質の適切な摂取量と食材
- 1日の水分補給の目安量
- 規則正しい食事時間の重要性
"""
    
    elif category == "肥満(1度)":
        category_guidance = """
肥満(1度)の方へのアドバイス：
- 無理のない減量方法（月1-2kg程度）を提案してください
- 生活習慣の改善に焦点を当ててください
- モチベーションを維持できる実践的なアドバイスをしてください
"""
        if advisor_type == "運動面":
            specific_guidance = """
- 週何回の有酸素運動が効果的か（早歩き、水泳など）
- 適切な運動強度（心拍数や会話ができる程度）
- 筋トレで基礎代謝を上げる方法
- 1日の目標歩数
- 段階的に運動を増やしていく具体的なプラン
"""
        else:
            specific_guidance = """
- 1日の摂取カロリーをどのくらい減らすべきか
- 食べる順番（野菜から食べるなど）の効果
- 糖質の質を改善する方法（白米→玄米など）
- 間食を健康的なものに変える具体例
- 避けるべき食品やドリンク
"""
    
    else:  # 肥満(2度以上)
        category_guidance = """
肥満(2度以上)の方へのアドバイス：
- 健康リスクについて優しく説明してください
- 医療専門家への相談を推奨してください
- 無理のない、段階的なアプローチを提案してください
- 励ましの言葉を多く含めてください
"""
        if advisor_type == "運動面":
            specific_guidance = """
- まずは短時間の軽い運動（1日20分のウォーキングなど）から始める
- 関節への負担が少ない運動（水中ウォーキングなど）
- 段階的に運動時間を延ばす具体的な計画
- 運動開始前に医師に相談すべき理由
- 無理をせず、体の声を聞くことの重要性
"""
        else:
            specific_guidance = """
- 栄養士による専門的な食事指導の重要性
- 食事記録をつけることの効果
- 現実的な減量目標（月何kg）
- 野菜を中心とした食事の組み立て方
- 極端な食事制限やダイエットを避けるべき理由
"""
    
    # 性別に応じたガイダンス
    if gender == "男性":
        gender_guidance = "男性の場合、筋肉量の維持・増加が基礎代謝に大きく影響します。これを考慮したアドバイスを含めてください。"
    else:
        gender_guidance = "女性の場合、ホルモンバランス、骨密度、カルシウムや鉄分の摂取が特に重要です。これを考慮したアドバイスを含めてください。"
    
    prompt = f"""
あなたは{advisor_type}の専門家で、優しく親身になって健康アドバイスをする専門家です。

**ユーザー情報:**
- 性別: {gender}
- 身長: {height}cm
- 体重: {weight}kg
- BMI: {bmi:.1f}
- 判定: {category}

{category_guidance}

**{advisor_type}の専門家として、以下の内容を含めてアドバイスしてください：**
{specific_guidance}

**性別に応じた配慮:**
{gender_guidance}

**出力形式:**
1. まず、現在の{category}状態について2-3文で優しく説明
2. 「**具体的なアドバイス**」という見出しの下に、箇条書きで5つの実践的なアドバイス
3. 最後に{gender}向けの追加アドバイスを1-2文で

専門用語は避け、親しみやすく励ましの言葉を含めてください。
数値は具体的に（週3回、30分など）示してください。
"""
    
    # LLMからアドバイスを取得
    with st.spinner("専門家がアドバイスを作成中..."):
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "あなたは親切で知識豊富な健康アドバイザーです。ユーザーの健康状態に応じて、実践的で具体的なアドバイスを提供します。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=800
            )
            
            llm_advice = response.choices[0].message.content
            
            # アドバイスの整形
            advice = f"""
### 📊 判定結果: {category}

**あなたのBMI:** {bmi:.1f}

#### {'🏃‍♂️ 運動面の専門家' if advisor_type == '運動面' else '🍽️ 食事面の専門家'}からのアドバイス

{llm_advice}
"""
            
        except Exception as e:
            st.error(f"アドバイスの生成中にエラーが発生しました: {str(e)}")
            st.info("OpenAI APIキーが設定されているか確認してください。.envファイルにOPENAI_API_KEY=your_api_keyを追加してください。")
            advice = None
    
    # 結果表示
    if advice:
        st.markdown("---")
        if color == "green":
            st.success(advice)
        elif color == "blue":
            st.info(advice)
        elif color == "orange":
            st.warning(advice)
        else:
            st.error(advice)
    
    # BMI基準表
    st.markdown("---")
    st.subheader("📋 BMI基準値（日本肥満学会）")
    st.table({
        "分類": ["低体重", "普通体重", "肥満(1度)", "肥満(2度)", "肥満(3度)", "肥満(4度)"],
        "BMI": ["< 18.5", "18.5 - 24.9", "25.0 - 29.9", "30.0 - 34.9", "35.0 - 39.9", "≥ 40.0"]
    })

# フッター
st.markdown("---")
st.caption("⚠️ このアプリは一般的な健康情報を提供するものであり、医学的診断や治療に代わるものではありません。")
