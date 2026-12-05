import streamlit as st

# ページ設定
st.set_page_config(
    page_title="信州上田医療センター 腎臓内科 Clinical Suite",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 近未来UI用カスタムCSS
st.markdown("""
<style>
    /* 全体の背景（ディープネイビー〜サイバーダーク） */
    .stApp {
        background: radial-gradient(circle at 15% 10%, #0f203c 0%, #070b14 55%, #04070d 100%);
        color: #e2e8f0;
        font-family: 'Inter', 'Hiragino Kaku Gothic ProN', 'Meiryo', sans-serif;
    }

   /* サイドバーのスタイリング */
    section[data-testid="stSidebar"] {
        background-color: rgba(10, 16, 30, 0.95) !important;
        border-right: 1px solid rgba(56, 189, 248, 0.25) !important;
    }
    /* サイドバー内の文字・アプリ一覧を明るくする */
    section[data-testid="stSidebar"] a,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] a span {
        color: #e2e8f0 !important;
    }

    /* ヒーローヘッダー */
    .hero-container {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.14) 0%, rgba(15, 23, 42, 0.75) 100%);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-radius: 16px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.8rem;
        box-shadow: 0 0 30px rgba(14, 165, 233, 0.12);
        backdrop-filter: blur(12px);
    }
    .status-badge {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        color: #38bdf8;
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.4);
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        margin-bottom: 0.8rem;
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(90deg, #f8fafc 0%, #7dd3fc 50%, #38bdf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 0.02em;
    }
    .hero-subtitle {
        font-size: 0.95rem;
        color: #94a3b8;
        margin-top: 0.5rem;
        margin-bottom: 0;
    }

    /* カテゴリ見出し */
    .category-header {
        font-size: 1.05rem;
        font-weight: 700;
        color: #7dd3fc;
        letter-spacing: 0.06em;
        border-left: 4px solid #38bdf8;
        padding-left: 0.75rem;
        margin: 1.6rem 0 0.9rem 0;
        text-transform: uppercase;
    }

    /* ツールカード（グラスモーフィズム） */
    .tool-card {
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(56, 189, 248, 0.22);
        border-radius: 12px;
        padding: 1.1rem 1.2rem 0.7rem 1.2rem;
        margin-bottom: 0.4rem;
        transition: all 0.25s ease;
        min-height: 112px;
    }
    .tool-card:hover {
        border-color: rgba(56, 189, 248, 0.75);
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.2);
        transform: translateY(-2px);
    }
    .tool-title {
        font-size: 1.02rem;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 0.35rem;
    }
    .tool-desc {
        font-size: 0.82rem;
        color: #94a3b8;
        line-height: 1.45;
    }

   /* st.page_link ボタンの近未来デザイン化 */
    div[data-testid="stPageLink"] a {
        background: linear-gradient(90deg, rgba(14, 165, 233, 0.28), rgba(30, 58, 138, 0.45)) !important;
        border: 1px solid rgba(56, 189, 248, 0.6) !important;
        border-radius: 8px !important;
        padding: 0.45rem 0.9rem !important;
        margin-bottom: 1.1rem !important;
        transition: all 0.2s ease !important;
        justify-content: center !important;
    }
    /* ボタン内の文字色を強制的に白くする */
    div[data-testid="stPageLink"] a,
    div[data-testid="stPageLink"] a p,
    div[data-testid="stPageLink"] a span {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    div[data-testid="stPageLink"] a:hover {
        background: linear-gradient(90deg, rgba(14, 165, 233, 0.55), rgba(56, 189, 248, 0.5)) !important;
        border-color: #7dd3fc !important;
        box-shadow: 0 0 14px rgba(56, 189, 248, 0.45) !important;
    }

    /* 検索ボックス */
    div[data-testid="stTextInput"] input {
        background-color: rgba(15, 23, 42, 0.8) !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
        color: #f8fafc !important;
        border-radius: 10px !important;
    }
    /* プレースホルダー（薄文字）の色を明るくする */
    div[data-testid="stTextInput"] input::placeholder {
        color: #cbd5e1 !important;
        opacity: 1 !important;
    }
    /* フッター */
    .footer-note {
        margin-top: 2.5rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(148, 163, 184, 0.2);
        font-size: 0.78rem;
        color: #64748b;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ヒーローヘッダー
st.markdown("""
<div class="hero-container">
    <div class="status-badge">● SYSTEM ONLINE // NEPHRO-TOOLS v2</div>
    <h1 class="hero-title">信州上田医療センター 腎臓内科 Clinical Suite</h1>
    <p class="hero-subtitle">
        血液浄化・CKDリスク予測・薬物動態・電解質補正を統合した次世代臨床支援プラットフォーム
    </p>
</div>
""", unsafe_allow_html=True)

# ツール定義（pagesフォルダ内のファイル名に完全準拠）
TOOLS = {
    "🩸 血液浄化・アフェレシス (Blood Purification & Apheresis)": [
        {
            "title": "DFPP シミュレーター",
            "desc": "二重濾過血漿交換（DFPP）の置換液量・除去効率をシミュレーションします。",
            "path": "pages/01_DFPP_Simulator.py",
            "icon": "🔬",
            "tags": "dfpp 血漿交換 アフェレシス"
        },
        {
            "title": "SePE シミュレーター",
            "desc": "選択的血漿交換（SePE）の条件設定とアルブミン・IgG動態を予測します。",
            "path": "pages/02_sepe_simulator.py",
            "icon": "🧪",
            "tags": "sepe 血漿交換 アフェレシス"
        },
        {
            "title": "CHDF シミュレーター",
            "desc": "持続緩徐式血液濾過透析（CHDF）の浄化量・クリアランスを算出します。",
            "path": "pages/11_CHDF_Simulator.py",
            "icon": "⚙️",
            "tags": "chdf crrt 透析 集中治療"
        },
    ],
    "📊 CKD・リスク予測・管理 (CKD & Risk Prediction)": [
        {
            "title": "KFRE 腎不全リスク予測",
            "desc": "Kidney Failure Risk Equationを用い、2年・5年以内の腎代替療法移行リスクを算出します。",
            "path": "pages/12_KFRE_yosoku.py",
            "icon": "📈",
            "tags": "kfre ckd 予後 透析導入"
        },
        {
            "title": "PREVENT 心血管リスク予測",
            "desc": "CKM症候群に対応したAHA PREVENT式で心血管イベント発症リスクを評価します。",
            "path": "pages/13_PREVENT_yosoku.py",
            "icon": "🫀",
            "tags": "prevent ckm 心血管 リスク"
        },
        {
            "title": "LDLコレステロール管理",
            "desc": "動脈硬化性疾患予防ガイドラインに基づき、個別のLDL管理目標値を判定します。",
            "path": "pages/03_LDL_Manage.py",
            "icon": "🎯",
            "tags": "ldl 脂質 管理目標"
        },
    ],
    "💊 薬物動態・投与設計 (Pharmacokinetics & Dosing)": [
        {
            "title": "VCM 投与シミュレーター",
            "desc": "バンコマイシン（VCM）のAUCベース投与設計・血中濃度推移を予測します。",
            "path": "pages/06_VCM_Sim.py",
            "icon": "💉",
            "tags": "vcm バンコマイシン tdm 抗菌薬"
        },
        {
            "title": "CKD向け VCM投与設計",
            "desc": "腎機能低下・CKD患者に特化したバンコマイシン投与量調整をサポートします。",
            "path": "pages/08_VCM_CKD.py",
            "icon": "🛡️",
            "tags": "vcm ckd 腎機能 バンコマイシン"
        },
        {
            "title": "CKD 薬剤投与量調整",
            "desc": "eGFR・CCrに応じた主要薬剤の減量・投与間隔調整を素早く確認できます。",
            "path": "pages/07_CKD_Drug_Adj.py",
            "icon": "📋",
            "tags": "ckd 薬剤 投与量 腎排泄"
        },
        {
            "title": "過量服薬シミュレーター",
            "desc": "中毒・過量服薬時の血中濃度推移や血液浄化適応の検討を支援します。",
            "path": "pages/05_Overdose_Sim.py",
            "icon": "⚠️",
            "tags": "overdose 中毒 過量服薬"
        },
    ],
   "⚡ 電解質・救急・ユーティリティ (Electrolytes, Emergency & Tools)": [
        {
            "title": "血清Na補正シミュレーター",
            "desc": "低Na/高Na血症の補液組成・投与速度による血清Na値の変化を予測します。",
            "path": "pages/04_sodium_calc.py",
            "icon": "💧",
            "tags": "na ナトリウム 補液 電解質"
        },
        {
            "title": "尿中電解質予測システム",
            "desc": "採血推移・補液・食事・尿量から尿中Na/K・予想尿比重を逆算し、SIADHや塩類喪失などの病態を鑑別します。",
            "path": "pages/04_urine_calc.py",
            "icon": "🧪",
            "tags": "na k 尿 尿中電解質 siadh fena ttkg 補液 電解質 休日"
        },
        {
            "title": "Ca・電解質シミュレーター",
            "desc": "補正Ca値やカルシウム代謝に関連する臨床計算を行います。",
            "path": "pages/10_Ca_sim.py",
            "icon": "🦴",
            "tags": "ca カルシウム 電解質"
        },
        {
            "title": "ICLS 救急蘇生 Tips",
            "desc": "急変対応・ICLSプロトコルの要点やアルゴリズムを素早く参照できます。",
            "path": "pages/09_.ICLS_tips.py",
            "icon": "🚑",
            "tags": "icls bls 蘇生 救急"
        },
        {
            "title": "QRコード作成ツール",
            "desc": "院内資料や患者説明用URLから高画質なQRコード画像を即座に生成します。",
            "path": "pages/14_QR_Creator.py",
            "icon": "📱",
            "tags": "qr コード 画像 作成"
        },
    ]
}

# クイック検索バー
search_query = st.text_input(
    "🔍 ツールを検索",
    placeholder="キーワードを入力（例: DFPP, VCM, Na, KFRE, ICLS, QR...）",
    label_visibility="collapsed"
).strip().lower()

# カテゴリごとにカードを描画
found_any = False
for category, items in TOOLS.items():
    filtered_items = [
        item for item in items
        if not search_query
        or search_query in item["title"].lower()
        or search_query in item["desc"].lower()
        or search_query in item["tags"].lower()
    ]
    if not filtered_items:
        continue

    found_any = True
    st.markdown(f'<div class="category-header">{category}</div>', unsafe_allow_html=True)

    cols = st.columns(3)
    for idx, item in enumerate(filtered_items):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="tool-card">
                <div class="tool-title">{item['icon']} {item['title']}</div>
                <div class="tool-desc">{item['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            st.page_link(item["path"], label="ツールを起動 →", use_container_width=True)

if not found_any:
    st.info("該当するツールが見つかりませんでした。別のキーワードでお試しください。")

# フッター
st.markdown("""
<div class="footer-note">
    NHO Shinshu Ueda Medical Center — Department of Nephrology<br>
    ※本ツールは医療従事者の臨床判断を支援する目的で作成されています。最終的な診断・治療方針は各担当医の責任において決定してください。
</div>
""", unsafe_allow_html=True)
