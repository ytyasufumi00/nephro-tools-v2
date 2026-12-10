import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="尿中電解質予測システム",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit側の余白・ヘッダーを抑えてスマホでも全幅表示するCSS
st.markdown(
    """
    <style>
      .block-container {
        padding-top: 0.25rem;
        padding-bottom: 0rem;
        padding-left: 0rem;
        padding-right: 0rem;
        max-width: 100%;
      }
      header[data-testid="stHeader"] {
        height: 0rem;
        visibility: hidden;
      }
      iframe {
        width: 100%;
        border: none;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = r"""
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>尿中電解質予測システム（休日対応・水電解質ダイナミクス＆3段階トリアージ評価シミュレーター）</title>
  <style>
    :root {
      --bg-page: #f1f5f9;
      --bg-card: #ffffff;
      --bg-sub: #f8fafc;
      --bg-dark: #0f172a;
      --bg-dark-sub: #1e293b;
      --border-light: #e2e8f0;
      --border-mid: #cbd5e1;
      --text-main: #0f172a;
      --text-sub: #475569;
      --text-muted: #64748b;
      --primary: #0f766e;
      --primary-dark: #115e59;
      --primary-soft: #ccfbf1;
      --navy: #1e3a5f;

      /* 重要度4色調トークン（さりげない枠線・左バー・淡い背景ティント） */
      --t-ok-left: #10b981;
      --t-ok-border: #bbf7d0;
      --t-ok-bg: #f7fdf9;
      --t-ok-badge-bg: #dcfce7;
      --t-ok-badge-fg: #166534;

      --t-warn-left: #d97706;
      --t-warn-border: #fde68a;
      --t-warn-bg: #fffdf6;
      --t-warn-badge-bg: #fef3c7;
      --t-warn-badge-fg: #92400e;

      --t-orange-left: #ea580c;
      --t-orange-border: #fed7aa;
      --t-orange-bg: #fffaf5;
      --t-orange-badge-bg: #ffedd5;
      --t-orange-badge-fg: #9a3412;

      --t-danger-left: #dc2626;
      --t-danger-border: #fecaca;
      --t-danger-bg: #fef7f7;
      --t-danger-badge-bg: #fee2e2;
      --t-danger-badge-fg: #991b1b;

      --radius-lg: 14px;
      --radius-md: 10px;
      --radius-sm: 7px;
      --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.07);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Hiragino Kaku Gothic ProN", "Hiragino Sans", "Yu Gothic", "Meiryo", sans-serif;
      background-color: var(--bg-page);
      color: var(--text-main);
      line-height: 1.5;
      padding-bottom: 48px;
    }

    /* ヘッダー */
    .app-header {
      background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 65%, #115e59 100%);
      color: #ffffff;
      padding: 14px 16px;
      border-bottom: 3px solid #14b8a6;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.2);
    }

    .header-inner {
      max-width: 1180px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-icon {
      width: 42px;
      height: 42px;
      border-radius: 10px;
      background: linear-gradient(135deg, #0f766e, #14b8a6);
      border: 1px solid rgba(255, 255, 255, 0.3);
      color: #ffffff;
      font-weight: 800;
      font-size: 13px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .brand-title {
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.01em;
    }

    .brand-sub {
      font-size: 11px;
      color: #cbd5e1;
      margin-top: 2px;
    }

    .preset-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
      padding-top: 8px;
      border-top: 1px solid rgba(148, 163, 184, 0.24);
    }

    .preset-label {
      font-size: 11px;
      color: #94a3b8;
      font-weight: 800;
      white-space: nowrap;
      margin-right: 4px;
    }

    .btn-preset {
      border: 1px solid rgba(148, 163, 184, 0.35);
      background-color: rgba(15, 23, 42, 0.55);
      color: #f1f5f9;
      font-size: 11.5px;
      font-weight: 700;
      padding: 5px 10px;
      border-radius: var(--radius-sm);
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s;
    }

    .btn-preset:hover {
      background-color: rgba(30, 41, 59, 0.9);
      border-color: #94a3b8;
    }

    .btn-preset.active {
      background-color: #0f766e;
      border-color: #5eead4;
      color: #ffffff;
      box-shadow: 0 0 0 2px rgba(94, 234, 212, 0.25);
    }

    /* メインコンテナ */
    .container {
      max-width: 1180px;
      margin: 16px auto 0;
      padding: 0 14px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* クイックナビバー（最上部完全固定：高さ変動・スクロールバー出現による入力ブレをゼロ化） */
    .quick-nav-bar {
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-md);
      padding: 0 14px;
      height: 44px;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-wrap: nowrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      overflow: hidden;
    }

    .quick-nav-left {
      display: flex;
      flex-wrap: nowrap;
      align-items: center;
      gap: 6px;
      overflow-x: auto;
      overflow-y: hidden;
      scrollbar-width: none;
      -ms-overflow-style: none;
      min-width: 0;
      flex: 1 1 auto;
      height: 100%;
    }

    .quick-nav-left::-webkit-scrollbar {
      display: none;
    }

    .quick-nav-right {
      display: flex;
      flex-wrap: nowrap;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }

    @media (max-width: 640px) {
      .quick-nav-bar {
        height: auto;
        min-height: 76px;
        padding: 8px 12px;
        flex-wrap: wrap;
        gap: 6px;
      }
      .quick-nav-left {
        height: 28px;
        width: 100%;
      }
      .quick-nav-right {
        width: 100%;
        justify-content: flex-end;
      }
    }

    .quick-nav-title {
      font-size: 11.5px;
      font-weight: 800;
      color: var(--navy);
      white-space: nowrap;
      margin-right: 2px;
    }

    .qnav-chip {
      border: 1px solid var(--border-mid);
      background-color: var(--bg-sub);
      color: var(--text-main);
      font-size: 11px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 999px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      transition: transform 0.12s, box-shadow 0.12s;
      white-space: nowrap;
    }

    .qnav-chip:hover {
      transform: translateY(-1px);
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.12);
    }

    .qnav-chip.sev-danger { background-color: var(--t-danger-badge-bg); color: var(--t-danger-badge-fg); border-color: var(--t-danger-border); }
    .qnav-chip.sev-orange { background-color: var(--t-orange-badge-bg); color: var(--t-orange-badge-fg); border-color: var(--t-orange-border); }
    .qnav-chip.sev-warn   { background-color: var(--t-warn-badge-bg); color: var(--t-warn-badge-fg); border-color: var(--t-warn-border); }
    .qnav-chip.sev-ok     { background-color: var(--t-ok-badge-bg); color: var(--t-ok-badge-fg); border-color: var(--t-ok-border); }

    .qnav-jump-btn {
      border: 1px solid #cbd5e1;
      background-color: #f8fafc;
      color: var(--navy);
      font-size: 11px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 7px;
      cursor: pointer;
      white-space: nowrap;
    }

    .qnav-jump-btn:hover {
      background-color: #e2e8f0;
    }

    /* カード共通 */
    .card {
      background-color: var(--bg-card);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow-sm);
      overflow: hidden;
    }

    .card-header {
      background-color: var(--bg-sub);
      border-bottom: 1px solid var(--border-light);
      padding: 11px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .card-title-group {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
    }

    .step-badge {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background-color: var(--navy);
      color: #ffffff;
      font-size: 12px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .card-title {
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text-main);
    }

    .card-body {
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    /* 期間切替 */
    .period-switcher {
      display: inline-flex;
      background-color: #e2e8f0;
      padding: 3px;
      border-radius: 9px;
      gap: 3px;
      flex-wrap: wrap;
    }

    .btn-period {
      border: none;
      background: transparent;
      color: var(--text-sub);
      font-size: 12px;
      font-weight: 800;
      padding: 5px 12px;
      border-radius: 7px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s;
    }

    .btn-period.active {
      background-color: var(--navy);
      color: #ffffff;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.2);
    }

    /* =========================================================================
       重要度連動 リアルタイム・ハイライト枠（入力7ブロック共通クラス）
       ========================================================================= */
    .hl-box {
      border: 1px solid var(--border-light);
      border-left: 3.5px solid var(--border-mid);
      border-radius: var(--radius-md);
      background-color: var(--bg-sub);
      transition: border-color 0.18s, background-color 0.18s;
    }

    .hl-box.hl-ok {
      border-color: var(--t-ok-border);
      border-left-color: var(--t-ok-left);
      background-color: var(--t-ok-bg);
    }

    .hl-box.hl-warn {
      border-color: var(--t-warn-border);
      border-left-color: var(--t-warn-left);
      background-color: var(--t-warn-bg);
    }

    .hl-box.hl-orange {
      border-color: var(--t-orange-border);
      border-left-color: var(--t-orange-left);
      background-color: var(--t-orange-bg);
    }

    .hl-box.hl-danger {
      border-color: var(--t-danger-border);
      border-left-color: var(--t-danger-left);
      background-color: var(--t-danger-bg);
    }

    .status-chip {
      font-size: 10px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 999px;
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 3px;
    }

    .chip-ok     { background-color: var(--t-ok-badge-bg); color: var(--t-ok-badge-fg); }
    .chip-warn   { background-color: var(--t-warn-badge-bg); color: var(--t-warn-badge-fg); }
    .chip-orange { background-color: var(--t-orange-badge-bg); color: var(--t-orange-badge-fg); }
    .chip-danger { background-color: var(--t-danger-badge-bg); color: var(--t-danger-badge-fg); }
    .chip-neutral { background-color: #e2e8f0; color: #475569; }

    /* 採血3ブロック構成（①Na, ②K, ③腎機能・窒素代謝） */
    .labs-top-grid {
      display: grid;
      grid-template-columns: 1fr 1fr 1.8fr;
      gap: 10px;
    }

    @media (max-width: 960px) {
      .labs-top-grid {
        grid-template-columns: 1fr 1fr;
      }
      .labs-top-grid > .renal-block {
        grid-column: 1 / -1;
      }
    }

    @media (max-width: 600px) {
      .labs-top-grid {
        grid-template-columns: 1fr;
      }
    }

    .input-block {
      padding: 11px 12px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
      min-width: 0;
    }

    .block-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .block-title {
      font-size: 12px;
      font-weight: 800;
      color: var(--text-main);
      white-space: nowrap;
    }

    .lab-pair {
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
      align-items: center;
      gap: 6px;
    }

    .renal-subgrid {
      display: grid;
      grid-template-columns: 1.5fr 1fr 1fr;
      gap: 8px;
      align-items: end;
    }

    @media (max-width: 540px) {
      .renal-subgrid {
        grid-template-columns: 1fr;
      }
    }

    .lab-sub-lbl {
      font-size: 10px;
      font-weight: 700;
      color: var(--text-muted);
      display: block;
      margin-bottom: 2px;
      white-space: nowrap;
    }

    .input-lab {
      width: 100%;
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 7px;
      padding: 5px 6px;
      text-align: center;
      outline: none;
    }

    .input-lab:focus,
    .input-md:focus,
    .select-md:focus,
    .vol-spinner:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
    }

    .arrow-sep {
      font-size: 12px;
      font-weight: 800;
      color: var(--text-muted);
      padding-top: 14px;
    }

    .mini-meta {
      font-size: 11px;
      color: var(--text-sub);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    /* 詳細キャリブレーション（ブロック④：常時展開） */
    .calib-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 860px) {
      .calib-grid-3 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
    }

    @media (max-width: 540px) {
      .calib-grid-3 {
        grid-template-columns: 1fr;
      }
    }

    .calib-item {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 8px;
      padding: 9px 10px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 6px;
      min-width: 0;
    }

    .field-label {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-sub);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .field-label span:first-child {
      white-space: nowrap;
    }

    .num-row {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .input-md,
    .select-md {
      width: 100%;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-sm);
      padding: 6px 8px;
      outline: none;
    }

    .unit-text {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      white-space: nowrap;
    }

    .btn-sync-sm {
      border: 1px solid #99f6e4;
      background-color: #f0fdfa;
      color: #0f766e;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 5px;
      cursor: pointer;
      white-space: nowrap;
    }

    .btn-sync-sm:hover {
      background-color: #0f766e;
      color: #ffffff;
    }

    .pill-info {
      font-size: 11px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 6px;
      background-color: #e0f2fe;
      color: #0369a1;
      white-space: nowrap;
    }

    .pill-info.warn { background-color: #fef3c7; color: #92400e; }
    .pill-info.neutral { background-color: #e2e8f0; color: #334155; }

    /* スピナー */
    input[type="number"].vol-spinner {
      width: 106px;
      font-size: 14.5px;
      font-weight: 800;
      text-align: right;
      color: var(--text-main);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 8px;
      padding: 5px 8px;
      outline: none;
      flex-shrink: 0;
    }

    /* 補液スロット（ブロック⑤） */
    .slots-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .slot-card {
      border: 1px solid var(--border-mid);
      border-radius: 9px;
      background-color: #ffffff;
      overflow: hidden;
    }

    .slot-top {
      padding: 9px 12px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .slot-num {
      width: 22px;
      height: 22px;
      border-radius: 6px;
      background-color: var(--navy);
      color: #ffffff;
      font-size: 11px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .slot-select-wrap {
      flex: 1 1 250px;
      min-width: 210px;
    }

    .slot-select {
      width: 100%;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--text-main);
      background-color: var(--bg-sub);
      border: 1px solid var(--border-mid);
      border-radius: 8px;
      padding: 6px 9px;
      outline: none;
    }

    .slot-vol-group {
      display: flex;
      align-items: center;
      gap: 7px;
      margin-left: auto;
      flex-wrap: wrap;
    }

    .total-pill {
      font-size: 11px;
      font-weight: 800;
      background-color: #f0fdfa;
      color: #0f766e;
      border: 1px solid #99f6e4;
      padding: 3px 8px;
      border-radius: 6px;
      white-space: nowrap;
    }

    .btn-remove {
      width: 28px;
      height: 28px;
      border-radius: 7px;
      border: 1px solid var(--border-light);
      background-color: #ffffff;
      color: #94a3b8;
      font-size: 15px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }

    .btn-remove:hover {
      background-color: #fee2e2;
      border-color: #fecaca;
      color: #dc2626;
    }

    .slot-bottom {
      background-color: var(--bg-sub);
      border-top: 1px solid var(--border-light);
      padding: 5px 12px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 11px;
      color: var(--text-sub);
    }

    .btn-add-slot {
      border: 1.5px dashed var(--border-mid);
      background-color: #ffffff;
      color: var(--text-sub);
      font-size: 11.5px;
      font-weight: 800;
      padding: 7px 12px;
      border-radius: 8px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .btn-add-slot:hover {
      border-color: var(--primary);
      color: var(--primary-dark);
      background-color: #f0fdfa;
    }

    /* 食事・飲水（ブロック⑥）＆ 尿量（ブロック⑦） */
    .io-bottom-grid {
      display: grid;
      grid-template-columns: 1.75fr 1fr;
      gap: 12px;
    }

    @media (max-width: 820px) {
      .io-bottom-grid {
        grid-template-columns: 1fr;
      }
    }

    .diet-drink-inner {
      display: grid;
      grid-template-columns: 1.2fr 1fr;
      gap: 10px;
    }

    @media (max-width: 580px) {
      .diet-drink-inner {
        grid-template-columns: 1fr;
      }
    }

    .sub-white-box {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 8px;
      padding: 10px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 7px;
    }

    /* =========================================================================
       結果エリア：STEP 1 / STEP 2 / KPI / 要因分解 / 尿細管 / STEP 3
       ========================================================================= */
    .step-section-label {
      font-size: 12.5px;
      font-weight: 800;
      color: var(--navy);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 8px;
    }

    .triage-grid-2 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }

    @media (max-width: 760px) {
      .triage-grid-2 {
        grid-template-columns: 1fr;
      }
    }

    .triage-card {
      border-radius: var(--radius-md);
      padding: 13px 15px;
      display: flex;
      flex-direction: column;
      gap: 7px;
      border-width: 1px;
      border-style: solid;
      border-left-width: 4px;
    }

    .triage-card.level-ok     { border-color: var(--t-ok-border); border-left-color: var(--t-ok-left); background-color: var(--t-ok-bg); }
    .triage-card.level-warn   { border-color: var(--t-warn-border); border-left-color: var(--t-warn-left); background-color: var(--t-warn-bg); }
    .triage-card.level-orange { border-color: var(--t-orange-border); border-left-color: var(--t-orange-left); background-color: var(--t-orange-bg); }
    .triage-card.level-danger { border-color: var(--t-danger-border); border-left-color: var(--t-danger-left); background-color: var(--t-danger-bg); }

    .triage-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .triage-domain {
      font-size: 11.5px;
      font-weight: 800;
      color: var(--text-sub);
    }

    .triage-badge {
      font-size: 11px;
      font-weight: 800;
      padding: 3px 9px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .triage-card.level-ok .triage-badge     { background-color: var(--t-ok-badge-bg); color: var(--t-ok-badge-fg); }
    .triage-card.level-warn .triage-badge   { background-color: var(--t-warn-badge-bg); color: var(--t-warn-badge-fg); }
    .triage-card.level-orange .triage-badge { background-color: var(--t-orange-badge-bg); color: var(--t-orange-badge-fg); }
    .triage-card.level-danger .triage-badge { background-color: var(--t-danger-badge-bg); color: var(--t-danger-badge-fg); }

    .triage-metrics {
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      gap: 8px;
    }

    .triage-main-val {
      font-size: 18px;
      font-weight: 800;
      color: var(--text-main);
    }

    .triage-sub-val {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-sub);
    }

    .triage-phase-tag {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      background-color: rgba(255, 255, 255, 0.85);
      border: 1px solid var(--border-light);
      padding: 2px 8px;
      border-radius: 6px;
      width: fit-content;
    }

    .triage-summary {
      font-size: 12px;
      color: var(--text-main);
      line-height: 1.55;
    }

    /* STEP 2 問題点リスト */
    .issues-stack {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .issue-ok-banner {
      background-color: var(--t-ok-bg);
      border: 1px solid var(--t-ok-border);
      border-left: 4px solid var(--t-ok-left);
      border-radius: var(--radius-md);
      padding: 12px 14px;
      font-size: 12.5px;
      font-weight: 700;
      color: #166534;
    }

    .issue-card {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-left-width: 4px;
      border-radius: 9px;
      padding: 11px 14px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .issue-card.sev-danger { border-color: var(--t-danger-border); border-left-color: var(--t-danger-left); background-color: var(--t-danger-bg); }
    .issue-card.sev-orange { border-color: var(--t-orange-border); border-left-color: var(--t-orange-left); background-color: var(--t-orange-bg); }
    .issue-card.sev-warn   { border-color: var(--t-warn-border); border-left-color: var(--t-warn-left); background-color: var(--t-warn-bg); }

    .issue-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .issue-title {
      font-size: 12.5px;
      font-weight: 800;
      color: var(--text-main);
    }

    .issue-radar-tag {
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 5px;
      background-color: #f1f5f9;
      color: #475569;
      white-space: nowrap;
    }

    .issue-body {
      font-size: 12px;
      color: var(--text-sub);
      line-height: 1.55;
    }

    .issue-body strong {
      color: var(--text-main);
    }

    .clip-subgrid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
      margin-top: 4px;
    }

    @media (max-width: 780px) {
      .clip-subgrid {
        grid-template-columns: 1fr;
      }
    }

    .clip-check-box {
      background-color: #ffffff;
      border: 1px solid #fde68a;
      border-radius: 7px;
      padding: 8px 10px;
      font-size: 11px;
      color: var(--text-sub);
      line-height: 1.45;
    }

    .clip-check-box strong {
      display: block;
      color: #92400e;
      margin-bottom: 2px;
      font-size: 11.5px;
    }

    .sensitivity-bar {
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 7px;
      padding: 7px 10px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 11.5px;
    }

    /* 3列KPIダッシュボード */
    .kpi-grid-3col {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
    }

    @media (max-width: 680px) {
      .kpi-grid-3col {
        grid-template-columns: 1fr;
      }
    }

    .kpi-card {
      background-color: var(--bg-dark);
      color: #ffffff;
      border-radius: var(--radius-md);
      padding: 14px 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
      border-top: 3px solid #14b8a6;
    }

    .kpi-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 11.5px;
      font-weight: 700;
      color: #94a3b8;
    }

    .kpi-main-row {
      display: flex;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 3px;
    }

    .kpi-val {
      font-size: 23px;
      font-weight: 800;
      line-height: 1.15;
      white-space: nowrap;
    }

    .kpi-val.sky { color: #38bdf8; }
    .kpi-val.emerald { color: #34d399; }
    .kpi-val.amber { color: #fbbf24; }
    .kpi-val.rose { color: #fda4af; }

    .kpi-unit {
      font-size: 11.5px;
      font-weight: 700;
      color: #cbd5e1;
      white-space: nowrap;
    }

    .kpi-footer {
      border-top: 1px solid #1e293b;
      padding-top: 8px;
      display: flex;
      flex-direction: column;
      gap: 5px;
      font-size: 11px;
    }

    .kpi-line {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      color: #cbd5e1;
    }

    .kpi-line span:first-child { color: #94a3b8; }
    .kpi-line strong { color: #ffffff; text-align: right; }

    .io-pill-box {
      background-color: #1e293b;
      border-radius: 6px;
      padding: 5px 8px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
      font-size: 10.5px;
      color: #e2e8f0;
    }

    /* 要因分解バー */
    .decomp-panel {
      background-color: var(--bg-sub);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 13px 15px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .decomp-header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .decomp-title {
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
    }

    .decomp-eq {
      font-size: 11.5px;
      font-weight: 800;
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      padding: 4px 10px;
      border-radius: 7px;
    }

    .decomp-grid-2 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }

    @media (max-width: 720px) {
      .decomp-grid-2 {
        grid-template-columns: 1fr;
      }
    }

    .factor-card {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 9px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .factor-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 12px;
      font-weight: 800;
    }

    .bar-track {
      width: 100%;
      height: 9px;
      border-radius: 999px;
      background-color: #e2e8f0;
      overflow: hidden;
    }

    .bar-fill-water { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #0284c7, #38bdf8); }
    .bar-fill-cation { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #be123c, #fb7185); }

    .factor-desc {
      font-size: 11.5px;
      color: var(--text-sub);
      line-height: 1.45;
    }

    /* 予測尿細管指標 4列 */
    .tubular-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 920px) {
      .tubular-grid-4 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
    }

    @media (max-width: 520px) {
      .tubular-grid-4 {
        grid-template-columns: 1fr;
      }
    }

    .tubular-card {
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-md);
      padding: 11px 12px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 6px;
    }

    .tubular-kicker {
      font-size: 11px;
      font-weight: 800;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .tubular-val {
      font-size: 20px;
      font-weight: 800;
      color: var(--text-main);
    }

    .tbadge {
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 5px;
      display: inline-block;
      width: fit-content;
    }

    .tb-blue   { background-color: #e0f2fe; color: #0369a1; }
    .tb-red    { background-color: #fee2e2; color: #991b1b; }
    .tb-amber  { background-color: #fef3c7; color: #92400e; }
    .tb-green  { background-color: #dcfce7; color: #166534; }
    .tb-gray   { background-color: #f1f5f9; color: #475569; }

    .tubular-note {
      font-size: 11px;
      color: var(--text-sub);
      line-height: 1.4;
    }

    /* STEP 3 レポート */
    .ai-shell {
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-lg);
      background-color: #ffffff;
      overflow: hidden;
    }

    .ai-banner {
      background: linear-gradient(90deg, #0f172a 0%, #1e3a5f 60%, #0f766e 100%);
      color: #ffffff;
      padding: 11px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .ai-banner-title {
      font-size: 13.5px;
      font-weight: 800;
    }

    .ai-mode-pill {
      background-color: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.35);
      font-size: 11px;
      font-weight: 800;
      padding: 3px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .ai-stack {
      padding: 15px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .ai-sec {
      background-color: var(--bg-sub);
      border: 1px solid var(--border-light);
      border-left: 4px solid var(--navy);
      border-radius: var(--radius-md);
      padding: 13px 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .ai-sec.sec-next { border-left-color: #d97706; background-color: #fffdf7; }
    .ai-sec.sec-sg   { border-left-color: #0f766e; background-color: #f7fcfa; }

    .ai-sec-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
    }

    .ai-prose {
      font-size: 12.5px;
      color: var(--text-main);
      line-height: 1.65;
    }

    .ai-prose strong { color: #0f172a; }

    .phase-box {
      background-color: #ffffff;
      border: 1px solid #bbf7d0;
      border-radius: 9px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      gap: 7px;
    }

    .phase-tags-row {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .diff-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 9px;
    }

    .diff-card {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 9px;
      padding: 10px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 6px;
    }

    .diff-card.top-match {
      border: 2px solid var(--primary);
      background-color: #f0fdfa;
    }

    .diff-top-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
    }

    .diff-badge {
      font-size: 10px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 999px;
      background-color: #e2e8f0;
      color: var(--text-sub);
    }

    .diff-card.top-match .diff-badge {
      background-color: var(--primary);
      color: #ffffff;
    }

    .diff-score {
      font-size: 11.5px;
      font-weight: 800;
      color: var(--primary-dark);
    }

    .diff-name {
      font-size: 12.5px;
      font-weight: 800;
      color: var(--text-main);
    }

    .score-bar-bg {
      width: 100%;
      height: 5px;
      border-radius: 999px;
      background-color: #e2e8f0;
      overflow: hidden;
    }

    .score-bar-fill {
      height: 100%;
      border-radius: 999px;
      background-color: #94a3b8;
    }

    .diff-card.top-match .score-bar-fill {
      background-color: var(--primary);
    }

    .diff-reason {
      font-size: 11px;
      color: var(--text-sub);
      line-height: 1.45;
    }

    .sec2-grid-4 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 760px) {
      .sec2-grid-4 {
        grid-template-columns: 1fr;
      }
    }

    .sec2-block {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 9px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .sec2-block.urgent {
      border: 1.5px solid #fca5a5;
      background-color: #fef8f8;
    }

    .sec2-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 12px;
      font-weight: 800;
      color: var(--text-main);
    }

    .sec2-body {
      font-size: 12px;
      color: var(--text-main);
      line-height: 1.6;
    }

    .sg-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 820px) {
      .sg-grid-3 {
        grid-template-columns: 1fr;
      }
    }

    .sg-card {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 9px;
      padding: 11px 12px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .sg-card.low  { border-top: 3px solid #dc2626; }
    .sg-card.mid  { border-top: 3px solid #059669; }
    .sg-card.high { border-top: 3px solid #d97706; }

    /* コピーボタン＆トースト */
    .btn-copy {
      background-color: var(--navy);
      color: #ffffff;
      border: none;
      font-size: 12px;
      font-weight: 800;
      padding: 8px 14px;
      border-radius: 9px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
      transition: background-color 0.15s;
    }

    .btn-copy:hover {
      background-color: var(--primary);
    }

    .toast {
      position: fixed;
      bottom: 20px;
      right: 20px;
      background-color: var(--bg-dark);
      color: #ffffff;
      border: 1px solid #14b8a6;
      padding: 10px 16px;
      border-radius: 9px;
      font-size: 12px;
      font-weight: 800;
      box-shadow: 0 8px 20px rgba(15, 23, 42, 0.3);
      z-index: 60;
      display: none;
    }

    .toast.show {
      display: block;
    }

    /* 併用利尿薬 1行チェックボックスUI */
    .diuretic-pills {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .diuretic-pill {
      display: inline-flex;
      align-items: center;
      cursor: pointer;
      user-select: none;
    }

    .diuretic-pill input[type="checkbox"] {
      position: absolute;
      opacity: 0;
      width: 0;
      height: 0;
    }

    .diuretic-pill span {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 12px;
      font-weight: 700;
      color: var(--text-sub);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 8px;
      padding: 6px 11px;
      transition: all 0.15s;
    }

    .diuretic-pill span::before {
      content: "☐";
      font-size: 13px;
      line-height: 1;
      color: #94a3b8;
    }

    .diuretic-pill input[type="checkbox"]:checked + span {
      background-color: #fef3c7;
      border-color: #d97706;
      color: #92400e;
      box-shadow: 0 0 0 2px rgba(217, 119, 6, 0.15);
    }

    .diuretic-pill input[type="checkbox"]:checked + span::before {
      content: "☑";
      color: #d97706;
    }

    /* STEPデフォルト折りたたみアコーディオン */
    .step-accordion {
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-md);
      background-color: #ffffff;
      overflow: hidden;
    }

    .step-summary {
      list-style: none;
      cursor: pointer;
      padding: 10px 14px;
      background-color: var(--bg-sub);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      user-select: none;
      transition: background-color 0.15s;
    }

    .step-summary::-webkit-details-marker {
      display: none;
    }

    .step-summary:hover {
      background-color: #f1f5f9;
    }

    .step-summary-left {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      font-weight: 800;
      color: var(--navy);
    }

    .step-chevron {
      display: inline-block;
      font-size: 11px;
      color: var(--text-muted);
      transition: transform 0.18s ease;
    }

    .step-accordion[open] > .step-summary {
      border-bottom: 1px solid var(--border-light);
    }

    .step-accordion[open] > .step-summary .step-chevron {
      transform: rotate(90deg);
    }

    .summary-badges {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 5px;
    }

    .step-accordion-body {
      padding: 12px 14px;
    }

    .btn-toggle-all {
      border: 1px solid var(--border-mid);
      background-color: #ffffff;
      color: var(--navy);
      font-size: 11.5px;
      font-weight: 800;
      padding: 7px 11px;
      border-radius: 8px;
      cursor: pointer;
      white-space: nowrap;
    }

    .btn-toggle-all:hover {
      background-color: #e2e8f0;
    }

    /* 拮抗アラート（スコア差30%以内）＆ 中枢性副腎不全ゲート */
    .tie-alert-box {
      background-color: #fffbeb;
      border: 1.5px solid #f59e0b;
      border-left: 4px solid #d97706;
      border-radius: 9px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .tie-alert-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 800;
      color: #92400e;
    }

    .central-ai-box {
      background-color: #f5f3ff;
      border: 1.5px solid #c4b5fd;
      border-left: 4px solid #7c3aed;
      border-radius: 9px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .central-ai-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 800;
      color: #5b21b6;
    }

    .tbadge.tb-purple {
      background-color: #ede9fe;
      color: #5b21b6;
    }

    /* 水分収支(ΔV) 算出方法：左右2択カード ＆ 未選択グレーアウト */
    .dv-mode-section-lbl {
      font-size: 11.5px;
      font-weight: 800;
      color: var(--navy);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      margin-top: 2px;
    }

    .dv-mode-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 760px) {
      .dv-mode-grid {
        grid-template-columns: 1fr;
      }
    }

    .dv-option-card {
      background-color: #ffffff;
      border: 2px solid var(--border-mid);
      border-radius: 10px;
      padding: 11px 12px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 9px;
      cursor: pointer;
      transition: all 0.18s ease;
      position: relative;
    }

    .dv-option-card.dv-active {
      border-color: var(--primary);
      background-color: #f0fdfa;
      box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
      opacity: 1;
      filter: none;
    }

    .dv-option-card.dv-inactive {
      border-color: #cbd5e1;
      border-style: dashed;
      background-color: #f1f5f9;
      opacity: 0.52;
      filter: grayscale(85%);
    }

    .dv-option-card.dv-inactive:hover {
      opacity: 0.78;
      filter: grayscale(35%);
      border-color: #94a3b8;
    }

    .dv-option-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      padding-bottom: 6px;
      border-bottom: 1px solid var(--border-light);
    }

    .dv-radio-label {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 12.5px;
      font-weight: 800;
      color: var(--text-main);
      cursor: pointer;
    }

    .dv-radio-label input[type="radio"] {
      accent-color: var(--primary);
      width: 15px;
      height: 15px;
      cursor: pointer;
    }

    .dv-state-badge {
      font-size: 10px;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .dv-option-card.dv-active .dv-state-badge {
      background-color: #0f766e;
      color: #ffffff;
    }

    .dv-option-card.dv-inactive .dv-state-badge {
      background-color: #cbd5e1;
      color: #475569;
    }

    .dv-io-inputs-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }

    @media (max-width: 480px) {
      .dv-io-inputs-grid {
        grid-template-columns: 1fr;
      }
    }

    .dv-mini-box {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 8px;
      padding: 7px 9px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .dv-preview-bar {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-sub);
      background-color: rgba(255, 255, 255, 0.85);
      border: 1px solid var(--border-light);
      border-radius: 7px;
      padding: 5px 9px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .dv-option-card.dv-active .dv-preview-bar {
      border-color: #99f6e4;
      color: #115e59;
    }

    .mode-role-note {
      font-size: 10.5px;
      font-weight: 700;
      padding: 4px 8px;
      border-radius: 6px;
      background-color: #f1f5f9;
      color: #475569;
      line-height: 1.4;
    }

    .mode-role-note.active-link {
      background-color: #e0f2fe;
      color: #0369a1;
    }

    .btn-switch-dv {
      border: 1px solid #0f766e;
      background-color: #f0fdfa;
      color: #0f766e;
      font-size: 11px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s;
    }

    .btn-switch-dv:hover {
      background-color: #0f766e;
      color: #ffffff;
    }

    /* 共通非腎性ロス 2列グリッド ＆ 予測尿量ロック表示 */
    .calib-grid-2 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    @media (max-width: 540px) {
      .calib-grid-2 {
        grid-template-columns: 1fr;
      }
    }

    input[type="number"].vol-spinner.is-predicted {
      background-color: #f0fdfa;
      border-color: #5eead4;
      color: #0f766e;
      cursor: not-allowed;
    }

    input[type="number"].vol-spinner.is-predicted-err {
      background-color: #fef2f2;
      border-color: #fca5a5;
      color: #b91c1c;
      cursor: not-allowed;
    }

    .urine-predicted-alert {
      font-size: 11px;
      font-weight: 700;
      padding: 6px 8px;
      border-radius: 7px;
      background-color: #fef2f2;
      border: 1px solid #fecaca;
      color: #991b1b;
      line-height: 1.45;
      display: none;
    }

    .urine-predicted-alert.show {
      display: block;
    }

    .urine-mode-switch-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    /* 急性/慢性高Na安全注記ボックス ＆ 3位射程圏内ノート */
    .acute-note-box {
      background-color: #f0f9ff;
      border: 1px solid #bae6fd;
      border-left: 4px solid #0284c7;
      border-radius: 9px;
      padding: 10px 13px;
      font-size: 12px;
      color: #0c4a6e;
      line-height: 1.55;
    }

    .acute-note-box strong {
      color: #075985;
    }

    .tie-third-note {
      margin-top: 4px;
      padding-top: 6px;
      border-top: 1px dashed #fcd34d;
      font-size: 11.5px;
      color: #78350f;
      line-height: 1.5;
    }

    /* =========================================================================
       入力欄レイアウトシフト（ブレ）完全防止
       ========================================================================= */
    .labs-top-grid .input-block {
      justify-content: flex-start;
    }

    .labs-top-grid .block-head {
      flex-direction: column;
      align-items: flex-start;
      justify-content: flex-start;
      flex-wrap: nowrap;
      gap: 5px;
      min-height: 46px;
    }

    .labs-top-grid .status-chip,
    .io-bottom-grid .status-chip,
    #block-iv .status-chip,
    #block-diuretic .status-chip {
      max-width: 100%;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .labs-top-grid .mini-meta {
      flex-wrap: nowrap;
      overflow: hidden;
      min-height: 18px;
      margin-top: auto;
    }

    .labs-top-grid .mini-meta span {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    #block-calib .block-head {
      flex-direction: column;
      align-items: flex-start;
      justify-content: flex-start;
      flex-wrap: nowrap;
      gap: 6px;
      min-height: 58px;
    }

    .calib-pills-row {
      display: flex;
      flex-wrap: nowrap;
      align-items: center;
      gap: 6px;
      width: 100%;
      height: 24px;
      overflow-x: auto;
      overflow-y: hidden;
      scrollbar-width: none;
      -ms-overflow-style: none;
    }

    .calib-pills-row::-webkit-scrollbar {
      display: none;
    }

    /* 急速低下・脳浮腫警戒バナー ＆ 高Na→低Na転落時の補助鑑別枠 */
    .rapid-drop-box {
      background-color: #fef2f2;
      border: 1.5px solid #f87171;
      border-left: 4px solid #dc2626;
      border-radius: 9px;
      padding: 10px 13px;
      font-size: 12px;
      color: #7f1d1d;
      line-height: 1.55;
    }

    .rapid-drop-box strong {
      color: #991b1b;
    }

    .sub-hypo-panel {
      background-color: #ffffff;
      border: 1.5px dashed #0f766e;
      border-radius: 10px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .sub-hypo-head {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 12px;
      font-weight: 800;
      color: #115e59;
    }

    #block-iv .block-head,
    #block-diet .block-head,
    #block-urine .block-head,
    #block-diuretic .block-head {
      flex-wrap: nowrap;
      min-height: 26px;
    }

    #block-iv .block-title,
    #block-diet .block-title,
    #block-urine .block-title,
    #block-diuretic .block-title {
      overflow: hidden;
      text-overflow: ellipsis;
      min-width: 0;
    }

    .dv-option-head {
      flex-wrap: nowrap;
      min-height: 30px;
    }

    .dv-preview-bar {
      min-height: 30px;
    }

    .input-lab,
    .input-md,
    .vol-spinner {
      font-variant-numeric: tabular-nums;
    }

    /* =========================================================================
       STEP 2 折りたたみ時の重要問題点 強調・発光アラート演出
       ========================================================================= */
    @keyframes step2GlowDanger {
      0%, 100% {
        box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.35);
      }
      50% {
        box-shadow: 0 0 0 6px rgba(220, 38, 38, 0.14);
      }
    }

    @keyframes step2GlowOrange {
      0%, 100% {
        box-shadow: 0 0 0 0 rgba(234, 88, 12, 0.32);
      }
      50% {
        box-shadow: 0 0 0 6px rgba(234, 88, 12, 0.13);
      }
    }

    @keyframes step2GlowWarn {
      0%, 100% {
        box-shadow: 0 0 0 0 rgba(217, 119, 6, 0.28);
      }
      50% {
        box-shadow: 0 0 0 5px rgba(217, 119, 6, 0.10);
      }
    }

    .step-accordion.alert-danger {
      border: 1.5px solid #ef4444;
      border-left: 4.5px solid #dc2626;
    }

    .step-accordion.alert-danger > .step-summary {
      background: linear-gradient(90deg, #fef2f2 0%, #fff5f5 100%);
    }

    .step-accordion.alert-danger:not([open]) {
      animation: step2GlowDanger 2.1s infinite ease-in-out;
    }

    .step-accordion.alert-orange {
      border: 1.5px solid #f97316;
      border-left: 4.5px solid #ea580c;
    }

    .step-accordion.alert-orange > .step-summary {
      background: linear-gradient(90deg, #fff7ed 0%, #fffaf5 100%);
    }

    .step-accordion.alert-orange:not([open]) {
      animation: step2GlowOrange 2.3s infinite ease-in-out;
    }

    .step-accordion.alert-warn {
      border: 1.5px solid #f59e0b;
      border-left: 4.5px solid #d97706;
    }

    .step-accordion.alert-warn > .step-summary {
      background: linear-gradient(90deg, #fffbeb 0%, #fffdf6 100%);
    }

    .step-accordion.alert-warn:not([open]) {
      animation: step2GlowWarn 2.6s infinite ease-in-out;
    }

    .step2-cta-pill {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 10.5px;
      font-weight: 800;
      padding: 3px 9px;
      border-radius: 999px;
      white-space: nowrap;
      letter-spacing: 0.01em;
    }

    .step2-cta-pill.cta-danger {
      background-color: #dc2626;
      color: #ffffff;
    }

    .step2-cta-pill.cta-orange {
      background-color: #ea580c;
      color: #ffffff;
    }

    .step2-cta-pill.cta-warn {
      background-color: #d97706;
      color: #ffffff;
    }

    .step-accordion[open] .step2-cta-pill {
      opacity: 0.72;
    }

    .btn-toggle-all.has-hidden-alert {
      border-color: #ea580c;
      background-color: #fff7ed;
      color: #9a3412;
      animation: step2GlowOrange 2.3s infinite ease-in-out;
    }

    .btn-toggle-all.has-hidden-danger {
      border-color: #dc2626;
      background-color: #fef2f2;
      color: #991b1b;
      animation: step2GlowDanger 2.1s infinite ease-in-out;
    }

    /* =========================================================================
       スマホ右側見切れ完全防止 ＆ 体重隣接ペア（基準日TBW常時アクティブ）
       ========================================================================= */
    html,
    body {
      max-width: 100%;
      overflow-x: hidden;
    }

    .container,
    .card,
    .card-body,
    .hl-box,
    .input-block,
    .calib-item,
    .dv-mode-grid,
    .dv-option-card,
    .dv-mini-box,
    .sub-white-box,
    .slot-card,
    .slot-top,
    .slot-vol-group,
    .ai-sec,
    .sec2-block,
    .diff-card,
    .triage-card,
    .issue-card {
      min-width: 0;
      max-width: 100%;
    }

    /* 長い見出し・ラベルがスマホで横幅を押し広げないよう折り返しを許可 */
    .block-title {
      white-space: normal;
      overflow-wrap: anywhere;
      line-height: 1.35;
    }

    .field-label {
      flex-wrap: wrap;
      row-gap: 3px;
    }

    .field-label span:first-child {
      white-space: normal;
      overflow-wrap: anywhere;
    }

    .field-sub-hint {
      font-size: 10px;
      color: var(--text-muted);
      font-weight: 700;
      white-space: nowrap;
    }

    .num-row {
      min-width: 0;
      max-width: 100%;
    }

    .num-row .input-md,
    .num-row .vol-spinner {
      min-width: 0;
    }

    .dv-option-head {
      flex-wrap: wrap;
      row-gap: 5px;
      min-height: 0;
    }

    .dv-radio-label {
      min-width: 0;
      flex: 1 1 160px;
      line-height: 1.3;
    }

    .dv-radio-label span {
      white-space: normal;
      overflow-wrap: anywhere;
    }

    .dv-preview-bar {
      min-height: 0;
      row-gap: 3px;
    }

    .dv-preview-bar span {
      max-width: 100%;
      overflow-wrap: anywhere;
    }

    /* 体重隣接ペア（基準日体重はIn/Outモード中もTBW共通基準としてくっきり維持） */
    .weight-pair-actions {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      flex-shrink: 0;
    }

    .base-always-tag {
      font-style: normal;
      font-size: 9px;
      font-weight: 800;
      color: #0f766e;
      background-color: #ccfbf1;
      padding: 1px 4px;
      border-radius: 4px;
      margin-left: 2px;
    }

    .weight-lab-pair {
      gap: 6px;
    }

    /* 左カード（体重）が未選択のときはカード全体のopacityを落とさず、本日体重側・ヘッダー・プレビューのみグレーアウト */
    #dv-card-weight.dv-inactive {
      opacity: 1;
      filter: none;
      background-color: #f8fafc;
      border-color: #cbd5e1;
      border-style: dashed;
    }

    #dv-card-weight.dv-inactive .dv-dim-target {
      opacity: 0.45;
      filter: grayscale(85%);
      transition: opacity 0.18s ease, filter 0.18s ease;
    }

    #dv-card-weight.dv-inactive:hover .dv-dim-target {
      opacity: 0.75;
      filter: grayscale(35%);
    }

    #dv-card-weight.dv-inactive .weight-base-cell {
      opacity: 1;
      filter: none;
    }

    #dv-card-weight.dv-inactive .weight-base-cell .input-lab {
      border-color: #0f766e;
      background-color: #ffffff;
    }

    /* モバイル幅（Streamlitスマホiframe内の約300〜420px含む）専用最適化 */
    @media (max-width: 640px) {
      .app-header {
        padding: 10px 10px;
      }

      .brand-title {
        font-size: 14px;
      }

      .btn-preset {
        white-space: normal;
        text-align: left;
        font-size: 11px;
        line-height: 1.3;
      }

      .container {
        margin-top: 10px;
        padding: 0 6px;
        gap: 10px;
      }

      .card-header {
        padding: 9px 10px;
      }

      .card-title {
        font-size: 13.5px;
      }

      .card-body {
        padding: 10px 9px;
        gap: 10px;
      }

      .input-block {
        padding: 9px 9px;
      }

      .dv-option-card {
        padding: 9px 9px;
      }

      .dv-mini-box,
      .calib-item,
      .sub-white-box {
        padding: 8px 8px;
      }

      .slot-top {
        padding: 8px 9px;
      }

      .slot-select-wrap {
        flex: 1 1 100%;
        min-width: 0;
      }

      .slot-vol-group {
        margin-left: 0;
        width: 100%;
        justify-content: space-between;
      }

      input[type="number"].vol-spinner {
        width: 92px;
        font-size: 13.5px;
      }

      #block-iv .block-head,
      #block-diet .block-head,
      #block-urine .block-head,
      #block-diuretic .block-head {
        flex-wrap: wrap;
        min-height: 0;
      }

      .btn-copy {
        white-space: normal;
        text-align: center;
        font-size: 11.5px;
        padding: 7px 10px;
      }

      .step-summary {
        padding: 9px 10px;
      }

      .step-accordion-body {
        padding: 10px 9px;
      }

      .ai-stack {
        padding: 10px 9px;
      }

      .ai-sec {
        padding: 10px 10px;
      }

      .ai-mode-pill {
        white-space: normal;
        border-radius: 8px;
      }

      .diff-grid {
        grid-template-columns: 1fr;
      }
    }

    /* =========================================================================
       症例リセットボタン ＆ 必須未入力項目の強い発光強調（レイアウトシフトゼロ）
       ========================================================================= */
    .btn-preset-reset {
      background-color: rgba(153, 27, 27, 0.78);
      border-color: #fca5a5;
      color: #ffffff;
      font-weight: 800;
    }

    .btn-preset-reset:hover {
      background-color: #dc2626;
      border-color: #fecaca;
    }

    .btn-preset-reset.active {
      background-color: #dc2626;
      border-color: #fef08a;
      color: #ffffff;
      box-shadow: 0 0 0 2px rgba(254, 240, 138, 0.45);
    }

    @keyframes reqMissingPulse {
      0%, 100% {
        box-shadow: inset 0 0 0 2px #dc2626, 0 0 0 2px rgba(220, 38, 38, 0.55), 0 0 8px rgba(239, 68, 68, 0.45);
      }
      50% {
        box-shadow: inset 0 0 0 2px #ef4444, 0 0 0 5px rgba(239, 68, 68, 0.35), 0 0 16px rgba(220, 38, 38, 0.65);
      }
    }

    .req-missing-input {
      border-color: #dc2626 !important;
      background-color: #fff1f2 !important;
      animation: reqMissingPulse 1.35s infinite ease-in-out;
    }

    select.req-missing-input {
      color: #b91c1c !important;
      font-weight: 800;
    }

    .req-missing-input::placeholder {
      color: #dc2626;
      font-weight: 800;
      opacity: 0.9;
    }

    .req-missing-input:focus {
      border-color: #b91c1c !important;
      background-color: #ffffff !important;
      box-shadow: inset 0 0 0 2px #dc2626, 0 0 0 4px rgba(220, 38, 38, 0.32) !important;
      animation: none;
    }

    .hl-box.has-missing-req {
      border-color: #f87171;
      border-left-color: #dc2626;
      background-color: #fff5f5;
    }

    /* 結果画面：必須未入力アラートパネル */
    .missing-result-banner {
      background: linear-gradient(135deg, #fef2f2 0%, #fff7ed 100%);
      border: 2px solid #ef4444;
      border-left: 5px solid #dc2626;
      border-radius: var(--radius-md);
      padding: 18px 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .missing-result-title {
      font-size: 14.5px;
      font-weight: 800;
      color: #991b1b;
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }

    .missing-result-desc {
      font-size: 12.5px;
      color: #7f1d1d;
      line-height: 1.6;
    }

    .missing-jump-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .btn-missing-jump {
      border: 1.5px solid #ef4444;
      background-color: #ffffff;
      color: #991b1b;
      font-size: 12px;
      font-weight: 800;
      padding: 6px 12px;
      border-radius: 999px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.14s;
      box-shadow: 0 1px 3px rgba(220, 38, 38, 0.14);
    }

    .btn-missing-jump:hover {
      background-color: #dc2626;
      color: #ffffff;
      transform: translateY(-1px);
    }

    .missing-placeholder-box {
      background-color: #fff5f5;
      border: 1px dashed #fca5a5;
      border-radius: 8px;
      padding: 12px 14px;
      font-size: 12px;
      font-weight: 700;
      color: #991b1b;
    }
  </style>
</head>
<body>
  <!-- ヘッダー ＆ 5症例テストプリセット -->
  <header class="app-header">
    <div class="header-inner">
      <div class="brand">
        <div class="brand-icon">U-Na</div>
        <div>
          <div class="brand-title">尿中電解質予測システム（休日対応・水電解質ダイナミクス＆3段階トリアージ評価シミュレーター）</div>
          <div class="brand-sub">STEP 1（Na/K独立9遷移＆5文脈ルーター）→ STEP 2（文脈連動レーダー＆副腎不全2段階監視）→ STEP 3（文脈別・病態/加減速評価）</div>
        </div>
      </div>

      <div class="preset-bar">
        <span class="preset-label">症例テスト:</span>
        <button type="button" id="preset-reset" class="btn-preset btn-preset-reset active" onclick="resetCaseInputs(true)">🔄 症例リセット（全消去）</button>
        <button type="button" id="preset-ok_k" class="btn-preset" onclick="applyCasePreset('ok_k')">① 低Na適正改善＋腎性K喪失・CKD (24h)</button>
        <button type="button" id="preset-csw" class="btn-preset" onclick="applyCasePreset('csw')">② 腎性塩類喪失・CKD合併・低Na悪化 (72h)</button>
        <button type="button" id="preset-siadh" class="btn-preset" onclick="applyCasePreset('siadh')">③ SIADH疑い (48h)</button>
        <button type="button" id="preset-ods" class="btn-preset" onclick="applyCasePreset('ods')">④ 低Na過補正・ODS緊急警戒 (24h)</button>
        <button type="button" id="preset-hyper" class="btn-preset" onclick="applyCasePreset('hyper')">⑤ 高Na脱水・純水欠乏 (48h)</button>
      </div>
    </div>
  </header>

  <main class="container">
    <!-- 問題点クイックナビバー（入力画面最上部） -->
    <nav class="quick-nav-bar" aria-label="問題点クイックナビ">
      <div class="quick-nav-left" id="quick-nav-chips">
        <span class="quick-nav-title">🔍 リアルタイム検出ステータス:</span>
      </div>
      <div class="quick-nav-right">
        <button type="button" class="qnav-jump-btn" onclick="scrollToEl('step1-section')">▼ STEP 1</button>
        <button type="button" class="qnav-jump-btn" onclick="scrollToEl('step2-section')">▼ STEP 2問題点</button>
        <button type="button" class="qnav-jump-btn" onclick="scrollToEl('step3-ai-shell')" style="background-color:#0f766e; color:#ffffff; border-color:#0f766e;">▼ STEP 3診断へ</button>
      </div>
    </nav>

    <!-- 入力セクション1：期間・採血・体格キャリブレーション -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">1</span>
          <h2 class="card-title">経過期間・採血推移（基準日 → 本日）＆ 体格キャリブレーション</h2>
        </div>

        <div class="period-switcher" role="group" aria-label="経過期間切替">
          <button type="button" id="period-btn-1" class="btn-period active" onclick="setDays(1)">過去24時間（1日）</button>
          <button type="button" id="period-btn-2" class="btn-period" onclick="setDays(2)">過去48時間（2日）</button>
          <button type="button" id="period-btn-3" class="btn-period" onclick="setDays(3)">過去72時間（3日）</button>
        </div>
      </div>

      <div class="card-body">
        <!-- 入力ブロック(1) 血清Na / (2) 血清K / (3) 腎機能・窒素代謝 -->
        <div class="labs-top-grid">
          <!-- (1) 血清Naブロック -->
          <div id="block-na" class="hl-box input-block">
            <div class="block-head">
              <span class="block-title">💧 血清Na (mEq/L・整数)</span>
              <span id="chip-na" class="status-chip chip-ok">適正</span>
            </div>
            <div class="lab-pair">
              <div>
                <span class="lab-sub-lbl">基準日</span>
                <input type="number" id="na-base" class="input-lab" value="" placeholder="必須" step="1" min="80" max="200" />
              </div>
              <span class="arrow-sep">→</span>
              <div>
                <span class="lab-sub-lbl">本日</span>
                <input type="number" id="na-today" class="input-lab" value="" placeholder="必須" step="1" min="80" max="200" />
              </div>
            </div>
            <div class="mini-meta">
              <span id="delta-na-meta">変化: +3 (+1.0/日)</span>
              <span id="na-zone-meta" style="font-weight:700;">低Na → 低Na</span>
            </div>
          </div>

          <!-- (2) 血清Kブロック -->
          <div id="block-k" class="hl-box input-block">
            <div class="block-head">
              <span class="block-title">⚡ 血清K (mEq/L)</span>
              <span id="chip-k" class="status-chip chip-orange">要介入</span>
            </div>
            <div class="lab-pair">
              <div>
                <span class="lab-sub-lbl">基準日</span>
                <input type="number" id="k-base" class="input-lab" value="" placeholder="必須" step="0.1" min="1.0" max="9.5" />
              </div>
              <span class="arrow-sep">→</span>
              <div>
                <span class="lab-sub-lbl">本日</span>
                <input type="number" id="k-today" class="input-lab" value="" placeholder="必須" step="0.1" min="1.0" max="9.5" />
              </div>
            </div>
            <div class="mini-meta">
              <span id="delta-k-meta">変化: -0.2 (-0.07/日)</span>
              <span id="k-zone-meta" style="font-weight:700;">低K → 低K</span>
            </div>
          </div>

          <!-- (3) 腎機能・窒素代謝ブロック -->
          <div id="block-renal" class="hl-box input-block renal-block">
            <div class="block-head">
              <span class="block-title">🧬 腎機能・窒素代謝（Cr / BUN / 任意UA）</span>
              <span id="chip-renal" class="status-chip chip-warn">要確認</span>
            </div>
            <div class="renal-subgrid">
              <div>
                <div class="lab-pair">
                  <div>
                    <span class="lab-sub-lbl">基準日 Cr</span>
                    <input type="number" id="cr-base" class="input-lab" value="" placeholder="必須" step="0.01" min="0.1" max="20.0" />
                  </div>
                  <span class="arrow-sep">→</span>
                  <div>
                    <span class="lab-sub-lbl">本日 Cr</span>
                    <input type="number" id="cr-today" class="input-lab" value="" placeholder="必須" step="0.01" min="0.1" max="20.0" />
                  </div>
                </div>
              </div>
              <div>
                <span class="lab-sub-lbl">本日 BUN (mg/dL)</span>
                <input type="number" id="bun-today" class="input-lab" value="" placeholder="必須" step="1" min="1" max="200" />
              </div>
              <div>
                <span class="lab-sub-lbl">本日 UA (任意)</span>
                <input type="number" id="ua-today" class="input-lab" placeholder="例: 2.9" step="0.1" min="0.5" max="20.0" />
              </div>
            </div>
            <div class="mini-meta">
              <span id="egfr-meta">本日eGFR: 26.2</span>
              <span id="buncr-meta">BUN/Cr比: 21.3</span>
              <span id="ua-meta">UA: 未入力</span>
            </div>
          </div>
        </div>

        <!-- (4) 体格キャリブレーション・水分収支(ΔV)の2択 ＆ 共通非腎性ロス -->
        <div id="block-calib" class="hl-box input-block">
          <div class="block-head" style="border-bottom:1px solid var(--border-light); padding-bottom:7px;">
            <span class="block-title">⚖️ 体格・体重 ＆ 水分収支（ΔV）の算出方法</span>
            <div class="calib-pills-row">
              <span id="tbw-badge" class="pill-info">基準TBW: 32.3 L</span>
              <span id="edelman-mini-hint" class="pill-info neutral">K40≒Na+1.4</span>
              <span id="delta-v-mode-badge" class="pill-info">採用ΔV: 実測体重 (±0 mL)</span>
              <span id="chip-calib" class="status-chip chip-ok">適正</span>
            </div>
          </div>

          <!-- 共通項目 上段（体格・身長・年齢：2列） -->
          <div class="calib-grid-2">
            <div class="calib-item">
              <div class="field-label">
                <span>体格・性別</span>
                <span class="field-sub-hint" style="color:#0f766e; font-weight:800;">TBW・eGFR用</span>
              </div>
              <select id="input-body-type" class="select-md" aria-label="体格・性別">
                <option value="" selected>-- 選択してください（必須） --</option>
                <option value="adult_male">成人男性</option>
                <option value="adult_female">成人女性</option>
                <option value="elderly_male">高齢男性</option>
                <option value="elderly_female">高齢女性</option>
              </select>
            </div>

            <div class="calib-item">
              <div class="field-label">
                <span>身長 (cm) / 年齢 (歳)</span>
                <span class="field-sub-hint">Watson式TBW</span>
              </div>
              <div style="display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:6px;">
                <input type="number" id="input-height" class="input-md" value="" placeholder="任意 cm" step="0.5" min="80" max="230" aria-label="身長" />
                <input type="number" id="input-age" class="input-md" value="" placeholder="任意 歳" step="1" min="15" max="120" aria-label="年齢" />
              </div>
            </div>
          </div>

          <!-- 水分収支(ΔV)の算出方法：純粋な「実測体重(基準日→本日隣接) vs 実測尿量」2択 -->
          <div class="dv-mode-section-lbl">
            <span>💧 水分収支（ΔV）の決定方法（未選択側はグレーアウト・タップで切替）</span>
            <span class="field-sub-hint">実測体重→予測尿量 ／ 実測尿量→予測体重</span>
          </div>

          <div class="dv-mode-grid">
            <!-- 左カード：実測体重モード（基準日体重と本日実測体重を隣接配置） -->
            <div id="dv-card-weight" class="dv-option-card dv-active" onclick="setDeltaVMode('weight')">
              <div class="dv-option-head dv-dim-target">
                <label class="dv-radio-label">
                  <input type="radio" name="dv-mode" id="dv-mode-weight" value="weight" checked onchange="setDeltaVMode('weight')" />
                  <span>⚖️ 実測体重から算出（ΔV＝体重差）</span>
                </label>
                <span id="dv-weight-state-badge" class="dv-state-badge">✓ 採用中</span>
              </div>

              <div class="dv-mini-box weight-pair-box">
                <div class="field-label">
                  <span>体重推移（kg）</span>
                  <div class="weight-pair-actions">
                    <span id="weight-diff-pill" class="pill-info neutral" style="padding:2px 6px;">±0.0 kg</span>
                    <button type="button" class="btn-sync-sm" onclick="event.stopPropagation(); syncTodayWeightToBase()">同値同期</button>
                  </div>
                </div>
                <div class="lab-pair weight-lab-pair">
                  <div class="weight-base-cell" onclick="event.stopPropagation()">
                    <span class="lab-sub-lbl">基準日 <em class="base-always-tag">TBW共通</em></span>
                    <input type="number" id="input-weight-base" class="input-lab" value="" placeholder="必須" step="0.1" min="15" max="250" aria-label="基準日の体重" />
                  </div>
                  <span class="arrow-sep dv-dim-target">→</span>
                  <div class="weight-today-cell dv-dim-target">
                    <span class="lab-sub-lbl">本日実測</span>
                    <input type="number" id="input-weight-today" class="input-lab" value="" placeholder="必須" step="0.1" min="15" max="250" aria-label="本日の実測体重" />
                  </div>
                </div>
              </div>

              <div id="dv-weight-preview" class="dv-preview-bar dv-dim-target">
                <span>実測体重差 ΔV: <strong>±0 mL</strong></span>
                <span>→ 予測1日尿量: <strong>2,030 mL/日</strong></span>
              </div>
            </div>

            <!-- 右カード：In/Out収支モード（1日実測尿量・下段と双方向連動） -->
            <div id="dv-card-io" class="dv-option-card dv-inactive" onclick="setDeltaVMode('io')">
              <div class="dv-option-head">
                <label class="dv-radio-label">
                  <input type="radio" name="dv-mode" id="dv-mode-io" value="io" onchange="setDeltaVMode('io')" />
                  <span>🚽 In/Out収支（1日実測尿量）</span>
                </label>
                <span id="dv-io-state-badge" class="dv-state-badge">未使用（タップ切替）</span>
              </div>

              <div class="dv-mini-box">
                <div class="field-label">
                  <span>1日平均尿量（下段と連動）</span>
                  <span id="urine-top-hr-pill" class="pill-info neutral" style="padding:2px 6px;">84.6 mL/hr</span>
                </div>
                <div class="num-row">
                  <input type="number" id="urine-ml-top" class="input-md" style="text-align:right; font-weight:800;" value="" placeholder="必須" step="100" min="100" max="10000" />
                  <span class="unit-text">mL/日</span>
                </div>
              </div>

              <div id="dv-io-preview" class="dv-preview-bar">
                <span>In/Out収支 ΔV: <strong>±0 mL</strong></span>
                <span>→ 予測本日体重: <strong>72.0 kg</strong></span>
              </div>
            </div>
          </div>

          <!-- 共通項目 下段（不感蒸泄・排便ロス：両モード共通で質量保存計算に使用） -->
          <div class="calib-grid-2">
            <div class="calib-item">
              <div class="field-label">
                <span>🌡️ 不感蒸泄（1日・共通）</span>
                <span class="field-sub-hint">標準550 / 発熱時増量</span>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <input type="number" id="input-insensible" class="vol-spinner" value="" placeholder="550" step="50" min="0" max="3000" />
                <span class="unit-text">mL/日</span>
              </div>
            </div>

            <div class="calib-item">
              <div class="field-label">
                <span>💧 排便・他ロス（1日・共通）</span>
                <span class="field-sub-hint">下痢・ドレーン等</span>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <input type="number" id="input-stool" class="vol-spinner" value="" placeholder="0" step="100" min="0" max="5000" />
                <span class="unit-text">mL/日</span>
              </div>
            </div>
          </div>
        </div>

        <!-- (4-b) 併用利尿薬ブロック（デフォルト全オフ・複数選択可） -->
        <div id="block-diuretic" class="hl-box input-block">
          <div class="block-head">
            <span class="block-title">💊 併用中の利尿薬（複数選択可・デフォルトなし）</span>
            <span id="chip-diuretic" class="status-chip chip-neutral">なし</span>
          </div>
          <div class="diuretic-pills" role="group" aria-label="併用利尿薬">
            <label class="diuretic-pill">
              <input type="checkbox" id="diuretic-thiazide" />
              <span>サイアザイド系</span>
            </label>
            <label class="diuretic-pill">
              <input type="checkbox" id="diuretic-loop" />
              <span>ループ利尿薬</span>
            </label>
            <label class="diuretic-pill">
              <input type="checkbox" id="diuretic-mra" />
              <span>MRA（K保持性）</span>
            </label>
            <label class="diuretic-pill">
              <input type="checkbox" id="diuretic-vaptan" />
              <span>バプタン（トルバプタン）</span>
            </label>
          </div>
        </div>
      </div>
    </section>

    <!-- 入力セクション2：補液・食事・飲水・尿量 -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">2</span>
          <h2 class="card-title">期間中の補液・食事・飲水・尿量（1日平均 × <span id="days-header-label">1日間・24時間</span>）</h2>
        </div>
        <span id="period-io-summary-pill" class="pill-info neutral">期間総In: 7,800 mL / 期間総Out: 7,950 mL</span>
      </div>

      <div class="card-body">
        <!-- (5) 補液ブロック -->
        <div id="block-iv" class="hl-box input-block">
          <div class="block-head">
            <span class="block-title">💉 投与補液（20製剤マスタ・混注対応・1日投与量）</span>
            <span id="chip-iv" class="status-chip chip-ok">適正</span>
          </div>

          <div id="iv-slots-container" class="slots-list"></div>

          <div>
            <button type="button" class="btn-add-slot" onclick="addIvSlot()">
              <span>＋ 輸液スロットを追加</span>
              <span style="font-weight:500; color:#64748b;">（複数ルート・高張液・混注用）</span>
            </button>
          </div>
        </div>

        <!-- (6) 食事・飲水ブロック ＆ (7) 1日平均尿量ブロック -->
        <div class="io-bottom-grid">
          <!-- (6) 食事・飲水 -->
          <div id="block-diet" class="hl-box input-block">
            <div class="block-head">
              <span class="block-title">🍽️ 食事・経腸栄養 ＆ 飲水量（1日平均）</span>
              <span id="chip-diet" class="status-chip chip-ok">適正</span>
            </div>

            <div class="diet-drink-inner">
              <div class="sub-white-box">
                <div>
                  <label for="diet-preset" class="field-label" style="margin-bottom:4px;">食事種別（1日基準）</label>
                  <select id="diet-preset" class="select-md">
                    <option value="regular">常食 [水1000 / Na135 / K65]</option>
                    <option value="low_salt">減塩・腎臓病食 [水950 / Na94 / K38]</option>
                    <option value="npo" selected>絶食・なし [水0 / Na0 / K0]</option>
                    <option value="enteral_1000">経腸栄養 1000kcal [水800 / Na45 / K35]</option>
                  </select>
                </div>
                <div class="num-row" style="justify-content:space-between;">
                  <span class="field-label">摂取率:</span>
                  <div class="num-row">
                    <input type="number" id="diet-pct" class="vol-spinner" value="" placeholder="0" step="10" min="0" max="200" />
                    <span class="unit-text">%</span>
                  </div>
                </div>
                <div id="diet-summary-hint" style="font-size:11px; color:#475569;">1日平均: 水 380 mL / Na 38 / K 15 mEq</div>
              </div>

              <div class="sub-white-box">
                <div>
                  <div class="field-label">追加飲水量（1日平均）</div>
                  <p style="font-size:10.5px; color:#64748b; margin-top:2px;">食事以外の飲水・お茶・服薬水</p>
                </div>
                <div class="num-row" style="justify-content:space-between;">
                  <span class="field-label">飲水量:</span>
                  <div class="num-row">
                    <input type="number" id="drink-ml" class="vol-spinner" value="" placeholder="0" step="100" min="0" max="5000" />
                    <span class="unit-text">mL/日</span>
                  </div>
                </div>
                <div id="drink-summary-hint" style="font-size:11px; color:#0f766e; font-weight:700;">期間合計（3日）: 3,600 mL</div>
                <div id="drink-mode-note" class="mode-role-note">※実測体重モード中：ΔV逆算には不使用（参考・水制限指導用）</div>
              </div>
            </div>
          </div>

          <!-- (7) 1日平均尿量（実測体重モード時は入力不可・予測1日尿量を表示／In/Outモード時は上段と連動入力） -->
          <div id="block-urine" class="hl-box input-block">
            <div class="block-head">
              <span id="urine-block-title" class="block-title">🚽 予測1日尿量（実測体重と総Inから逆算）</span>
              <span id="chip-urine" class="status-chip chip-ok">適正</span>
            </div>
            <div class="sub-white-box" style="flex:1;">
              <div>
                <div id="urine-block-sub" class="field-label">予測式 ＝ 1日総In − 不感蒸泄 − 排便ロス − (体重差÷日数)</div>
                <p id="urine-block-desc" style="font-size:10.5px; color:#64748b; margin-top:2px;">実測体重モード中は自動逆算（入力ロック）</p>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <span id="urine-input-label" class="field-label">予測1日尿量:</span>
                <div class="num-row">
                  <input type="number" id="urine-ml" class="vol-spinner is-predicted" value="" placeholder="必須" step="100" disabled />
                  <span class="unit-text">mL/日</span>
                </div>
              </div>
              <div id="urine-mismatch-alert" class="urine-predicted-alert"></div>
              <div id="urine-summary-hint" style="font-size:11px; color:#0f766e; font-weight:700;">期間合計（1日）: 2,030 mL（84.6 mL/hr）</div>
              <div class="urine-mode-switch-row">
                <div id="urine-mode-note" class="mode-role-note" style="flex:1;">実測体重と質量保存が一致する予測尿量を使用中</div>
                <button type="button" id="btn-urine-switch-mode" class="btn-switch-dv" onclick="setDeltaVMode('io')">実測尿量を入力</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 結果セクション3：折りたたみSTEP 1/2/詳細 → KPI＆STEP 3診断結果へ最短到達 -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">3</span>
          <h2 class="card-title">3段階・臨床トリアージ解析結果 ＆ 尿中電解質予測ダッシュボード</h2>
        </div>

        <div style="display:flex; flex-wrap:wrap; align-items:center; gap:8px;">
          <button type="button" id="btn-toggle-all-steps" class="btn-toggle-all" onclick="toggleAllSteps()">
            すべて展開する
          </button>
          <button type="button" class="btn-copy" onclick="copyClinicalReport()">
            <span>📋</span>
            <span>カルテ記載 ＆ 補液プランナー引き継ぎ用コピー</span>
          </button>
        </div>
      </div>

      <div class="card-body">
        <!-- STEP 1（デフォルト折りたたみ・1行要約バッジ表示） -->
        <details id="step1-section" class="step-accordion">
          <summary class="step-summary">
            <span class="step-summary-left">
              <span class="step-chevron">▶</span>
              <span>【STEP 1】血清Na・血清K 独立並走トリアージ（クリックで詳細展開）</span>
            </span>
            <span id="step1-summary-badges" class="summary-badges"></span>
          </summary>
          <div class="step-accordion-body">
            <div id="step1-triage-grid" class="triage-grid-2"></div>
          </div>
        </details>

        <!-- STEP 2（デフォルト折りたたみ・問題あり時は枠＆ボタンを強調発光） -->
        <details id="step2-section" class="step-accordion">
          <summary class="step-summary">
            <span class="step-summary-left">
              <span class="step-chevron">▶</span>
              <span id="step2-summary-title">【STEP 2】監視レーダー抽出「現在の問題点・注意点リスト」（クリックで詳細展開）</span>
            </span>
            <span class="summary-badges">
              <span id="step2-cta-wrap"></span>
              <span id="issue-count-badge" class="pill-info neutral">抽出 0 件</span>
              <span id="step2-summary-badges" class="summary-badges"></span>
            </span>
          </summary>
          <div class="step-accordion-body">
            <div id="step2-issues-stack" class="issues-stack"></div>
          </div>
        </details>

        <!-- 3列KPIダッシュボード（常時表示：推定U-Na/U-K・ΔV・予想SG） -->
        <div id="kpi-grid-3col" class="kpi-grid-3col"></div>

        <!-- 要因分解バー ＆ 予測尿細管指標（デフォルト折りたたみ） -->
        <details id="detail-metrics-section" class="step-accordion">
          <summary class="step-summary">
            <span class="step-summary-left">
              <span class="step-chevron">▶</span>
              <span>📊 詳細解析：S-Na要因分解 ＆ 予測尿細管指標（FENa / FEK / U-K:Cr / TTKG）</span>
            </span>
            <span id="detail-summary-badges" class="summary-badges"></span>
          </summary>
          <div class="step-accordion-body" style="display:flex; flex-direction:column; gap:14px;">
            <div id="decomp-panel" class="decomp-panel"></div>
            <div>
              <div class="step-section-label">
                <span>🧪 予測尿細管指標（FENa / FEK / U-K:Cr比 / TTKG）</span>
                <span id="est-ucr-label" style="font-size:11px; font-weight:700; color:#64748b;">※ 推算U-Crから自動算出</span>
              </div>
              <div id="tubular-grid-4" class="tubular-grid-4"></div>
            </div>
          </div>
        </details>

        <!-- STEP 3 モード連動型レポート（診断結果：常時展開） -->
        <div id="step3-ai-shell" class="ai-shell"></div>
      </div>
    </section>
  </main>

  <div id="toast-banner" class="toast">カルテ記載＆補液プランナー引き継ぎ用テキストをコピーしました</div>

  <script>
    // =========================================================================
    // 1. 輸液17製剤マスタ ＆ 食事4種マスタ
    // =========================================================================
    const IV_FLUIDS = [
      { id: "ns",          name: "生理食塩液 (0.9% NaCl)",              short: "生理食塩液",     na: 154, k: 0,  effCation: 154 },
      { id: "nacl_3pct",   name: "3%NaCl (高張食塩液)",                 short: "3%NaCl",         na: 513, k: 0,  effCation: 513 },
      { id: "physio140",   name: "フィジオ140 (1%糖加酢酸リンゲル)",    short: "フィジオ140",    na: 140, k: 4,  effCation: 144 },
      { id: "veen_f",      name: "ヴィーンF (酢酸リンゲル)",            short: "ヴィーンF",      na: 130, k: 4,  effCation: 134 },
      { id: "veen_d",      name: "ヴィーンD (5%糖加酢酸リンゲル)",      short: "ヴィーンD",      na: 130, k: 4,  effCation: 134 },
      { id: "lactec",      name: "ラクテック (乳酸リンゲル)",           short: "ラクテック",     na: 130, k: 4,  effCation: 134 },
      { id: "solacet_f",   name: "ソルアセトF (酢酸リンゲル)",          short: "ソルアセトF",    na: 131, k: 4,  effCation: 135 },
      { id: "soldem_1",    name: "ソルデム1 (開始液)",                  short: "ソルデム1",      na: 90,  k: 0,  effCation: 90 },
      { id: "soldem_3a",   name: "ソルデム3A (維持液)",                 short: "ソルデム3A",     na: 35,  k: 20, effCation: 55 },
      { id: "soldem_3ag",  name: "ソルデム3AG (7.5%糖加維持液)",        short: "ソルデム3AG",    na: 35,  k: 20, effCation: 55 },
      { id: "solita_t3",   name: "ソリタT3 (3号液・維持液)",            short: "ソリタT3",       na: 35,  k: 20, effCation: 55 },
      { id: "kn_1",        name: "KN1号 (開始液)",                      short: "KN1号",          na: 77,  k: 0,  effCation: 77 },
      { id: "kn_3",        name: "KN3号 (維持液)",                      short: "KN3号",          na: 50,  k: 20, effCation: 70 },
      { id: "d5w",         name: "5%ブドウ糖液 (5%Tz)",                 short: "5%ブドウ糖液",   na: 0,   k: 0,  effCation: 0 },
      { id: "bfreed",      name: "ビーフリード (アミノ酸・糖加維持液)", short: "ビーフリード",   na: 35,  k: 20, effCation: 55 },
      { id: "elneopa_1",   name: "エルネオパNF1号 (高カロリー輸液)",    short: "エルネオパNF1号", na: 50,  k: 22, effCation: 72 },
      { id: "elneopa_2",   name: "エルネオパNF2号 (高カロリー輸液)",    short: "エルネオパNF2号", na: 50,   k: 27,   effCation: 77 },
      { id: "nacl_10pct",  name: "10%NaCl注 (混注・20mL=34.2mEq)",      short: "10%NaCl",        na: 1711, k: 0,    effCation: 1711, isAdditive: true, step: 20 },
      { id: "kcl_1meq",    name: "KCl補正液 1mEq/mL (混注・20mL=20mEq)", short: "KCl補正液",      na: 0,    k: 1000, effCation: 1000, isAdditive: true, step: 10 },
      { id: "aspara_k",    name: "アスパラカリウム注 (混注・10mL=10mEq)", short: "アスパラK注",    na: 0,    k: 1000, effCation: 1000, isAdditive: true, step: 10 }
    ];

    const DIET_PRESETS = {
      regular:      { name: "常食",               water: 1000, na: 135, k: 65, ureaDaily: 250 },
      low_salt:     { name: "減塩・腎臓病食",     water: 950,  na: 94,  k: 38, ureaDaily: 200 },
      npo:          { name: "絶食・なし",         water: 0,    na: 0,   k: 0,  ureaDaily: 120 },
      enteral_1000: { name: "経腸栄養 1000kcal",  water: 800,  na: 45,  k: 35, ureaDaily: 195 }
    };

    const state = {
      days: 1,
      deltaVMode: "weight",
      measuredUrineDailyMl: null,
      isTodayWeightManuallyEdited: true,
      ivSlots: [
        { fluidId: "soldem_3a", dailyMl: 0, isBlank: true }
      ],
      lastEval: null
    };

    function getFluid(id) {
      return IV_FLUIDS.find((f) => f.id === id) || IV_FLUIDS[0];
    }

    function clamp(val, min, max) {
      return Math.min(max, Math.max(min, val));
    }

    function fmtSign(val, digits) {
      const d = typeof digits === "number" ? digits : 1;
      const n = Number(val);
      return (n >= 0 ? "+" : "") + n.toFixed(d);
    }

    function scrollToEl(id) {
      const el = document.getElementById(id);
      if (!el) return;
      if (el.tagName === "DETAILS") {
        el.open = true;
      } else {
        const parentDetails = el.closest("details");
        if (parentDetails) parentDetails.open = true;
      }
      el.scrollIntoView({ behavior: "smooth", block: "start" });
      syncToggleAllLabel();
    }

    function focusInputEl(id) {
      const el = document.getElementById(id);
      if (!el) return;
      el.scrollIntoView({ behavior: "smooth", block: "center" });
      setTimeout(() => {
        if (!el.disabled) el.focus();
      }, 220);
    }

    function toggleAllSteps() {
      const ids = ["step1-section", "step2-section", "detail-metrics-section"];
      const els = ids.map((id) => document.getElementById(id)).filter(Boolean);
      const shouldOpen = els.some((el) => !el.open);
      els.forEach((el) => { el.open = shouldOpen; });
      syncToggleAllLabel();
    }

    function syncToggleAllLabel() {
      const btn = document.getElementById("btn-toggle-all-steps");
      if (!btn) return;
      const ids = ["step1-section", "step2-section", "detail-metrics-section"];
      const allOpen = ids.every((id) => {
        const el = document.getElementById(id);
        return el && el.open;
      });
      btn.textContent = allOpen ? "すべて折りたたむ" : "すべて展開する";

      const s2El = document.getElementById("step2-section");
      const s2Closed = s2El && !s2El.open;
      const ev = state.lastEval;
      btn.classList.remove("has-hidden-alert", "has-hidden-danger");
      if (s2Closed && ev && ev.step2 && ev.step2.issues.length > 0) {
        const hasDanger = ev.step2.issues.some((it) => it.sev === "danger");
        const hasOrange = ev.step2.issues.some((it) => it.sev === "orange");
        if (hasDanger) btn.classList.add("has-hidden-danger");
        else if (hasOrange) btn.classList.add("has-hidden-alert");
      }
    }

    function getDiuretics() {
      const thiazide = !!(document.getElementById("diuretic-thiazide") && document.getElementById("diuretic-thiazide").checked);
      const loop = !!(document.getElementById("diuretic-loop") && document.getElementById("diuretic-loop").checked);
      const mra = !!(document.getElementById("diuretic-mra") && document.getElementById("diuretic-mra").checked);
      const vaptan = !!(document.getElementById("diuretic-vaptan") && document.getElementById("diuretic-vaptan").checked);
      const labels = [];
      if (thiazide) labels.push("サイアザイド");
      if (loop) labels.push("ループ");
      if (mra) labels.push("MRA");
      if (vaptan) labels.push("バプタン");
      return { thiazide, loop, mra, vaptan, any: labels.length > 0, labels };
    }

    // =========================================================================
    // 2. UI操作 ＆ 5症例テストプリセット
    // =========================================================================
    function setDays(d) {
      state.days = d;
      [1, 2, 3].forEach((n) => {
        const btn = document.getElementById("period-btn-" + n);
        if (btn) btn.className = "btn-period" + (n === d ? " active" : "");
      });
      document.getElementById("days-header-label").textContent = d + "日間・" + (d * 24) + "時間";
      recalculate();
    }

    function setDeltaVMode(mode) {
      const next = mode === "io" ? "io" : "weight";
      if (state.deltaVMode === next) {
        updateDeltaVModeVisuals();
        return;
      }
      state.deltaVMode = next;
      recalculate();
    }

    function updateDeltaVModeVisuals() {
      const isWeight = state.deltaVMode === "weight";
      const wCard = document.getElementById("dv-card-weight");
      const ioCard = document.getElementById("dv-card-io");
      const wRadio = document.getElementById("dv-mode-weight");
      const ioRadio = document.getElementById("dv-mode-io");
      const wBadge = document.getElementById("dv-weight-state-badge");
      const ioBadge = document.getElementById("dv-io-state-badge");

      if (wRadio) wRadio.checked = isWeight;
      if (ioRadio) ioRadio.checked = !isWeight;
      if (wCard) {
        wCard.classList.toggle("dv-active", isWeight);
        wCard.classList.toggle("dv-inactive", !isWeight);
      }
      if (ioCard) {
        ioCard.classList.toggle("dv-active", !isWeight);
        ioCard.classList.toggle("dv-inactive", isWeight);
      }
      if (wBadge) wBadge.textContent = isWeight ? "✓ 採用中" : "未使用（タップ切替）";
      if (ioBadge) ioBadge.textContent = !isWeight ? "✓ 採用中" : "未使用（タップ切替）";
    }

    function syncUrineInputsFromUser(val, switchToIo) {
      const strVal = String(val === null || val === undefined ? "" : val).trim();
      if (switchToIo) state.deltaVMode = "io";
      if (strVal === "" || isNaN(parseFloat(strVal))) {
        state.measuredUrineDailyMl = null;
        const topEl = document.getElementById("urine-ml-top");
        const botEl = document.getElementById("urine-ml");
        if (topEl && document.activeElement !== topEl) topEl.value = "";
        if (botEl && document.activeElement !== botEl) botEl.value = "";
        recalculate();
        return;
      }
      const parsed = Math.max(100, Math.round(parseFloat(strVal)));
      state.measuredUrineDailyMl = parsed;
      const topEl = document.getElementById("urine-ml-top");
      const botEl = document.getElementById("urine-ml");
      if (topEl && document.activeElement !== topEl) topEl.value = String(parsed);
      if (botEl && document.activeElement !== botEl) botEl.value = String(parsed);
      recalculate();
    }

    function syncTodayWeightToBase() {
      const baseVal = document.getElementById("input-weight-base").value;
      document.getElementById("input-weight-today").value = baseVal;
      state.isTodayWeightManuallyEdited = false;
      state.deltaVMode = "weight";
      recalculate();
    }

    function addIvSlot() {
      state.ivSlots.push({ fluidId: "physio140", dailyMl: 0, isBlank: true });
      recalculate();
    }

    function removeIvSlot(idx) {
      if (state.ivSlots.length <= 1) return;
      state.ivSlots.splice(idx, 1);
      recalculate();
    }

    function onIvFluidChange(idx, fluidId) {
      state.ivSlots[idx].fluidId = fluidId;
      recalculate();
    }

    function onIvVolChange(idx, val) {
      const strVal = String(val === null || val === undefined ? "" : val).trim();
      if (strVal === "") {
        state.ivSlots[idx].dailyMl = 0;
        state.ivSlots[idx].isBlank = true;
      } else {
        state.ivSlots[idx].dailyMl = Math.max(0, Math.round(parseFloat(strVal) || 0));
        state.ivSlots[idx].isBlank = false;
      }
      recalculate();
    }

    function resetCaseInputs(shouldFocus) {
      ["ok_k", "csw", "siadh", "ods", "hyper"].forEach((k) => {
        const btn = document.getElementById("preset-" + k);
        if (btn) btn.className = "btn-preset";
      });
      const resetBtn = document.getElementById("preset-reset");
      if (resetBtn) resetBtn.className = "btn-preset btn-preset-reset active";

      state.days = 1;
      state.deltaVMode = "weight";
      [1, 2, 3].forEach((n) => {
        const btn = document.getElementById("period-btn-" + n);
        if (btn) btn.className = "btn-period" + (n === 1 ? " active" : "");
      });
      document.getElementById("days-header-label").textContent = "1日間・24時間";

      state.measuredUrineDailyMl = null;
      state.isTodayWeightManuallyEdited = true;
      state.ivSlots = [{ fluidId: "soldem_3a", dailyMl: 0, isBlank: true }];

      [
        "na-base", "na-today", "k-base", "k-today",
        "cr-base", "cr-today", "bun-today", "ua-today",
        "input-height", "input-age", "input-weight-base", "input-weight-today",
        "input-insensible", "input-stool",
        "diet-pct", "drink-ml", "urine-ml-top", "urine-ml"
      ].forEach((id) => {
        const el = document.getElementById(id);
        if (el) el.value = "";
      });

      const bodyTypeEl = document.getElementById("input-body-type");
      if (bodyTypeEl) bodyTypeEl.value = "";

      const dietEl = document.getElementById("diet-preset");
      if (dietEl) dietEl.value = "npo";

      ["thiazide", "loop", "mra", "vaptan"].forEach((dKey) => {
        const cb = document.getElementById("diuretic-" + dKey);
        if (cb) cb.checked = false;
      });

      const ivContainer = document.getElementById("iv-slots-container");
      if (ivContainer) ivContainer.innerHTML = "";

      recalculate();
      if (shouldFocus) {
        const firstMissing = document.getElementById("na-base");
        if (firstMissing) firstMissing.focus();
      }
    }

    function applyCasePreset(key) {
      const resetBtn = document.getElementById("preset-reset");
      if (resetBtn) resetBtn.className = "btn-preset btn-preset-reset";
      ["ok_k", "csw", "siadh", "ods", "hyper"].forEach((k) => {
        const btn = document.getElementById("preset-" + k);
        if (btn) btn.className = "btn-preset" + (k === key ? " active" : "");
      });

      const presets = {
        ok_k: {
          days: 1, naBase: 121, naToday: 123, kBase: 3.4, kToday: 3.2, crBase: 1.30, crToday: 1.50,
          bun: 32, ua: "", wBase: 72.0, wToday: 72.0, bodyType: "elderly_female", height: 156, age: 78,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }, { fluidId: "veen_d", dailyMl: 500 }],
          diet: "low_salt", dietPct: 40, drink: 1200, urine: 2030
        },
        csw: {
          days: 3, naBase: 133, naToday: 128, kBase: 3.4, kToday: 3.2, crBase: 1.30, crToday: 1.50,
          bun: 32, ua: "", wBase: 72.0, wToday: 71.8, bodyType: "elderly_female", height: 156, age: 78,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }, { fluidId: "veen_d", dailyMl: 500 }],
          diet: "low_salt", dietPct: 40, drink: 1200, urine: 2100
        },
        siadh: {
          days: 2, naBase: 128, naToday: 124, kBase: 4.0, kToday: 3.9, crBase: 0.65, crToday: 0.66,
          bun: 9, ua: 2.9, wBase: 58.0, wToday: 58.5, bodyType: "adult_male", height: 168, age: 65,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "ns", dailyMl: 1000 }],
          diet: "regular", dietPct: 50, drink: 400, urine: 1100
        },
        ods: {
          days: 1, naBase: 118, naToday: 129, kBase: 3.3, kToday: 3.3, crBase: 0.85, crToday: 0.78,
          bun: 14, ua: 3.8, wBase: 52.0, wToday: 50.0, bodyType: "elderly_female", height: 152, age: 76,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "nacl_3pct", dailyMl: 200 }, { fluidId: "ns", dailyMl: 500 }],
          diet: "npo", dietPct: 0, drink: 400, urine: 2550
        },
        hyper: {
          days: 2, naBase: 142, naToday: 151, kBase: 4.2, kToday: 4.4, crBase: 1.00, crToday: 1.45,
          bun: 38, ua: "", wBase: 55.0, wToday: 53.4, bodyType: "elderly_male", height: 164, age: 82,
          insensible: 850, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }],
          diet: "regular", dietPct: 20, drink: 100, urine: 750
        }
      };

      const p = presets[key] || presets.ok_k;
      state.days = p.days;
      state.measuredUrineDailyMl = p.urine;
      state.ivSlots = p.slots.map((s) => ({ fluidId: s.fluidId, dailyMl: s.dailyMl, isBlank: false }));
      state.isTodayWeightManuallyEdited = Math.abs(p.wToday - p.wBase) >= 0.05;

      document.getElementById("na-base").value = String(p.naBase);
      document.getElementById("na-today").value = String(p.naToday);
      document.getElementById("k-base").value = p.kBase.toFixed(1);
      document.getElementById("k-today").value = p.kToday.toFixed(1);
      document.getElementById("cr-base").value = p.crBase.toFixed(2);
      document.getElementById("cr-today").value = p.crToday.toFixed(2);
      document.getElementById("bun-today").value = String(p.bun);
      document.getElementById("ua-today").value = p.ua === "" ? "" : String(p.ua);

      document.getElementById("input-body-type").value = p.bodyType;
      document.getElementById("input-height").value = String(p.height);
      document.getElementById("input-age").value = String(p.age);
      document.getElementById("input-weight-base").value = p.wBase.toFixed(1);
      document.getElementById("input-weight-today").value = p.wToday.toFixed(1);
      document.getElementById("input-insensible").value = String(p.insensible);
      document.getElementById("input-stool").value = String(p.stool);

      document.getElementById("diet-preset").value = p.diet;
      document.getElementById("diet-pct").value = String(p.dietPct);
      document.getElementById("drink-ml").value = String(p.drink);
      document.getElementById("urine-ml").value = String(p.urine);
      const topUrineEl = document.getElementById("urine-ml-top");
      if (topUrineEl) topUrineEl.value = String(p.urine);

      const presetDiuretics = p.diuretics || [];
      ["thiazide", "loop", "mra", "vaptan"].forEach((dKey) => {
        const cb = document.getElementById("diuretic-" + dKey);
        if (cb) cb.checked = presetDiuretics.includes(dKey);
      });

      setDays(p.days);
    }

    // =========================================================================
    // 3. 計算エンジン（Nguyen–Kurtz式・K細胞内/CKD便排泄補正・尿細管指標・24h後予測）
    // =========================================================================
    function solveReverseElectrolytes(params, deltaVL) {
      const tbwToday = Math.max(8.0, params.tbwBase + deltaVL);
      const deltaBodyNaK = ((params.naToday + 25.6) * tbwToday - (params.naBase + 25.6) * params.tbwBase) / 1.11;
      const inNaKTotal = params.inNaTotal + params.inKTotal;
      const rawUNaKTotal = inNaKTotal - deltaBodyNaK;

      // 補正前 単純逆算 U-K
      const simpleDeltaBodyK = (params.kToday - params.kBase) * params.tbwBase;
      const simpleUKTotal = Math.max(0, params.inKTotal - simpleDeltaBodyK);
      const simpleUKConc = simpleUKTotal / params.vUrineTotalL;

      // 補正後 U-K（CKD代償性便排泄率10〜35% ＋ 細胞内シフトバッファ）
      const giKLoss = params.inKTotal * params.giRate;
      const icfShiftBuffer = (params.kToday - params.kBase) * params.tbwBase * 4.0 + params.inKTotal * 0.10;
      const rawUKTotal = params.inKTotal - giKLoss - icfShiftBuffer;
      const estUKTotalPreCap = Math.max(0, rawUKTotal);

      // 生の尿中Na排泄量
      const rawUNaTotal = rawUNaKTotal - estUKTotalPreCap;

      const isClipped = rawUNaTotal < 0 || rawUKTotal < 0;
      const deficitMeq =
        Math.max(0, rawUNaTotal < 0 ? -rawUNaTotal : 0) +
        Math.max(0, rawUKTotal < 0 ? -rawUKTotal : 0);

      const dispUNaTotal = Math.max(0, rawUNaTotal);
      const dispUKTotal = rawUNaKTotal <= 0
        ? 0
        : Math.min(estUKTotalPreCap, Math.max(0, rawUNaKTotal));

      const estUNa = dispUNaTotal / params.vUrineTotalL;
      const estUK = dispUKTotal / params.vUrineTotalL;
      const estUNaK = estUNa + estUK;

      // 要因分解（純粋な水分希釈/濃縮寄与 vs 電解質収支寄与）
      const naPureWater = ((params.naBase + 25.6) * params.tbwBase) / tbwToday - 25.6;
      const dilutionContrib = naPureWater - params.naBase;
      const cationContrib = (params.naToday - params.naBase) - dilutionContrib;

      return {
        tbwToday, deltaBodyNaK, rawUNaKTotal, rawUNaTotal, rawUKTotal,
        isClipped, deficitMeq, simpleUKConc,
        estUNa, estUK, estUNaK, dilutionContrib, cationContrib
      };
    }

    function computeDynamics() {
      const days = state.days;
      const diuretics = getDiuretics();
      const bodyType = document.getElementById("input-body-type").value;
      const isMale = bodyType === "adult_male" || bodyType === "elderly_male";
      const isElderly = bodyType === "elderly_male" || bodyType === "elderly_female";

      const ageRaw = document.getElementById("input-age").value.trim();
      const age = ageRaw !== "" && !isNaN(parseFloat(ageRaw)) ? Math.max(15, parseFloat(ageRaw)) : (isElderly ? 75 : 50);
      const hRaw = document.getElementById("input-height").value.trim();
      const height = hRaw !== "" && !isNaN(parseFloat(hRaw)) ? parseFloat(hRaw) : null;

      const weightBase = Math.max(15, parseFloat(document.getElementById("input-weight-base").value) || 60.0);
      const wTodayRaw = document.getElementById("input-weight-today").value.trim();
      const weightToday = wTodayRaw !== "" && !isNaN(parseFloat(wTodayRaw)) ? Math.max(15, parseFloat(wTodayRaw)) : weightBase;
      const weightDiffKg = weightToday - weightBase;

      // TBW (Watson式 or 体格係数)
      let tbwBase = 0;
      let tbwMethod = "";
      if (height !== null && height >= 80 && ageRaw !== "") {
        tbwBase = isMale
          ? 2.447 - 0.09156 * age + 0.1074 * height + 0.3362 * weightBase
          : -2.097 + 0.1069 * height + 0.2466 * weightBase;
        tbwBase = Math.max(10, tbwBase);
        tbwMethod = tbwBase.toFixed(1) + " L (Watson式)";
      } else {
        const coefMap = { adult_male: 0.60, adult_female: 0.50, elderly_male: 0.50, elderly_female: 0.45 };
        const coef = coefMap[bodyType] || 0.50;
        tbwBase = weightBase * coef;
        tbwMethod = tbwBase.toFixed(1) + " L (係数 " + coef.toFixed(2) + ")";
      }

      // 採血値
      const naBase = Math.round(parseFloat(document.getElementById("na-base").value) || 135);
      const naToday = Math.round(parseFloat(document.getElementById("na-today").value) || 135);
      const kBase = parseFloat(document.getElementById("k-base").value) || 4.0;
      const kToday = parseFloat(document.getElementById("k-today").value) || 4.0;
      const crBase = Math.max(0.1, parseFloat(document.getElementById("cr-base").value) || 0.9);
      const crToday = Math.max(0.1, parseFloat(document.getElementById("cr-today").value) || 0.9);
      const bunToday = Math.max(1, parseFloat(document.getElementById("bun-today").value) || 15);
      const uaRaw = document.getElementById("ua-today").value.trim();
      const uaToday = uaRaw !== "" && !isNaN(parseFloat(uaRaw)) ? parseFloat(uaRaw) : null;

      // 日本人推算eGFR
      const sexCoef = isMale ? 1.0 : 0.739;
      const egfrBase = 194 * Math.pow(crBase, -1.094) * Math.pow(age, -0.287) * sexCoef;
      const egfrToday = 194 * Math.pow(crToday, -1.094) * Math.pow(age, -0.287) * sexCoef;
      const bunCrRatio = bunToday / crToday;

      // 補液合計
      const ivDaily = state.ivSlots.reduce(
        (acc, s) => {
          const f = getFluid(s.fluidId);
          acc.volMl += s.dailyMl;
          acc.naMeq += (s.dailyMl / 1000) * f.na;
          acc.kMeq += (s.dailyMl / 1000) * f.k;
          if (!f.isAdditive && f.na <= 90 && s.dailyMl > 0) acc.hasHypotonic = true;
          if (!f.isAdditive && f.na >= 130 && f.na <= 160 && s.dailyMl > 0) acc.hasIsotonic = true;
          if ((f.na >= 400 || (f.isAdditive && f.na > 0)) && s.dailyMl > 0) acc.hasHypertonic = true;
          return acc;
        },
        { volMl: 0, naMeq: 0, kMeq: 0, hasHypotonic: false, hasIsotonic: false, hasHypertonic: false }
      );

      // 食事・飲水
      const dietKey = document.getElementById("diet-preset").value;
      const diet = DIET_PRESETS[dietKey] || DIET_PRESETS.npo;
      const dietPct = Math.max(0, parseFloat(document.getElementById("diet-pct").value) || 0) / 100;
      const drinkDailyMl = Math.max(0, parseFloat(document.getElementById("drink-ml").value) || 0);

      const dietDailyWaterMl = diet.water * dietPct;
      const dietDailyNaMeq = diet.na * dietPct;
      const dietDailyKMeq = diet.k * dietPct;

      const oralDailyWaterMl = dietDailyWaterMl + drinkDailyMl;
      const totalInDailyMl = ivDaily.volMl + oralDailyWaterMl;
      const totalInPeriodMl = totalInDailyMl * days;

      const inDailyNaMeq = ivDaily.naMeq + dietDailyNaMeq;
      const inDailyKMeq = ivDaily.kMeq + dietDailyKMeq;
      const inNaTotal = inDailyNaMeq * days;
      const inKTotal = inDailyKMeq * days;

      // 共通非腎性ロス（不感蒸泄・排便）
      const insensibleRaw = document.getElementById("input-insensible").value.trim();
      const insensibleDailyMl = insensibleRaw === "" ? 550 : Math.max(0, parseFloat(insensibleRaw) || 0);
      const stoolDailyMl = Math.max(0, parseFloat(document.getElementById("input-stool").value) || 0);
      const measuredUrineDailyMl = Math.max(100, state.measuredUrineDailyMl || 1000);

      // モード別 1対1 質量保存解決：
      //   実測体重モード → ΔV = 体重差、予測1日尿量 = 総In − 不感蒸泄 − 排便 − (体重差/日数)
      //   In/Outモード   → 1日尿量 = 実測値、ΔV = (総In − 総Out) × 日数、予測本日体重 = 基準体重 + ΔV
      const useWeightDelta = state.deltaVMode === "weight";
      const deltaVwtL = weightDiffKg;
      const ioOutDailyForCalc = measuredUrineDailyMl + insensibleDailyMl + stoolDailyMl;
      const deltaVioL = ((totalInDailyMl - ioOutDailyForCalc) * days) / 1000;

      const rawPredictedUrineDailyMl = totalInDailyMl - insensibleDailyMl - stoolDailyMl - (deltaVwtL * 1000) / days;
      const isUrineInconsistent = useWeightDelta && rawPredictedUrineDailyMl < 100;
      const urineDailyMl = useWeightDelta
        ? Math.max(100, Math.round(rawPredictedUrineDailyMl))
        : measuredUrineDailyMl;

      const totalOutDailyMl = urineDailyMl + insensibleDailyMl + stoolDailyMl;
      const totalOutPeriodMl = totalOutDailyMl * days;

      const deltaVL = useWeightDelta ? deltaVwtL : deltaVioL;
      const deltaVMl = Math.round(deltaVL * 1000);
      const deltaVDailyMl = Math.round(deltaVMl / days);
      const predictedWeightToday = useWeightDelta ? weightToday : weightBase + deltaVioL;
      const effectiveWeightDiffKg = useWeightDelta ? weightDiffKg : deltaVioL;
      const wtIoGapMl = Math.round((deltaVwtL - deltaVioL) * 1000);

      // CKD代償性便中K排泄率 (eGFR>=60で10% → eGFR<=15で35%)
      const giRate = egfrToday >= 60 ? 0.10 : 0.10 + clamp((60 - egfrToday) / 45, 0, 1) * 0.25;
      const vUrineTotalL = (urineDailyMl * days) / 1000;

      const solverParams = {
        naBase, naToday, kBase, kToday, tbwBase,
        inNaTotal, inKTotal, vUrineTotalL, giRate
      };
      const altIoParams = {
        naBase, naToday, kBase, kToday, tbwBase,
        inNaTotal, inKTotal, vUrineTotalL: (measuredUrineDailyMl * days) / 1000, giRate
      };
      const altZeroUrineL = (Math.max(100, totalInDailyMl - insensibleDailyMl - stoolDailyMl) * days) / 1000;
      const altZeroParams = {
        naBase, naToday, kBase, kToday, tbwBase,
        inNaTotal, inKTotal, vUrineTotalL: useWeightDelta ? altZeroUrineL : vUrineTotalL, giRate
      };

      const mainSol = solveReverseElectrolytes(solverParams, deltaVL);
      const altIoSol = solveReverseElectrolytes(altIoParams, deltaVioL);
      const altZeroSol = solveReverseElectrolytes(altZeroParams, 0);

      const dailyUrineNa = mainSol.estUNa * (urineDailyMl / 1000);
      const dailyUrineK = mainSol.estUK * (urineDailyMl / 1000);
      const dailyNaBalance = inDailyNaMeq - dailyUrineNa;

      // 尿細管指標
      const crCoef = isMale ? 0.20 : 0.17;
      const baseDailyCrMg = Math.max(300, (140 - age) * crCoef * weightBase);
      const crDailyRise = Math.max(0, (crToday - crBase) / days);
      const akiFactor = clamp(1.0 - crDailyRise * 0.45, 0.45, 1.0);
      const estDailyCrMg = baseDailyCrMg * akiFactor;
      const estUCrMgDl = Math.max(10, estDailyCrMg / (urineDailyMl / 100));

      const estFeNa = clamp((mainSol.estUNa * crToday) / (naToday * estUCrMgDl) * 100, 0.01, 35.0);
      const estFeK = clamp((mainSol.estUK * crToday) / (kToday * estUCrMgDl) * 100, 0.1, 150.0);
      const estUKCrRatio = (mainSol.estUK * 100) / estUCrMgDl;

      // 予想尿浸透圧 ＆ 予想尿比重
      const dailyUreaMmol = dietKey === "npo" || dietPct === 0
        ? 120
        : 120 + (diet.ureaDaily - 120) * Math.min(1.2, dietPct);
      const uUreaConc = dailyUreaMmol / (urineDailyMl / 1000);
      const estUOsm = 2 * (mainSol.estUNa + mainSol.estUK) + uUreaConc;
      const predictedSg = clamp(1.0 + estUOsm / 35000, 1.001, 1.035);

      const estPOsm = 2 * naToday + bunToday / 2.8 + 5.5;
      const isPhysioUnreliableUNa = mainSol.estUNa > 300 || estUOsm > 1200;
      const isOliguricOverloadUnreliable = isPhysioUnreliableUNa && (deltaVMl >= 800 || effectiveWeightDiffKg >= 0.8 || urineDailyMl < 500);
      const isNonOliguricHighUNa = isPhysioUnreliableUNa && !isOliguricOverloadUnreliable;
      const isTtkgValid = estUOsm > estPOsm && mainSol.estUNa >= 25;
      const estTtkg = isTtkgValid
        ? clamp((mainSol.estUK / kToday) / (estUOsm / estPOsm), 0.5, 20.0)
        : null;

      // Edelman K→Na 上昇目安（K 40 mEq保持あたり）
      const naRisePer40K = (1.11 * 40) / tbwBase;

      // Next 24h 定量シミュレーション
      const nextDeltaVL = deltaVDailyMl / 1000;
      const nextTbw = Math.max(8.0, mainSol.tbwToday + nextDeltaVL);
      const nextDeltaNaKDaily = (inDailyNaMeq + inDailyKMeq) - (dailyUrineNa + dailyUrineK);
      const nextNa24 = ((naToday + 25.6) * mainSol.tbwToday + 1.11 * nextDeltaNaKDaily) / nextTbw - 25.6;
      const nextDeltaNa24 = nextNa24 - naToday;

      const nextDailyKNet = inDailyKMeq * (1 - giRate - 0.10) - dailyUrineK;
      const nextK24 = clamp(kToday + nextDailyKNet / (mainSol.tbwToday * 4.0), 1.8, 8.5);

      const deltaNa = naToday - naBase;
      const rateNa = deltaNa / days;
      const deltaK = kToday - kBase;
      const rateK = deltaK / days;

      return {
        days, bodyType, isMale, age, height, weightBase, weightToday, weightDiffKg,
        tbwBase, tbwToday: mainSol.tbwToday, tbwMethod,
        naBase, naToday, deltaNa, rateNa,
        kBase, kToday, deltaK, rateK,
        crBase, crToday, egfrBase, egfrToday, bunToday, bunCrRatio, uaToday,
        ivDaily, diet, dietKey, dietPct, dietDailyWaterMl, dietDailyNaMeq, dietDailyKMeq,
        drinkDailyMl, oralDailyWaterMl, totalInDailyMl, totalInPeriodMl,
        inDailyNaMeq, inDailyKMeq, inNaTotal, inKTotal,
        urineDailyMl, measuredUrineDailyMl, rawPredictedUrineDailyMl, isUrineInconsistent,
        predictedWeightToday, effectiveWeightDiffKg,
        insensibleDailyMl, stoolDailyMl, totalOutDailyMl, totalOutPeriodMl,
        deltaVioL, deltaVwtL, useWeightDelta, deltaVL, deltaVMl, deltaVDailyMl, wtIoGapMl,
        giRate, mainSol, altIoSol, altZeroSol,
        estUNa: mainSol.estUNa,
        estUK: mainSol.estUK,
        estUNaK: mainSol.estUNaK,
        simpleUKConc: mainSol.simpleUKConc,
        isClipped: mainSol.isClipped,
        deficitMeq: mainSol.deficitMeq,
        dilutionContrib: mainSol.dilutionContrib,
        cationContrib: mainSol.cationContrib,
        deltaBodyNaK: mainSol.deltaBodyNaK,
        dailyUrineNa, dailyUrineK, dailyNaBalance,
        estUCrMgDl, estFeNa, estFeK, estUKCrRatio,
        estUOsm, estPOsm, predictedSg, isTtkgValid, estTtkg, isPhysioUnreliableUNa, isOliguricOverloadUnreliable, isNonOliguricHighUNa,
        naRisePer40K, nextNa24, nextDeltaNa24, nextK24, diuretics
      };
    }

    // =========================================================================
    // 4. STEP 1：Na・K 独立並走トリアージ
    // =========================================================================
    function getNaZone(v) {
      if (v < 135) return "hypo";
      if (v >= 145) return "hyper";
      return "normal";
    }

    function getKZone(v) {
      if (v < 3.5) return "hypo";
      if (v > 5.0) return "hyper";
      return "normal";
    }

    function evaluateNaStep1(r) {
      const zB = getNaZone(r.naBase);
      const zT = getNaZone(r.naToday);
      const rate = r.rateNa;
      const delta = r.deltaNa;
      const d = r.days;
      const zoneJp = { hypo: "低Na", normal: "正常", hyper: "高Na" };
      const transLabel = zoneJp[zB] + " → " + zoneJp[zT];

      if (zB === "hypo" && (zT === "hypo" || zT === "normal")) {
        const transId = zT === "hypo" ? 1 : 2;
        const isOver = rate > 8.0 || (d === 2 && delta > 16) || (d === 3 && delta > 22);
        const isFast = (rate > 6.0 && rate <= 8.0) || (d === 2 && delta >= 15) || (d === 3 && delta >= 19);

        if (isOver) {
          return {
            transId, transLabel, level: "danger", icon: "🔴",
            badge: "過剰補正（緊急・ODSリスク）",
            mode: "B", primaryContext: "HYPO_BRAKE", engineDomain: "hyper",
            isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: true,
            phaseTitle: "低Naからの過剰補正（緊急ブレーキ必須）",
            summary: "上昇速度が安全上限（+8 mEq/L/日 または累積上限）を超過しており、ODSリスクが極めて高い状態です。直ちにNa負荷を中止し、5%ブドウ糖液・DDAVPによる再低下（ブレーキ）を検討してください。"
          };
        }
        if (isFast) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "やや早め（警戒）",
            mode: "B", primaryContext: "HYPO_BRAKE", engineDomain: "hyper",
            isEmergencyBrake: false, isFastOrOver: true, isHypoRelated: true,
            phaseTitle: transId === 2 ? "正常域へ急速到達（減速警戒）" : "低Na補正ペースやや早め（上限付近）",
            summary: "1日あたり " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と安全上限に接近しています。STEP 3の上昇加速3要因に基づきNa負荷を一段階減速し、採血間隔を短縮してください。"
          };
        }
        if (rate > 2.0 && rate <= 6.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 2 ? "適正（補正完了・維持へ移行）" : "適正（標準）",
            mode: "A", primaryContext: "ON_TRACK", engineDomain: "none",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
            phaseTitle: transId === 2 ? "低Na補正完了・維持移行フェーズ" : "低Na適正改善フェーズ（標準）",
            summary: transId === 2
              ? "安全域内の理想ペース（" + fmtSign(rate, 1) + " mEq/L/日）で正常域へ到達しました。オーバーシュート防止のため維持レジメンへギアダウンしてください。"
              : "1日あたり " + fmtSign(rate, 1) + " mEq/L/日と理想ペースで改善しています。現行のNa補正方針は原則維持し、STEP 2の副次課題のみへ対応してください。"
          };
        }
        if (rate >= 1.0 && rate <= 2.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 2 ? "適正（補正完了・維持へ移行）" : "適正（緩徐）",
            mode: "A", primaryContext: "ON_TRACK", engineDomain: "none",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
            phaseTitle: transId === 2 ? "低Na補正完了・維持移行フェーズ" : "低Na適正改善フェーズ（緩徐）",
            summary: transId === 2
              ? "緩やかで安全なペース（" + fmtSign(rate, 1) + " mEq/L/日）で正常域に到達しました。維持方針へ移行してください。"
              : "1日あたり " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と緩徐ですが着実に改善しています。現行のNa補正ベースは原則維持し、STEP 2の抽出課題（K・Cr等）へ対応してください。"
          };
        }
        if (rate >= 0 && rate < 1.0) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "停滞・反応不良",
            mode: "B", primaryContext: "HYPO_CAUSE", engineDomain: "hypo",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
            phaseTitle: "低Na治療停滞（処方見直し要）",
            summary: "変化速度が " + fmtSign(rate, 1) + " mEq/L/日 と改善が頭打ちになっています。STEP 3の低Na 6病態評価に基づき処方を微強化してください。"
          };
        }
        return {
          transId, transLabel, level: "orange", icon: "🟠",
          badge: rate < -2.0 ? "悪化進行（急速）" : "悪化進行",
          mode: "B", primaryContext: "HYPO_CAUSE", engineDomain: "hypo",
          isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
          phaseTitle: "低Na悪化進行（処方転換要）",
          summary: "治療中にもかかわらず " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と低下が進行しています。STEP 3の低Na 6病態判定に基づき処方転換を行ってください。"
        };
      }

      if (zB === "hypo" && zT === "hyper") {
        return {
          transId: 3, transLabel, level: "danger", icon: "🔴",
          badge: "オーバーシュート（緊急）",
          mode: "B", primaryContext: "HYPO_BRAKE", engineDomain: "hyper",
          isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: true,
          phaseTitle: "低Na→高Naオーバーシュート（緊急ブレーキ）",
          summary: "低Naから高Na域（" + r.naToday + " mEq/L）へ飛び出しており、ODSリスクと高Na化が同時発生しています。直ちにNa負荷を中止し自由水置換へ切り替えてください。"
        };
      }

      if (zB === "normal" && zT === "hypo") {
        const isRapid = rate <= -3.0 || delta <= -6;
        const isSevereDrop = rate <= -8.0 || delta <= -10;
        return {
          transId: 4, transLabel, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠",
          badge: isSevereDrop ? "急速新規発症（脳浮腫警戒）" : isRapid ? "急速新規発症" : "新規発症",
          mode: "B", primaryContext: "HYPO_CAUSE", engineDomain: "hypo",
          isEmergencyBrake: false, isFastOrOver: isSevereDrop, isRapidDropAlert: isSevereDrop, isHypoRelated: true,
          phaseTitle: isSevereDrop ? "新規低Na血症の急速発症（脳浮腫警戒）" : isRapid ? "新規低Na血症の急速発症" : "新規低Na血症の発症",
          summary: isSevereDrop
            ? "正常域から低Na域（" + r.naToday + " mEq/L）へ 1日 " + fmtSign(rate, 1) + " mEq/L と急速に低下しています。脳浮腫リスクに警戒しつつ、STEP 3の低Na 6病態エンジンで原因（SIAD・副腎不全・心不全等）を特定してください。"
            : "正常域から低Na域（" + r.naToday + " mEq/L）へ低下しました。STEP 3の低Na 6病態エンジンで原因を特定し、補液組成を修正してください。"
        };
      }

      if (zB === "normal" && zT === "normal") {
        if (Math.abs(rate) <= 2.0 && Math.abs(delta) <= 4) {
          return {
            transId: 5, transLabel, level: "ok", icon: "🟢",
            badge: "正常域安定",
            mode: "A", primaryContext: "ON_TRACK", engineDomain: "none",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "正常Na域の安定維持フェーズ",
            summary: "血清Naは正常範囲内（" + r.naBase + " → " + r.naToday + " mEq/L）で安定しています。STEP 2でK・腎機能・体液収支の潜在課題を確認してください。"
          };
        }
        if (rate > 2.0 || delta >= 5) {
          return {
            transId: 5, transLabel, level: "warn", icon: "🟡",
            badge: "高Na予備軍",
            mode: "B", primaryContext: "HYPER_CAUSE", engineDomain: "hyper",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "正常域内の上昇トレンド（高Na移行警戒）",
            summary: "正常域内ですが " + fmtSign(delta, 0) + " mEq/L（" + fmtSign(rate, 1) + "/日）の上昇トレンドです。高Na移行を防ぐため水分・Na負荷を確認してください。"
          };
        }
        return {
          transId: 5, transLabel, level: "warn", icon: "🟡",
          badge: "低Na予備軍",
          mode: "B", primaryContext: "HYPO_CAUSE", engineDomain: "hypo",
          isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
          phaseTitle: "正常域内の下降トレンド（低Na移行警戒）",
          summary: "正常域内ですが " + fmtSign(delta, 0) + " mEq/L（" + fmtSign(rate, 1) + "/日）の下降トレンドです。低Na移行を防ぐため自由水・塩類収支を確認してください。"
        };
      }

      if (zB === "normal" && zT === "hyper") {
        const isRapid = rate >= 3.0 || delta >= 6;
        return {
          transId: 6, transLabel, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠",
          badge: isRapid ? "急速新規発症" : "新規発症",
          mode: "B", primaryContext: "HYPER_CAUSE", engineDomain: "hyper",
          isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
          phaseTitle: isRapid ? "新規高Na血症の急速発症" : "新規高Na血症の発症",
          summary: "正常域から高Na域（" + r.naToday + " mEq/L）へ上昇しました。STEP 3の高Na 4病態エンジンで主因を特定し介入を開始してください。"
        };
      }

      if (zB === "hyper" && (zT === "hyper" || zT === "normal")) {
        const transId = zT === "hyper" ? 7 : 8;
        const isOver = rate < -10.0 || (d === 2 && delta < -20) || (d === 3 && delta < -26);
        const isFast = (rate >= -10.0 && rate < -8.0) || (d === 2 && delta <= -17) || (d === 3 && delta <= -23);

        if (isOver) {
          return {
            transId, transLabel, level: "danger", icon: "🔴",
            badge: "過剰補正（緊急・脳浮腫リスク）",
            mode: "B", primaryContext: "HYPER_BRAKE", engineDomain: "hyper_brake",
            isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: false,
            phaseTitle: "高Naからの急速低下（脳浮腫警戒・ブレーキ必須）",
            summary: "低下速度が慢性高Naの安全上限（-10 mEq/L/日超または累積上限超）に達しており脳浮腫リスクがあります。STEP 3の低下加速3要因に基づき低下へブレーキをかけてください（※急性発症が明確なら急速補正も許容）。"
          };
        }
        if (isFast) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "やや早め（脳浮腫警戒）",
            mode: "B", primaryContext: "HYPER_BRAKE", engineDomain: "hyper_brake",
            isEmergencyBrake: false, isFastOrOver: true, isHypoRelated: false,
            phaseTitle: "高Na低下ペースやや早め（慢性高Na上限付近）",
            summary: "低下速度が " + fmtSign(rate, 1) + " mEq/L/日 と慢性高Naの安全上限付近です。STEP 3の低下加速3要因（自由水過剰 vs 脱塩加速 vs 尿濃縮回復）に応じて減速調整してください（※発症48時間以内の急性高Naなら許容）。"
          };
        }
        if (rate >= -8.0 && rate < -2.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 8 ? "適正（補正完了・維持へ移行）" : "適正（標準）",
            mode: "A", primaryContext: "ON_TRACK", engineDomain: "none",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: transId === 8 ? "高Na補正完了・維持移行フェーズ" : "高Na適正改善フェーズ（標準）",
            summary: "1日あたり " + fmtSign(rate, 1) + " mEq/L/日と安全な標準ペースで低下しています。現行方針を維持（正常到達時はギアダウン）してください。"
          };
        }
        if (rate >= -2.0 && rate <= -1.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 8 ? "適正（補正完了・維持へ移行）" : "適正（緩徐）",
            mode: "A", primaryContext: "ON_TRACK", engineDomain: "none",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "高Na適正改善フェーズ（緩徐）",
            summary: "緩やかなペース（" + fmtSign(rate, 1) + " mEq/L/日）で順調に低下しています。原則維持としてください。"
          };
        }
        if (rate > -1.0 && rate <= 0) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "停滞・反応不良",
            mode: "B", primaryContext: "HYPER_CAUSE", engineDomain: "hyper",
            isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "高Na治療停滞（自由水不足・処方見直し要）",
            summary: "低下速度が " + fmtSign(rate, 1) + " mEq/L/日 と反応が鈍化しています。STEP 3の高Na 4病態評価に基づき自由水補充量を強化してください。"
          };
        }
        return {
          transId, transLabel, level: "orange", icon: "🟠",
          badge: rate > 2.0 ? "悪化進行（急速）" : "悪化進行",
          mode: "B", primaryContext: "HYPER_CAUSE", engineDomain: "hyper",
          isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
          phaseTitle: "高Na悪化進行（処方見直し要）",
          summary: "治療中にもかかわらず " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と高Naが進行しています。STEP 3の高Na 4病態評価に基づき処方を見直してください。"
        };
      }

      // 遷移 #9：境界高Na (145〜147) からの低Na転落 → HYPO_CAUSE (低Na 6病態正面起動＋急速低下脳浮腫警戒)
      if (r.naBase <= 147) {
        return {
          transId: 9, transLabel, level: "danger", icon: "🔴",
          badge: "境界高Na→低Na急速発症（脳浮腫警戒）",
          mode: "B", primaryContext: "HYPO_CAUSE", engineDomain: "hypo",
          isEmergencyBrake: false, isFastOrOver: true, isRapidDropAlert: true, isHypoRelated: true,
          phaseTitle: "境界高Naからの低Na急速新規発症（原因探索＋脳浮腫警戒）",
          summary: "正常上限〜境界高Na（" + r.naBase + " mEq/L）から低Na域（" + r.naToday + " mEq/L）へ " + fmtSign(rate, 1) + " mEq/L/日 と急速に転落しています。急性低Naに伴う脳浮腫に厳重警戒しつつ、STEP 3の低Na 6病態（SIAD・副腎不全・CKD/心不全等）で原因を正面から鑑別してください。"
        };
      }

      // 明確な高Na (>=148) からの低Na飛び出し → HYPER_BRAKE（緊急ブレーキ最優先）＋低Na背景補助鑑別を併記
      return {
        transId: 9, transLabel, level: "danger", icon: "🔴",
        badge: "オーバーシュート（緊急・脳浮腫警戒）",
        mode: "B", primaryContext: "HYPER_BRAKE", engineDomain: "hyper_brake",
        isEmergencyBrake: true, isFastOrOver: true, isRapidDropAlert: true, needsHypoSubEval: true, isHypoRelated: true,
        phaseTitle: "高Na→低Naオーバーシュート（緊急ブレーキ＋低Na背景鑑別）",
        summary: "高Na（" + r.naBase + " mEq/L）から低Na域（" + r.naToday + " mEq/L）へ過剰に低下しています。直ちに自由水・低張液投与を中止して脳浮腫兆候を厳重観察しつつ、STEP 3の補助鑑別（SIAD・副腎不全等）も確認してください。"
      };
    }

    function evaluateKStep1(r) {
      const zB = getKZone(r.kBase);
      const zT = getKZone(r.kToday);
      const rate = r.rateK;
      const delta = r.deltaK;
      const kT = r.kToday;
      const zoneJp = { hypo: "低K", normal: "正常", hyper: "高K" };
      const transLabel = zoneJp[zB] + " → " + zoneJp[zT];

      let base = null;
      if (zB === "hypo" && zT === "hypo") {
        if (rate >= 1.0) base = { transId: 1, level: "warn", icon: "🟡", badge: "急速上昇（過剰補充注意）", isStallOrWorsen: false, summary: "K上昇が急速（" + fmtSign(rate, 2) + "/日）です。高Kへの飛び出しに注意してください。" };
        else if (rate >= 0.2) base = { transId: 1, level: "ok", icon: "🟢", badge: "適正改善中", isStallOrWorsen: false, summary: "低Kから順調に改善しています（" + fmtSign(rate, 2) + " mEq/L/日）。現行のK補充方針を継続してください。" };
        else if (rate >= 0) base = { transId: 1, level: "warn", icon: "🟡", badge: "停滞・反応不良", isStallOrWorsen: true, summary: "低Kの改善が停滞（" + fmtSign(rate, 2) + "/日）しています。腎性K喪失や低Mg血症を検索しK補充を強化してください。" };
        else base = { transId: 1, level: "orange", icon: "🟠", badge: "悪化進行", isStallOrWorsen: true, summary: "低K域でさらに低下（" + fmtSign(delta, 1) + " mEq/L）が進行しています。K補充の増量と喪失原因の是正が必要です。" };
      } else if (zB === "hypo" && zT === "normal") {
        if (kT >= 4.6 && rate >= 0.8) base = { transId: 2, level: "warn", icon: "🟡", badge: "高K化予兆（急到達）", isStallOrWorsen: false, summary: "急速に正常高値（" + kT.toFixed(1) + " mEq/L）へ到達しました。K補充を減量・中止してください。" };
        else base = { transId: 2, level: "ok", icon: "🟢", badge: "補正完了（維持へ移行）", isStallOrWorsen: false, summary: "低Kから正常域へ安全に到達しました。維持量へギアダウンしてください。" };
      } else if (zB === "hypo" && zT === "hyper") {
        base = { transId: 3, level: "danger", icon: "🔴", badge: "オーバーシュート（K補充中止）", isStallOrWorsen: true, summary: "低Kから高K域（" + kT.toFixed(1) + " mEq/L）へ飛び出しました。直ちにすべてのK補充・K含有輸液を中止してください。" };
      } else if (zB === "normal" && zT === "hypo") {
        const isRapid = rate <= -0.5 || kT < 3.0;
        base = { transId: 4, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠", badge: isRapid ? "急速な低K新規発症" : "低K新規発症", isStallOrWorsen: true, summary: "正常域から低K（" + kT.toFixed(1) + " mEq/L）へ低下しました。腎性喪失か腎外性/シフトかを鑑別しK補充を開始してください。" };
      } else if (zB === "normal" && zT === "normal") {
        if (Math.abs(rate) < 0.5 && Math.abs(delta) < 0.8) base = { transId: 5, level: "ok", icon: "🟢", badge: "正常域安定", isStallOrWorsen: false, summary: "血清Kは正常範囲内（" + r.kBase.toFixed(1) + " → " + kT.toFixed(1) + " mEq/L）で安定しています。" };
        else if (rate >= 0.5 || delta >= 0.8) base = { transId: 5, level: "warn", icon: "🟡", badge: "高K化トレンド", isStallOrWorsen: false, summary: "正常域内ですが上昇トレンド（" + fmtSign(delta, 1) + "）です。K負荷・RAS阻害薬・Cr悪化・乏尿を点検してください。" };
        else base = { transId: 5, level: "warn", icon: "🟡", badge: "低K化トレンド", isStallOrWorsen: false, summary: "正常域内ですが下降トレンド（" + fmtSign(delta, 1) + "）です。利尿薬・U-K増加・消化管喪失を点検してください。" };
      } else if (zB === "normal" && zT === "hyper") {
        const isRapid = rate >= 0.5 || kT >= 5.5;
        base = { transId: 6, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠", badge: isRapid ? "急速な高K新規発症" : "高K新規発症", isStallOrWorsen: true, summary: "正常域から高K（" + kT.toFixed(1) + " mEq/L）へ上昇しました。K含有輸液を中止し腎性K排泄障害・薬剤を確認してください。" };
      } else if (zB === "hyper" && zT === "hyper") {
        if (rate <= -1.0) base = { transId: 7, level: "warn", icon: "🟡", badge: "急速低下（低K転落注意）", isStallOrWorsen: false, summary: "K低下が急速（" + fmtSign(rate, 2) + "/日）です。リバウンド低Kを防ぐためGI療法・利尿薬を調整してください。" };
        else if (rate <= -0.2) base = { transId: 7, level: "ok", icon: "🟢", badge: "適正改善中", isStallOrWorsen: false, summary: "高Kから順調に低下しています（" + fmtSign(rate, 2) + "/日）。現行の降K管理を継続してください。" };
        else if (rate <= 0) base = { transId: 7, level: "warn", icon: "🟡", badge: "停滞・反応不良", isStallOrWorsen: true, summary: "高Kの低下が停滞しています。K制限徹底と排泄促進を強化してください。" };
        else base = { transId: 7, level: "danger", icon: "🔴", badge: "悪化進行", isStallOrWorsen: true, summary: "高K域でさらに上昇（" + fmtSign(delta, 1) + " mEq/L）しています。心電図確認と緊急降K処置・AKI評価を行ってください。" };
      } else if (zB === "hyper" && zT === "normal") {
        if (kT <= 3.8 && rate <= -0.8) base = { transId: 8, level: "warn", icon: "🟡", badge: "低K転落予兆（急到達）", isStallOrWorsen: false, summary: "急速に正常低値（" + kT.toFixed(1) + " mEq/L）へ到達しました。降K処置を速やかに減量/中止してください。" };
        else base = { transId: 8, level: "ok", icon: "🟢", badge: "補正完了（降K処置減量）", isStallOrWorsen: false, summary: "高Kから正常域へ安全に到達しました。降K処置を緩め維持方針へ移行してください。" };
      } else {
        base = { transId: 9, level: "danger", icon: "🔴", badge: "オーバーシュート（降K中止）", isStallOrWorsen: true, summary: "高Kから低K域（" + kT.toFixed(1) + " mEq/L）へ落ち込みました。直ちに降K処置を中止し必要に応じK補充を検討してください。" };
      }

      if (kT <= 2.5 || kT >= 6.0) {
        return {
          ...base, transLabel, level: "danger", icon: "🔴",
          badge: "緊急（致死的不整脈リスク：S-K " + kT.toFixed(1) + "）",
          isOverride: true,
          summary: "本日 S-K が危険域（" + kT.toFixed(1) + " mEq/L）にあるため最優先で緊急対応が必要です。直ちに心電図モニターを装着し緊急処置を行ってください。"
        };
      }
      if ((kT >= 2.6 && kT <= 2.9) || (kT >= 5.5 && kT <= 5.9)) {
        const escalate = base.isStallOrWorsen;
        return {
          ...base, transLabel,
          level: escalate ? "danger" : "orange",
          icon: escalate ? "🔴" : "🟠",
          badge: escalate ? "緊急昇格（高リスク域で停滞/悪化）" : "厳重警戒（高リスク域残存）",
          isOverride: true,
          summary: escalate
            ? "高リスク域（" + kT.toFixed(1) + " mEq/L）のまま停滞・悪化しており危険です。心電図監視のもと直ちに積極的介入へ切り替えてください。"
            : "改善方向ですが依然として高リスク域（" + kT.toFixed(1) + " mEq/L）に残存しています。心電図確認と厳重監視を継続してください。"
        };
      }
      return { ...base, transLabel, isOverride: false };
    }

    // =========================================================================
    // 5. 原発性副腎不全・連続スコアリングヘルパー ＆ STEP 2 文脈連動監視レーダー
    // =========================================================================
    function computePrimaryAdrenalScore(r) {
      const diu = r.diuretics || { thiazide: false, loop: false, mra: false, vaptan: false, any: false, labels: [] };
      const deltaK = r.deltaK;
      const rateK = r.rateK;
      const crDiff = r.crToday - r.crBase;
      const hasRenalKLoss = r.kToday < 3.5 && (r.estUKCrRatio > 15 || r.dailyUrineK > 20 || r.estUK > 20);
      const hasStrongMask = r.stoolDailyMl >= 300 || diu.thiazide || diu.loop;
      const hasLowIntake = r.dietKey === "npo" || r.dietPct <= 0.4;

      const trigHighK = r.kToday >= 4.8 || (deltaK >= 0.3 && r.kToday >= 4.5);
      const trigRapidKRise = !trigHighK && r.kToday >= 3.5 && (rateK >= 0.4 || deltaK >= 0.5);
      const trigNaLoss = !r.isOliguricOverloadUnreliable && (r.estUNa >= 30 || r.estFeNa >= 1.0);
      const trigKRetainClassic = !r.isOliguricOverloadUnreliable && ((r.isTtkgValid && r.estTtkg < 5.0) || (!r.isTtkgValid && (r.estUK < 25 || r.estFeK < 10)));
      const isClassicDissociation = trigHighK && trigNaLoss && trigKRetainClassic;

      // 腎性K排泄低下サイン（非乏尿高U-Na時は上限キャップ付きで維持／乏尿溢水異常時のみ遮断）
      const hasLowKExcretion = !r.isOliguricOverloadUnreliable && (
        (r.isTtkgValid && r.estTtkg < 5.0 && (r.kToday >= 4.0 || r.estFeK < 8.0 || trigRapidKRise)) ||
        (r.estFeK < 8.0 && (r.kToday >= 4.0 || trigRapidKRise)) ||
        (r.estUK < 20 && (r.kToday >= 4.0 || trigRapidKRise))
      );

      // 基礎点 12（高K欠如のみで除外しない連続モデル）
      let s = 12;
      const reasons = [];

      // 1. 腎性Na排泄（乏尿・溢水による誤差爆発のみ遮断、非乏尿高U-Naは通常高値相当で評価）
      if (r.isOliguricOverloadUnreliable) {
        reasons.push("【参考外】乏尿・溢水下の逆算U-Na異常高値（" + r.estUNa.toFixed(0) + "）のためNa排泄加点を遮断");
      } else if (r.isNonOliguricHighUNa) {
        s += 16;
        reasons.push("非乏尿下での高Na排泄持続（逆算U-Na " + r.estUNa.toFixed(0) + "：上限キャップ評価・実測U-Na確認要）");
      } else if (r.estUNa >= 30) {
        s += 16;
        if (r.estFeNa >= 1.0) {
          s += 4;
          reasons.push("腎性Na排泄持続（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L / FENa " + r.estFeNa.toFixed(2) + "%）");
        } else {
          reasons.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（≥ 30：Na排泄持続）");
        }
      } else if (r.estUNa >= 20) {
        s += 8;
        reasons.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（中間域）");
      } else if (r.kToday >= 4.5 && hasLowKExcretion) {
        s -= 6;
        reasons.push("推定U-Na " + r.estUNa.toFixed(0) + "（<20だが高K・K排泄低下を伴うため偽低U-Naを考慮し減点緩和）");
      } else {
        s -= 20;
        reasons.push("【減点】強いNa保持（U-Na " + r.estUNa.toFixed(0) + " < 20）はアルドステロン作用保持を示唆");
      }

      // 2. S-K 連続評価 ＋ Na低下×K急上昇の解離加点
      if (r.kToday >= 5.2) {
        s += 28;
        reasons.push("高K血症（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " mEq/L）");
      } else if (trigHighK) {
        s += 22;
        reasons.push("高K・上昇トレンド（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " mEq/L）");
      } else if (trigRapidKRise) {
        s += 16;
        reasons.push("Na低下と逆行するK急上昇トレンド（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / " + fmtSign(rateK, 2) + "/日：K貯留シフト示唆）");
      } else if (r.kToday >= 4.2) {
        s += 10;
        reasons.push("正常高値K（S-K " + r.kToday.toFixed(1) + "：早期・非典型な副腎不全は否定不能）");
      } else if (r.kToday >= 3.5) {
        s += 4;
        reasons.push("正常K域（S-K " + r.kToday.toFixed(1) + "：高K欠如のみで副腎不全は完全除外不可）");
      } else {
        s -= hasStrongMask ? 6 : 16;
        reasons.push(hasStrongMask
          ? "低K（" + r.kToday.toFixed(1) + "）だが下痢・利尿薬によるK喪失マスクの可能性あり"
          : "【減点】低K血症（" + r.kToday.toFixed(1) + "）は低アルドステロンと逆方向");
      }

      // 3. 腎性K排泄低下サイン
      if (hasLowKExcretion) {
        s += (r.kToday >= 4.8 || trigRapidKRise) ? 16 : 12;
        reasons.push("腎性K排泄の鈍化（" + (r.isTtkgValid && r.estTtkg < 5.0 ? "TTKG " + r.estTtkg.toFixed(1) + " < 5.0 / " : "") + "FEK " + r.estFeK.toFixed(1) + "% / U-K " + r.estUK.toFixed(0) + "）");
      } else if (hasRenalKLoss) {
        s -= 12;
        reasons.push("【減点】腎性K喪失あり（アルドステロン亢進・尿細管喪失側）");
      }

      // 4. 体液量・腎前性指標
      if (r.bunCrRatio >= 20) { s += 7; reasons.push("BUN/Cr比上昇（" + r.bunCrRatio.toFixed(1) + "）"); }
      if (crDiff >= 0.15) { s += 6; reasons.push("Cr軽度上昇（" + fmtSign(crDiff, 2) + "）"); }
      if (r.effectiveWeightDiffKg <= -0.5 || r.deltaVMl <= -300) {
        s += 10;
        reasons.push("脱水・マイナス収支（" + fmtSign(r.deltaVMl, 0) + " mL）");
      } else if (r.deltaVMl >= 1000 || r.effectiveWeightDiffKg >= 1.0) {
        s -= 24;
        reasons.push("【大減点】明確な体液過剰（+" + r.deltaVMl + " mL）は原発性副腎不全より心不全/浮腫/CKD寄り");
      } else if (r.deltaVMl >= 400 || r.effectiveWeightDiffKg >= 0.4) {
        s -= 4;
      }

      // 5. Kマスク因子補正
      const maskLabels = [];
      if (r.stoolDailyMl >= 300) maskLabels.push("下痢・排便ロス(" + r.stoolDailyMl + "mL)");
      if (diu.thiazide) maskLabels.push("サイアザイド");
      if (diu.loop) maskLabels.push("ループ利尿薬");
      if (hasLowIntake) maskLabels.push(r.dietKey === "npo" ? "絶食" : "食事低下(" + Math.round(r.dietPct * 100) + "%)");

      if (r.kToday < 4.8 && (r.estUNa >= 30 || r.isNonOliguricHighUNa)) {
        if (hasStrongMask) {
          s += 8;
          reasons.push("【Kマスク補正】" + maskLabels.join("・") + "により高Kが隠されている可能性");
        } else if (hasLowIntake) {
          s += 4;
          reasons.push("【Kマスク考慮】" + maskLabels.join("・") + "によりK上昇が目立ちにくい背景");
        }
      }

      // 6. 腎機能・MRA修飾
      if (r.egfrToday < 20) {
        s -= 18;
        reasons.push("高度CKD（eGFR " + r.egfrToday.toFixed(1) + "）による高K・Na排泄修飾あり");
      } else if (r.egfrToday >= 30 && r.kToday >= 4.8) {
        s += 6;
        reasons.push("eGFR " + r.egfrToday.toFixed(1) + "（高度腎不全単独では説明しにくい高K）");
      }

      if (diu.mra && r.kToday >= 4.5 && r.estUNa >= 30) {
        s = Math.max(s, 62);
        reasons.unshift("【MRA併用中】スピロノラクトン等の薬理作用が最有力だが、副腎不全の合併も除外要");
      }

      return {
        score: clamp(s, 5, 98),
        reasons,
        isClassicDissociation,
        trigRapidKRise,
        hasLowKExcretion,
        maskLabels
      };
    }

    function extractStep2Issues(r, naS1, kS1) {
      const issues = [];
      const rankMap = { danger: 1, orange: 2, warn: 3 };
      const ctx = naS1.primaryContext;
      const diu = r.diuretics || { thiazide: false, loop: false, mra: false, vaptan: false, any: false, labels: [] };

      // ① 過補正・フェーズ転換予兆（急速低下・脳浮腫警戒を含む）
      if (naS1.isEmergencyBrake || naS1.isRapidDropAlert) {
        issues.push({
          sev: "danger", radar: "① Na軌道・過補正／脳浮腫警戒", blockKey: "na",
          title: "🚨 " + naS1.badge + "（累積 " + fmtSign(r.deltaNa, 0) + " mEq/L / " + fmtSign(r.rateNa, 1) + "/日）",
          body: naS1.summary
        });
      }
      if (r.naBase <= 120) {
        issues.push({
          sev: naS1.isFastOrOver ? "danger" : "orange", radar: "① Na軌道・過補正予兆", blockKey: "na",
          title: "重度慢性低Na血症ベース（基準日 S-Na " + r.naBase + " mEq/L）：ODS最高リスク群",
          body: "基準日 S-Na が 120 mEq/L 以下であるため、<strong>わずかな補正加速や水利尿転換でもODSをきたす最高リスク群</strong>と予想されます。上昇目標を +4〜+6 mEq/L/日 以内に厳格管理し、4〜6時間ごとの採血フォローを推奨します。"
        });
      }
      if (naS1.isHypoRelated && r.rateNa > 0 && (r.predictedSg < 1.006 || r.estUNaK < 60)) {
        issues.push({
          sev: naS1.isFastOrOver ? "danger" : "warn", radar: "① Na軌道・過補正予兆", blockKey: "urine",
          title: "尿の希釈化・水利尿の予兆（予想SG " + r.predictedSg.toFixed(3) + " / 推定U-Na+K " + r.estUNaK.toFixed(0) + " mEq/L）",
          body: "尿の濃縮が解けて希釈尿へ傾いているため、<strong>明日以降にADH分泌停止（水利尿）による急激な過補正へ転換するリスクが予想されます</strong>。時間尿量の急増（&gt;100 mL/hr）と実測尿比重低下に注意し、5%ブドウ糖液へ切り替えられる体制を推奨します。"
        });
      }

      // ★ ⑥ 原発性副腎不全・低アルドステロン症レーダー（低Na文脈および高Na→低Na転落時にも稼働）
      if (ctx === "HYPO_CAUSE" || (ctx === "ON_TRACK" && r.naToday < 135) || (ctx === "HYPER_BRAKE" && r.naToday < 135)) {
        const adr = computePrimaryAdrenalScore(r);
        if (adr.isClassicDissociation) {
          const isSevereAdrenal = r.kToday >= 5.5 || r.naToday < 125 || r.deltaVMl <= -500 || r.effectiveWeightDiffKg <= -0.5;
          if (diu.mra) {
            issues.push({
              sev: isSevereAdrenal ? "danger" : "orange", radar: "⑥ 副腎不全・MRA解離レーダー", blockKey: "k",
              title: "Na喪失×K貯留の解離パターン（MRA作用が最有力・原発性副腎不全も除外要）",
              body: "低Na・高K傾向（S-K " + r.kToday.toFixed(1) + "）に対し、推定U-Na " + r.estUNa.toFixed(0) + " mEq/Lと腎性Na喪失がある一方、" + (r.isTtkgValid ? "TTKG " + r.estTtkg.toFixed(1) : "推定U-K " + r.estUK.toFixed(0) + " mEq/L") + "とK排泄が抑制されています。<strong>MRA（スピロノラクトン等）の薬理作用が第一原因ですが、原発性副腎不全の合併も否定できないため</strong>、MRA中止・生食補充と併せて早朝コルチゾール・ACTH・アルドステロン評価を推奨します。"
            });
          } else {
            issues.push({
              sev: isSevereAdrenal ? "danger" : "orange", radar: "⑥ 原発性副腎不全レーダー", blockKey: "k",
              title: "⚠️ 原発性副腎不全・低アルドステロン症を強く示唆（Na喪失×K貯留の解離）",
              body: "低Na下で腎性Na喪失（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L・FENa " + r.estFeNa.toFixed(2) + "%）があるにもかかわらず、S-K " + r.kToday.toFixed(1) + " mEq/Lと上昇し" + (r.isTtkgValid ? "TTKG " + r.estTtkg.toFixed(1) + " (&lt;5.0)" : "推定U-K " + r.estUK.toFixed(0) + " mEq/L") + "とK排泄が低下しています。<strong>水制限は循環虚脱（副腎クリーゼ）を招くため禁忌です。</strong>直ちに早朝コルチゾール・ACTH・レニン・アルドステロンを測定し、生理食塩液補充および疑い・確定時のヒドロコルチゾン投与を検討してください。"
            });
          }
        } else if ((ctx === "HYPO_CAUSE" || (ctx === "HYPER_BRAKE" && r.naToday < 135)) && adr.score >= 45) {
          const isRapidKStrong = adr.trigRapidKRise && adr.score >= 65;
          issues.push({
            sev: isRapidKStrong ? "orange" : "warn",
            radar: isRapidKStrong ? "⑥ 副腎不全（Na低下×K急上昇）" : "⑥ 副腎不全（非典型・除外推奨）",
            blockKey: "k",
            title: isRapidKStrong
              ? "Na急落と逆行するK上昇・K排泄低下：原発性/続発性副腎不全を強く鑑別（適合度 " + adr.score + "%）"
              : "高Kを欠く早期・非典型な副腎不全／低アルドステロン症を除外不能（適合度 " + adr.score + "%）",
            body: "明確な高K血症には達していませんが（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " mEq/L）、" +
              (adr.trigRapidKRise ? "<strong>Na低下と逆行するK急上昇トレンド（" + fmtSign(r.rateK, 2) + "/日）</strong>と" : "") +
              (adr.hasLowKExcretion ? "<strong>腎性K排泄の鈍化（" + (r.isTtkgValid ? "TTKG " + r.estTtkg.toFixed(1) + " / " : "") + "FEK " + r.estFeK.toFixed(1) + "%）</strong>" : "腎性Na排泄持続") +
              (adr.maskLabels.length ? "およびK上昇をマスクし得る背景（" + adr.maskLabels.join("・") + "）" : "") +
              "があるため、<strong>高K欠如のみで副腎不全を除外せず、早朝コルチゾール・ACTH測定を推奨します。</strong>"
          });
        }
      }

      // ★ 利尿薬影響レーダー
      if (diu.thiazide && (r.naToday < 135 || ctx === "HYPO_CAUSE" || ctx === "HYPO_BRAKE")) {
        issues.push({
          sev: r.naBase < 125 || naS1.isFastOrOver ? "danger" : "orange", radar: "💊 利尿薬影響レーダー", blockKey: "diuretic",
          title: "サイアザイド系利尿薬併用中（薬剤性低Naの最有力要因・中止後の過補正警戒）",
          body: "サイアザイド系は<strong>SIADHの除外基準（最大ピットフォール）</strong>であり、尿中Na・K喪失を伴う低Naの主因となり得ます。<strong>中止後に希釈能が急回復して大量の水利尿・急激な過補正（ODS）が起きやすいため</strong>、中止後24〜48時間は尿量・尿比重・S-Naの頻回監視を推奨します。"
        });
      }
      if (diu.loop && r.estFeNa >= 1.0) {
        issues.push({
          sev: "warn", radar: "💊 利尿薬影響レーダー", blockKey: "diuretic",
          title: "ループ利尿薬併用中：予測FENa（" + r.estFeNa.toFixed(2) + "%）の偽高値に注意",
          body: "ループ利尿薬により尿中Na排泄が強制増加するため、<strong>腎前性脱水があってもFENaが 1%以上（偽高値）となり得ます</strong>。循環ボリューム評価はBUN/Cr比・身体所見・IVC・FEUN（尿素窒素排泄率 &lt;35%）等で補完し、SIADHの確定診断も保留してください。"
        });
      }
      if (diu.vaptan && (ctx === "HYPER_CAUSE" || ctx === "HYPO_BRAKE" || r.rateNa >= 2.0 || r.urineDailyMl >= 2000)) {
        issues.push({
          sev: naS1.isFastOrOver || r.naToday >= 145 ? "danger" : "orange", radar: "💊 利尿薬影響レーダー", blockKey: "diuretic",
          title: "バプタン（トルバプタン）併用中：自由水喪失・過補正（ODS）警戒",
          body: "V2受容体拮抗により強力な水利尿（Aquaresis）が誘導されている状態です。<strong>飲水制限や飲水困難が重なると急速な高Na化・ODSへ直結するため</strong>、口渇に応じた自由飲水の確保、または5%ブドウ糖液による喪失自由水置換とS-Na頻回測定を推奨します。"
        });
      }

      // ② K代謝 ＆ Edelman K→Na連動定量計算
      if (r.kToday < 3.5) {
        const isRenalKLoss = r.estUKCrRatio > 15 || r.dailyUrineK > 20 || r.estUK > 20;
        issues.push({
          sev: kS1.level === "danger" ? "danger" : "orange", radar: "② K代謝レーダー", blockKey: "k",
          title: isRenalKLoss
            ? "腎性カリウム喪失（Renal K Wasting）進行中（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / U-K:Cr比 " + r.estUKCrRatio.toFixed(0) + "）"
            : "腎外性K喪失または細胞内シフトを示唆（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / 推定U-K " + r.estUK.toFixed(0) + "）",
          body: isRenalKLoss
            ? "低K血症下で推定U-K " + r.estUK.toFixed(0) + " mEq/L・U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + " mEq/gCr（日排泄 " + Math.round(r.dailyUrineK) + " mEq/日）と不適切な腎K喪失が続いています。<strong>" + (diu.thiazide || diu.loop ? "併用中の利尿薬（" + diu.labels.join("・") + "）や" : "") + "尿細管障害・低Mg血症が予想されるため</strong>、不整脈に注意し、<strong>KCL 20〜40 mEq/日の追加補充と血清Mg測定を推奨します。</strong>"
            : "低K血症に対し推定U-K " + r.estUK.toFixed(0) + " mEq/Lと腎のK保持は正常です。<strong>消化管喪失（下痢等）や細胞内シフトが予想されるため</strong>、原因精査と適量のK補充を推奨します。"
        });

        if (naS1.isHypoRelated || r.rateNa > 0) {
          const isHighOdsForK = ctx === "HYPO_BRAKE" || r.naBase < 125;
          issues.push({
            sev: isHighOdsForK ? "danger" : "warn", radar: "② Edelman K→Na連動", blockKey: "k",
            title: isHighOdsForK
              ? "⚠️ K補充による意図せぬ過補正（ODS）リスク（K 40 mEq保持 ≒ S-Na +" + r.naRisePer40K.toFixed(1) + " mEq/L）"
              : "K補充に伴うS-Na同時上昇の定量配慮（K 40 mEq保持 ≒ S-Na +" + r.naRisePer40K.toFixed(1) + " mEq/L）",
            body: isHighOdsForK
              ? "Edelmanの法則により、<strong>KCL 40 mEqの体内保持だけで S-Na が約 +" + r.naRisePer40K.toFixed(1) + " mEq/L 追加上昇します</strong>（推算TBW " + r.tbwBase.toFixed(1) + " L）。現在すでに過補正警戒または基準日&lt;125のため、<strong>低K補正と同時にNa負荷減量または5%ブドウ糖液併用によるブレーキ調整が必須</strong>です。"
              : "Edelmanの法則により、<strong>KCL 40 mEqの体内保持だけで S-Na が約 +" + r.naRisePer40K.toFixed(1) + " mEq/L 追加上昇します</strong>（推算TBW " + r.tbwBase.toFixed(1) + " L）。K補充とNa補正を合算したペース配分を意識してください。"
          });
        }
      } else if (r.kToday > 5.0) {
        const isImpaired = r.dailyUrineK < 35 || r.estFeK < 10;
        issues.push({
          sev: kS1.level === "danger" ? "danger" : "orange", radar: "② K代謝レーダー", blockKey: "k",
          title: isImpaired
            ? "腎性カリウム排泄障害（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / 日排泄K " + Math.round(r.dailyUrineK) + " mEq/日）"
            : "高K負荷に対する腎排泄処理上限（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + "）",
          body: "高K血症に対し推定FEK " + r.estFeK.toFixed(1) + "%・日排泄 " + Math.round(r.dailyUrineK) + " mEq/日です。<strong>心電図確認とK含有輸液" + (diu.mra ? "・MRA" : "") + "の即時中止および排便管理を推奨します。</strong>"
        });
      }

      // ③ 腎機能 ＆ 体液ボリューム
      const crDiff = r.crToday - r.crBase;
      const crRatio = r.crToday / r.crBase;
      if (crDiff >= 0.2 || crRatio >= 1.2) {
        const isSevere = crDiff >= 0.3 || crRatio >= 1.5;
        issues.push({
          sev: isSevere ? "orange" : "warn", radar: "③ 腎機能・体液レーダー", blockKey: "renal",
          title: "腎機能の悪化傾向（Cr " + r.crBase.toFixed(2) + " → " + r.crToday.toFixed(2) + " mg/dL / eGFR " + r.egfrToday.toFixed(1) + " / BUN:Cr比 " + r.bunCrRatio.toFixed(1) + "）",
          body: "Cr上昇（" + fmtSign(crDiff, 2) + " mg/dL）を認めます。<strong>潜在的な有効循環血漿量低下（腎前性AKI）または腎毒性薬剤の関与が予想されるため</strong>、過度な水制限を避けつつ循環・薬剤歴の再評価を推奨します。"
        });
      } else if (r.bunCrRatio > 20 && r.bunToday >= 25) {
        issues.push({
          sev: "warn", radar: "③ 腎機能・体液レーダー", blockKey: "renal",
          title: "BUN/Cr比上昇（" + r.bunCrRatio.toFixed(1) + " > 20 / BUN " + r.bunToday + " mg/dL）：潜在的脱水・異化亢進",
          body: "BUN/Cr比が20を超えており、<strong>血管内脱水・腎前性要素または高タンパク異化・高齢CKD背景</strong>の関与に注意してください。"
        });
      }

      if (r.deltaVMl >= 1500 || r.effectiveWeightDiffKg >= 1.5) {
        issues.push({
          sev: "orange", radar: "③ 腎機能・体液レーダー", blockKey: "calib",
          title: "体液過剰・溢水警戒（累積水分収支 +" + r.deltaVMl.toLocaleString() + " mL / " + (r.useWeightDelta ? "実測体重 " : "予測体重 ") + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）",
          body: "水分プラス収支・体重増加が顕著であり、<strong>血管内うっ血・浮腫や希釈性低Naの遷延が予想されるため</strong>、維持輸液の減量と利尿評価を推奨します。"
        });
      } else if (r.deltaVMl <= -1000 || r.effectiveWeightDiffKg <= -1.5) {
        issues.push({
          sev: "orange", radar: "③ 腎機能・体液レーダー", blockKey: "calib",
          title: "脱水進行・循環血液量減少警戒（累積水分収支 " + r.deltaVMl.toLocaleString() + " mL / " + (r.useWeightDelta ? "実測体重 " : "予測体重 ") + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）",
          body: "水分マイナス収支・体重減少が進行しており、<strong>血液濃縮・腎前性AKIが予想されるため</strong>、循環量に応じたボリューム補充を推奨します。"
        });
      }

      if (r.isUrineInconsistent) {
        issues.push({
          sev: "danger", radar: "⑤ 質量保存整合性", blockKey: "urine",
          title: "⚠️ 予測1日尿量の算出不整合（逆算生値 " + Math.round(r.rawPredictedUrineDailyMl).toLocaleString() + " mL/日 < 100 mL/日）",
          body: "入力された実測体重増加（" + fmtSign(r.weightDiffKg, 1) + " kg）が1日総In（" + Math.round(r.totalInDailyMl).toLocaleString() + " mL）− 非腎性ロス（" + Math.round(r.insensibleDailyMl + r.stoolDailyMl).toLocaleString() + " mL）を上回ったため、予測尿量が物理的下限未満になっています。<strong>飲水量の申告漏れ・着衣等による体重測定誤差・無尿/高度乏尿</strong>を確認してください（濃度計算は下限 100 mL/日で仮算定中）。",
          isGapSwitch: true
        });
      } else if (r.urineDailyMl < 500) {
        issues.push({
          sev: "orange", radar: "③ 腎機能・体液レーダー", blockKey: "urine",
          title: "乏尿・AKI警戒（1日平均尿量 " + r.urineDailyMl.toLocaleString() + " mL/日 ＝ " + (r.urineDailyMl / 24).toFixed(1) + " mL/hr）",
          body: "乏尿状態であり、<strong>自由水およびカリウムの排泄遅延による急速な溢水・高K血症が予想されるため</strong>、腎前性・腎後性の鑑別とK含有輸液の中止を推奨します。"
        });
      } else if (r.urineDailyMl > 2500) {
        issues.push({
          sev: "warn", radar: "③ 腎機能・体液レーダー", blockKey: "urine",
          title: "多尿警戒（1日平均尿量 " + r.urineDailyMl.toLocaleString() + " mL/日 ＝ " + (r.urineDailyMl / 24).toFixed(1) + " mL/hr）",
          body: "多尿状態であり、<strong>水利尿または浸透圧利尿に伴い数時間単位で血清Naが急変しやすい状況が予想されるため</strong>、時間尿量に応じたこまめな補液置換を推奨します。"
        });
      }

      // ④ 補液・電解質収支アンバランス（5文脈で厳密にガード）
      if (ctx === "HYPO_CAUSE" && r.ivDaily.hasHypotonic) {
        issues.push({
          sev: "orange", radar: "④ 補液・収支アンバランス", blockKey: "iv",
          title: "低Na悪化・停滞中に低張液（維持液・開始液・5%Tz等）が継続中",
          body: "低Naの改善が得られていない状態で低張液が入り続けており、<strong>自由水負荷またはNa密度不足により低Naがさらに悪化することが予想されるため</strong>、低張液の中止・等張液への見直しを推奨します。"
        });
      }
      if (ctx === "HYPER_BRAKE" && (r.ivDaily.hasHypotonic || r.drinkDailyMl >= 500)) {
        issues.push({
          sev: naS1.isEmergencyBrake ? "danger" : "orange", radar: "④ 高Na減速ブレーキ警戒", blockKey: "iv",
          title: "高Na急速低下中に低張液・自由水負荷が継続中（脳浮腫警戒）",
          body: "低下速度が慢性高Naの安全上限付近（" + fmtSign(r.rateNa, 1) + " mEq/L/日）にある状態で低張液・飲水が続いています。<strong>自由水減量または等張液（フィジオ140・ヴィーンF等）への一部シフトによる減速調整を推奨します</strong>（発症48時間以内の急性高Naが明確なら許容）。"
        });
      }
      if (ctx === "HYPER_CAUSE" && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) {
        issues.push({
          sev: "orange", radar: "④ 補液・収支アンバランス", blockKey: "iv",
          title: "高Na悪化・停滞中に等張液／高Na輸液（生食・リンゲル・3%NaCl等）が継続中",
          body: "高Naが改善していない状況で高Na密度の輸液が継続しているため、<strong>さらなる高Na進行が予想されます</strong>。循環が保たれていれば5%ブドウ糖液等への切り替えを推奨します。"
        });
      }
      if (ctx === "HYPO_BRAKE" && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) {
        issues.push({
          sev: naS1.isEmergencyBrake ? "danger" : "orange", radar: "④ 低Na過補正ブレーキ警戒", blockKey: "iv",
          title: "低Na過補正・上昇加速中にNa負荷（等張液・高張液）が継続中（ODS警戒）",
          body: "上昇ペースが安全上限付近（" + fmtSign(r.rateNa, 1) + " mEq/L/日）にもかかわらず等張・高張輸液が入っています。<strong>ODS予防のため直ちにNa負荷を減量・中止し、5%ブドウ糖液等での減速を検討してください。</strong>"
        });
      }

      if (r.dailyNaBalance < -30) {
        if (ctx === "HYPER_BRAKE") {
          issues.push({
            sev: naS1.isEmergencyBrake ? "danger" : "orange", radar: "④ 高Na回復期・脱塩加速", blockKey: "diet",
            title: "高Na回復期の大量Na排泄が低下ペースを加速（日Na収支 " + Math.round(r.dailyNaBalance) + " mEq/日：投与 " + Math.round(r.inDailyNaMeq) + " − 尿排泄 " + Math.round(r.dailyUrineNa) + " mEq）",
            body: "水分増加は乏しい（水分寄与 " + fmtSign(r.dilutionContrib, 1) + "）一方、<strong>腎からの大量Na排泄（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L・電解質寄与 " + fmtSign(r.cationContrib, 1) + " mEq/L）が急速低下の主因</strong>になっています。単純な水制限は脱水を招くため、<strong>投与液のNa密度を引き上げる（低張液→等張液へシフト）ことで安全に減速</strong>させることを推奨します。"
          });
        } else if (ctx === "HYPO_CAUSE" || (ctx === "ON_TRACK" && r.naToday < 135)) {
          const isDilutionDomS2 = r.dilutionContrib <= -2.0 && Math.abs(r.dilutionContrib) >= Math.abs(r.cationContrib) && (r.deltaVMl >= 400 || r.effectiveWeightDiffKg >= 0.4);
          if (!r.isPhysioUnreliableUNa && !isDilutionDomS2) {
            const tonicityRatio = r.estUNaK / Math.max(1, r.naToday);
            const isLikelyDesal = r.urineDailyMl < 1500 && tonicityRatio >= 0.95 && r.bunCrRatio < 20 && r.effectiveWeightDiffKg > -0.5 && (r.crToday - r.crBase) < 0.15;
            issues.push({
              sev: r.rateNa < 0 ? "orange" : "warn", radar: "④ 補液・収支アンバランス", blockKey: "diet",
              title: "正味のNa赤字が持続（日Na収支 " + Math.round(r.dailyNaBalance) + " mEq/日：投与 " + Math.round(r.inDailyNaMeq) + " − 尿排泄 " + Math.round(r.dailyUrineNa) + " mEq）",
              body: isLikelyDesal
                ? "1日あたり約 " + Math.abs(Math.round(r.dailyNaBalance)) + " mEq のNa赤字ですが、非多尿かつ高張尿（(U-Na+K)/S-Na = " + tonicityRatio.toFixed(2) + "）で脱水サインがないため、<strong>SIADH/SIADに伴うDesalination（等張液投与での脱塩現象）</strong>の可能性も考慮してください。"
                : "1日あたり約 " + Math.abs(Math.round(r.dailyNaBalance)) + " mEq（食塩換算 " + (Math.abs(r.dailyNaBalance) / 17.11).toFixed(1) + " g）のNaが腎臓から逃げ続けており、<strong>水制限のみでは脱水が進行し逆効果となる可能性</strong>に注意が必要です。"
            });
          }
        }
      }

      // ⑤ 質量保存整合性（非生理的U-Na上限超過ガード：乏尿溢水 vs 非乏尿で文言・扱いを分岐）
      if (r.isPhysioUnreliableUNa) {
        issues.push({
          sev: "warn", radar: "⑤ 質量保存・生理学的上限超過", blockKey: "calib",
          title: "⚠️ 逆算U-Naが生理学的上限を超過（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L / 推定Uosm " + r.estUOsm.toFixed(0) + " mOsm/kg）",
          body: r.isOliguricOverloadUnreliable
            ? "乏尿・体液過剰下で逆算U-Naが生理学的上限（約300 mEq/L）を超過しています。<strong>①乏尿下の極小分母による誤差拡大、②推算TBWの過大評価、③体重測定誤差・隠れ飲水、④高血糖による移行性低Na</strong>が強く疑われます。病態判定では高U-Naによる誤加点・心不全誤除外を遮断中ですので、<strong>実測尿Naと血糖値の確認</strong>を推奨します。"
            : "非乏尿・非溢水下で逆算U-Naが上限（約300 mEq/L）を超過しています。<strong>実際の高Na利尿（SIAD・副腎不全等）に加え、高血糖（移行性低Na）や未計上飲水・TBW誤差の混入</strong>が疑われます。病態判定ではSIAD・副腎不全の基盤評価を上限キャップ付きで維持しつつ、<strong>実測尿Naと血糖値の確認</strong>を推奨します。"
        });
      }
      if (r.isClipped) {
        issues.push({
          sev: "warn", radar: "⑤ 質量保存整合性", blockKey: "calib",
          title: "⚠️ 質量保存ギャップ検知（下限クリップ発生：不足陽イオン 約 " + Math.round(r.deficitMeq) + " mEq ／ 食塩換算 " + (r.deficitMeq / 17.11).toFixed(1) + " g）",
          body: "入力された水分収支・S-Na変化を満たす体内陽イオン増加量が入力投与総量を上回ったため、生の逆算値が負となり 0 へ丸め処理されています。以下の3点と感度チェック参考値をご確認ください。",
          isClipDetail: true
        });
      } else if (!r.useWeightDelta && state.isTodayWeightManuallyEdited && Math.abs(r.wtIoGapMl) >= 500) {
        const altSol = r.useWeightDelta ? r.altIoSol : solveReverseElectrolytes({
          naBase: r.naBase, naToday: r.naToday, kBase: r.kBase, kToday: r.kToday,
          tbwBase: r.tbwBase, inNaTotal: r.inNaTotal, inKTotal: r.inKTotal,
          vUrineTotalL: (r.urineDailyMl * r.days) / 1000, giRate: r.giRate
        }, r.deltaVwtL);
        issues.push({
          sev: "warn", radar: "⑤ 質量保存整合性", blockKey: "calib",
          title: "実測体重変化（" + fmtSign(r.weightDiffKg, 1) + " kg）とIn/Out収支（" + fmtSign(r.deltaVioL * 1000, 0) + " mL）に " + Math.abs(r.wtIoGapMl).toLocaleString() + " mL の乖離",
          body: "現在【" + (r.useWeightDelta ? "実測体重モード" : "In/Out収支モード") + "】で算出中ですが、代替側（" + (r.useWeightDelta ? "In/Out収支ベース" : "実測体重ベース") + "）では推定 U-Na <strong>" + altSol.estUNa.toFixed(0) + " / U-K " + altSol.estUK.toFixed(0) + " mEq/L</strong> となります。体重測定条件や不感蒸泄（発熱・発汗）の再確認を推奨します。",
          isGapSwitch: true
        });
      }

      issues.sort((a, b) => rankMap[a.sev] - rankMap[b.sev]);
      return { issues };
    }

    // =========================================================================
    // 6. STEP 3：モード連動型 病態評価エンジン
    // =========================================================================
    function computeHypoCandidates(r) {
      const diu = r.diuretics || { thiazide: false, loop: false, mra: false, vaptan: false, any: false, labels: [] };
      const candidates = [];
      const tonicityRatio = r.estUNaK / Math.max(1, r.naToday);
      const crDiff = r.crToday - r.crBase;
      const hasVolDepl = r.effectiveWeightDiffKg <= -0.5 || r.deltaVMl <= -400 || (crDiff >= 0.2 && r.deltaVMl < 300);
      const hasDehydrationSign = hasVolDepl || r.bunCrRatio >= 20 || crDiff >= 0.15;
      const isTruePrerenalBun = r.bunCrRatio >= 20 && (hasVolDepl || r.estUNa < 20);
      const hasRenalKLoss = r.kToday < 3.5 && (r.estUKCrRatio > 15 || r.dailyUrineK > 20 || r.estUK > 20);
      const isOligUnrel = r.isOliguricOverloadUnreliable;
      const isNonOligHi = r.isNonOliguricHighUNa;

      // 希釈優位 vs 塩類喪失優位の厳密比較ゲート
      const isDilutionDominant =
        r.dilutionContrib <= -2.0 &&
        Math.abs(r.dilutionContrib) >= Math.abs(r.cationContrib) &&
        (r.deltaVMl >= 400 || r.effectiveWeightDiffKg >= 0.4);
      const hasNaDeficit = r.cationContrib < -2.0 && r.dailyNaBalance < -30;
      const isDesalinationLike =
        hasNaDeficit &&
        !isDilutionDominant &&
        !isOligUnrel &&
        r.urineDailyMl < 1500 &&
        (tonicityRatio >= 0.90 || r.predictedSg >= 1.012) &&
        !hasDehydrationSign &&
        !diu.thiazide &&
        !diu.loop;
      const isSaltLossDominant =
        hasNaDeficit &&
        !isDesalinationLike &&
        !isDilutionDominant &&
        !r.isPhysioUnreliableUNa &&
        r.deltaVMl < 500 &&
        r.effectiveWeightDiffKg < 0.5 &&
        Math.abs(r.cationContrib) > Math.abs(r.dilutionContrib);

      // ① SIADH / SIAD（非浸透圧性ADH分泌関与・要除外：中枢性副腎不全）
      let siadhPos = 0;
      let siadhMax = 100;
      const r1 = [];

      if (isNonOligHi) {
        siadhPos += 24;
        r1.push("非乏尿下での高度尿濃縮・Na利尿持続（推定Uosm " + r.estUOsm.toFixed(0) + "・上限キャップ評価）");
      } else if (!isOligUnrel) {
        if (tonicityRatio >= 1.0 && r.urineDailyMl < 1500) {
          siadhPos += 32;
          r1.push("高張尿・抗利尿優位（(U-Na+K)/S-Na = " + tonicityRatio.toFixed(2) + " ≥ 1.0・EFWC < 0）");
        } else if (tonicityRatio >= 0.90 && r.urineDailyMl < 1500) {
          siadhPos += 26;
          r1.push("等〜高張尿（(U-Na+K)/S-Na = " + tonicityRatio.toFixed(2) + "・非多尿）");
        } else if (r.estUOsm > r.estPOsm && r.estUNa >= 30) {
          siadhPos += 24;
          r1.push("低Na下の不適切な尿濃縮（推定Uosm " + r.estUOsm.toFixed(0) + " > Posm " + r.estPOsm.toFixed(0) + "・U-Na " + r.estUNa.toFixed(0) + "：非浸透圧性ADH分泌関与）");
        } else if (r.estUOsm >= 150 && r.estUNa >= 30) {
          siadhPos += 16;
          r1.push("最大希釈不全（推定Uosm " + r.estUOsm.toFixed(0) + " ≥ 150・U-Na " + r.estUNa.toFixed(0) + "）");
        } else if (r.estUNa >= 30) {
          siadhPos += 10;
          r1.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（≥ 30）");
        }
      }

      if (r.urineDailyMl >= 500 && r.urineDailyMl < 1300) {
        siadhPos += 16;
        r1.push("尿量少なめ〜正常（" + r.urineDailyMl + " mL/日 < 1,300）");
      } else if (r.urineDailyMl >= 500 && r.urineDailyMl < 1600) {
        siadhPos += 10;
        r1.push("非多尿（" + r.urineDailyMl + " mL/日 < 1,600）");
      } else if (r.urineDailyMl >= 1600 && r.urineDailyMl < 2000 && r.estUOsm > r.estPOsm) {
        siadhPos += 4;
        r1.push("補液/飲水負荷下の尿量 " + r.urineDailyMl + " mL/日 だが尿濃縮（Uosm > Posm）持続");
      }

      if (r.egfrToday >= 45) {
        siadhPos += 14;
        r1.push("腎機能保持（eGFR " + r.egfrToday.toFixed(0) + " ≥ 45）");
      } else if (r.egfrToday >= 30 && crDiff < 0.2) {
        siadhPos += 8;
        r1.push("CKD G3b安定（eGFR " + r.egfrToday.toFixed(1) + "・Cr不変：侵襲/薬剤性SIAD並存の土壌あり）");
      } else if (r.egfrToday >= 25 && crDiff < 0.25) {
        siadhPos += 4;
        r1.push("CKD G4初期（eGFR " + r.egfrToday.toFixed(1) + "：非浸透圧性ADH分泌の並存余地あり）");
      }

      if (r.deltaVMl >= -300 && r.deltaVMl <= 900 && r.effectiveWeightDiffKg >= -0.4) {
        siadhPos += 14;
        r1.push("体液量は正常均衡〜軽度貯留（Euvolemic）");
      }

      if (r.bunToday < 12) {
        siadhPos += 16;
        r1.push("低BUN（" + r.bunToday + " mg/dL < 12）");
      } else if (r.bunToday < 15) {
        siadhPos += 11;
        r1.push("低〜正常低値BUN（" + r.bunToday + " mg/dL < 15）");
      } else if (r.bunCrRatio < 15) {
        siadhPos += 6;
        r1.push("非腎前性（BUN/Cr比 " + r.bunCrRatio.toFixed(1) + " < 15）");
      }

      if (r.kToday >= 3.5 && r.kToday <= 4.7 && !hasRenalKLoss) {
        siadhPos += 8;
        r1.push("正常K・腎K保持良好（S-K " + r.kToday.toFixed(1) + "）");
      }

      if (r.uaToday !== null) {
        siadhMax += 20;
        if (r.uaToday < 3.0) {
          siadhPos += 20;
          r1.push("著明な低尿酸血症（UA " + r.uaToday.toFixed(1) + " < 3.0）");
        } else if (r.uaToday < 4.0) {
          siadhPos += 15;
          r1.push("低尿酸血症（UA " + r.uaToday.toFixed(1) + " < 4.0）");
        }
      }

      let s1 = Math.round((siadhPos / siadhMax) * 100);
      if (isDesalinationLike) {
        s1 += 10;
        r1.push("【Desalination救済】Na赤字を伴うが非多尿・高張尿・脱水なしでSIAD傾向");
      }
      if (diu.thiazide) { s1 -= 45; r1.push("【除外減点】サイアザイド使用中のためSIADH確定不可"); }
      if (diu.loop)     { s1 -= 38; r1.push("【除外減点】ループ利尿薬使用中のためSIADH確定不可"); }
      if (diu.mra)      { s1 -= 22; r1.push("【減点】MRA使用中（薬剤性Na喪失を優先除外）"); }

      if (r.egfrToday < 20) { s1 -= 30; r1.push("【減点】高度CKD（eGFR " + r.egfrToday.toFixed(1) + " < 20）では自由水排泄限界が主体"); }
      else if (r.egfrToday < 30) { s1 -= 10; r1.push("【減点】CKD G4（eGFR " + r.egfrToday.toFixed(1) + "）の修飾あり"); }
      else if (r.egfrToday < 45) { s1 -= 4; }

      if (isTruePrerenalBun) { s1 -= 18; r1.push("【減点】脱水/低U-Naを伴う真の腎前性BUN/Cr高値（" + r.bunCrRatio.toFixed(1) + "）"); }
      else if (r.bunCrRatio >= 20 && r.bunToday >= 20) { s1 -= 4; }

      if (r.urineDailyMl >= 2200) { s1 -= 28; r1.push("【減点】多尿（" + r.urineDailyMl + " mL/日）は抗利尿主体と矛盾"); }
      else if (r.urineDailyMl >= 1600 && r.estUOsm <= r.estPOsm) { s1 -= 10; r1.push("【減点】尿量多めかつ非濃縮尿（" + r.urineDailyMl + " mL/日）"); }
      else if (r.urineDailyMl < 500) { s1 -= 20; r1.push("【減点】乏尿（" + r.urineDailyMl + " mL/日）は心不全/CKD/AKI寄り"); }

      if (r.deltaVMl >= 1000 || r.effectiveWeightDiffKg >= 1.0) {
        s1 -= 22;
        r1.push("【減点】明確な体液過剰（+" + r.deltaVMl + " mL）はEuvolemicなSIADと矛盾");
      }
      if (r.effectiveWeightDiffKg <= -0.5 || r.deltaVMl <= -400) s1 -= 22;
      if (crDiff >= 0.25) s1 -= 12;
      if (hasRenalKLoss) s1 -= 15;
      if (r.estUNa < 20) s1 -= 30;
      if (r.kToday >= 4.8) s1 -= 25;

      candidates.push({
        id: "siadh",
        name: "① SIADH / SIAD（非浸透圧性ADH分泌関与・要除外：中枢性副腎不全）",
        score: clamp(s1, 5, 98),
        reasons: r1.length ? r1 : ["侵襲・疼痛・薬剤等に伴う非浸透圧性ADH分泌（尿濃縮持続）"],
        policy: "低張液中止＋水制限が基本（生食はDesalination悪化リスク／副腎不全除外が必須）",
        policyCls: "tb-green"
      });

      // ② CKD/AKI 自由水排泄障害型
      let s2 = 8; const r2 = [];
      if (r.egfrToday < 20) { s2 += 40; r2.push("高度腎機能低下（eGFR " + r.egfrToday.toFixed(1) + " < 20：自由水排泄限界）"); }
      else if (r.egfrToday < 30) { s2 += 26; r2.push("CKD G4（eGFR " + r.egfrToday.toFixed(1) + "）による自由水排泄能低下"); }
      else if (r.egfrToday < 45) { s2 += 14; r2.push("CKD G3b（eGFR " + r.egfrToday.toFixed(1) + "：希釈予備能の軽度低下）"); }
      if (crDiff >= 0.20) { s2 += 12; r2.push("Cr上昇（" + r.crBase.toFixed(2) + "→" + r.crToday.toFixed(2) + "：AKI要素）"); }
      if (r.dilutionContrib <= -3.0) { s2 += 24; r2.push("要因分解で水分希釈が主因（水分寄与 " + r.dilutionContrib.toFixed(1) + "）"); }
      else if (r.dilutionContrib <= -1.5) { s2 += 20; r2.push("要因分解で水分希釈が主体（水分寄与 " + r.dilutionContrib.toFixed(1) + "）"); }
      if (r.deltaVMl >= 800 || r.effectiveWeightDiffKg >= 0.8) { s2 += 16; r2.push("明確な体液プラス収支（+" + r.deltaVMl + " mL）"); }
      else if (r.deltaVMl > 300 || r.effectiveWeightDiffKg >= 0.5) { s2 += 12; r2.push("水分収支プラス（+" + r.deltaVMl + " mL）"); }
      if (r.urineDailyMl < 500) { s2 += 14; r2.push("乏尿（" + r.urineDailyMl + " mL/日 < 500）"); }
      else if (r.urineDailyMl < 700) { s2 += 10; r2.push("尿量低下（" + r.urineDailyMl + " mL/日）"); }
      if (!isOligUnrel && r.estUOsm > r.estPOsm && r.egfrToday >= 30 && crDiff < 0.2) {
        s2 -= 6;
        r2.push("G3b安定下で尿濃縮（Uosm " + r.estUOsm.toFixed(0) + " > Posm）あり：純粋なCKD単独よりSIAD並存を示唆");
      }
      if (r.estUNa < 20 && r.egfrToday >= 30) {
        s2 -= 18;
        r2.push("eGFR≥30かつ強いNa保持（U-Na < 20）のため心不全・浮腫性疾患がより優位");
      }
      if (isSaltLossDominant) {
        s2 -= 55;
        r2.push("【要因分解ゲート減点】電解質寄与 " + r.cationContrib.toFixed(1) + "・Na赤字のため希釈主体ではない");
      }
      candidates.push({
        id: "ckd",
        name: "② CKD/AKI 自由水排泄障害型",
        score: clamp(s2, 5, 98),
        reasons: r2.length ? r2 : ["GFR低下に伴う最大自由水クリアランス低下"],
        policy: "水制限が最優先（総Inを尿量＋不感蒸泄以下へ）",
        policyCls: "tb-blue"
      });

      // ③ 腎性塩類喪失・尿細管障害・利尿薬性型（RSW）
      let s3 = 8; const r3 = [];
      let rswEvidenceCount = 0;

      if (r.urineDailyMl >= 1600) {
        rswEvidenceCount++;
        s3 += r.urineDailyMl >= 2000 ? 18 : 12;
        r3.push("維持〜多尿傾向（" + r.urineDailyMl + " mL/日：塩類利尿）");
      }
      if (r.effectiveWeightDiffKg <= -0.5 || r.deltaVMl <= -400) {
        rswEvidenceCount++;
        s3 += 18;
        r3.push("脱水・マイナス収支（ΔV " + fmtSign(r.deltaVMl, 0) + " mL / 体重 " + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）");
      }
      if ((r.bunCrRatio >= 20 || crDiff >= 0.15) && r.deltaVMl < 500) {
        rswEvidenceCount++;
        s3 += 15;
        r3.push("腎前性/腎悪化サイン（BUN/Cr比 " + r.bunCrRatio.toFixed(1) + " / ΔCr " + fmtSign(crDiff, 2) + "）");
      }
      if (hasRenalKLoss) {
        rswEvidenceCount++;
        s3 += 16;
        r3.push("腎性K喪失合併（U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + "）");
      }
      if (r.egfrToday < 45 && r.urineDailyMl >= 1000) {
        rswEvidenceCount++;
        s3 += 10;
        r3.push("CKD/尿細管障害背景（eGFR " + r.egfrToday.toFixed(1) + "）");
      }
      if (diu.thiazide) {
        rswEvidenceCount += 2;
        s3 += 32;
        r3.push("【薬剤性・サイアザイド誘発性低Na】遠位尿細管でのNa/K喪失＋希釈障害");
      }
      if (diu.loop) {
        rswEvidenceCount++;
        s3 += 18;
        r3.push("ループ利尿薬使用中（薬剤性Na/K喪失）");
      }
      if (diu.mra) {
        s3 += 10;
        r3.push("MRA使用中（軽度Na喪失寄与）");
      }

      if (isSaltLossDominant) {
        s3 += 30;
        r3.push("正味Na赤字（" + Math.round(r.dailyNaBalance) + " mEq/日）＆電解質寄与 " + r.cationContrib.toFixed(1));
      } else if (r.cationContrib < -1.5 && !isDesalinationLike && !isDilutionDominant && !r.isPhysioUnreliableUNa) {
        s3 += 12;
        r3.push("電解質喪失寄与（" + r.cationContrib.toFixed(1) + " mEq/L）");
      }
      if (!r.isPhysioUnreliableUNa) {
        if (r.estUNa > 35) { s3 += 12; r3.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（日排泄 " + Math.round(r.dailyUrineNa) + " mEq/日）"); }
        if (r.estFeNa >= 2.0) { s3 += 10; r3.push("高FENa（" + r.estFeNa.toFixed(2) + "% ≥ 2.0%）"); }
        if (tonicityRatio > 1.0 && r.urineDailyMl < 1500) {
          s3 -= 18;
          r3.push("【対称減点】非多尿・高張尿（(U-Na+K)/S-Na = " + tonicityRatio.toFixed(2) + "）はSIAD寄り");
        }
      } else {
        r3.push("【安全ガード】逆算U-Na異常高値のため塩類喪失加点を遮断");
      }

      if (r.urineDailyMl < 500) {
        s3 -= 35;
        r3.push("【大減点】乏尿（" + r.urineDailyMl + " mL/日）は塩類利尿と矛盾");
      } else if (r.urineDailyMl < 1300) {
        s3 -= 14;
      }
      if (!hasDehydrationSign && r.bunCrRatio < 15 && r.bunToday < 15) s3 -= 16;

      let rswCap = 98;
      if (r.deltaVMl >= 1000 || r.effectiveWeightDiffKg >= 1.0) {
        s3 -= 45;
        rswCap = Math.min(rswCap, 15);
        r3.push("【体液過剰制限】体液プラス収支（+" + r.deltaVMl + " mL）では塩類喪失より希釈性低Naを優先");
      } else if (r.deltaVMl >= 500 || r.effectiveWeightDiffKg >= 0.5) {
        s3 -= 28;
        rswCap = Math.min(rswCap, 28);
        r3.push("【体液プラス減点】水分プラス収支（+" + r.deltaVMl + " mL）はRSWの典型脱水と矛盾");
      } else if (isDilutionDominant) {
        s3 -= 25;
        rswCap = Math.min(rswCap, 30);
        r3.push("【希釈優位制限】水分寄与（" + r.dilutionContrib.toFixed(1) + "）が主因");
      }
      if (rswEvidenceCount === 0) {
        rswCap = Math.min(rswCap, 30);
        r3.push("【裏付け不足制限】多尿・脱水・腎悪化・K喪失・利尿薬の根拠なし");
      } else if (rswEvidenceCount === 1) {
        rswCap = Math.min(rswCap, 52);
      }
      if (r.estUNa < 20) s3 = Math.min(s3, 18);

      const rswName = diu.thiazide
        ? "③ 腎性塩類喪失・薬剤性（サイアザイド誘発性低Na）型"
        : diu.loop
          ? "③ 腎性塩類喪失・利尿薬性（ループ影響）型"
          : "③ 腎性塩類喪失・尿細管障害（RSW）型";
      candidates.push({
        id: "csw",
        name: rswName,
        score: clamp(s3, 5, rswCap),
        reasons: r3.length ? r3 : ["尿細管障害・塩類喪失性腎症・利尿薬影響によるNa/K喪失"],
        policy: diu.thiazide
          ? "サイアザイド中止＋等張液/K補充（中止後の急激な水利尿・過補正を厳重警戒）"
          : "水制限は禁忌・逆効果（等張液＋K補充で電解質密度上昇）",
        policyCls: "tb-red"
      });

      // ④ 腎前性・真の脱水型
      let s4 = 10; const r4 = [];
      if (r.estUNa < 20) { s4 += 40; r4.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（<20）と強いNa保持"); }
      if (r.bunCrRatio >= 20) { s4 += 18; r4.push("BUN/Cr比上昇（" + r.bunCrRatio.toFixed(1) + " ≥ 20）"); }
      if (r.deltaVMl < -300 || r.effectiveWeightDiffKg <= -0.5) { s4 += 25; r4.push("水分収支マイナス（" + r.deltaVMl + " mL）/ 体重減少"); }
      if (r.urineDailyMl < 600) { s4 += 15; r4.push("乏尿（" + r.urineDailyMl + " mL/日）"); }
      if (diu.loop && r.bunCrRatio >= 20 && (r.deltaVMl < -300 || r.effectiveWeightDiffKg <= -0.5)) {
        s4 += 15;
        r4.push("ループ利尿薬によりU-Na/FENaがマスク（偽高値）された腎前性脱水の可能性");
      }
      if (r.deltaVMl > 500 || (r.estUNa >= 35 && !diu.loop)) s4 = Math.min(s4, 15);
      candidates.push({
        id: "prerenal_dehyd",
        name: "④ 腎前性・真の脱水型",
        score: clamp(s4, 5, 98),
        reasons: r4.length ? r4 : ["循環血液量減少に対する生理的Na保持と非浸透圧性ADH分泌"],
        policy: "水制限は禁忌（等張液でのボリューム補充が最優先）",
        policyCls: "tb-red"
      });

      // ⑤ 浮腫性・希釈性低Na（心不全・肝硬変・ネフローゼ等）型
      let s5 = 10; const r5 = [];
      if (r.estUNa < 20) { s5 += 38; r5.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（<20）と強いRAAS亢進・Na保持"); }
      else if (isOligUnrel) { s5 += 18; r5.push("逆算U-Na異常値（乏尿・溢水誤差・参考外）のため体液過剰・希釈主体から優先評価"); }
      else if (r.estUNa < 35) { s5 += 6; r5.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（低〜中間域）"); }

      if (r.deltaVMl >= 1000 || r.effectiveWeightDiffKg >= 1.0) { s5 += 34; r5.push("顕著な体液過剰・体重増加（+" + r.deltaVMl + " mL / " + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）"); }
      else if (r.deltaVMl >= 600 || r.effectiveWeightDiffKg >= 0.6) { s5 += 24; r5.push("水分プラス収支・体重増加（+" + r.deltaVMl + " mL）"); }

      if (r.dilutionContrib <= -3.0) { s5 += 18; r5.push("著明な希釈性低下が主因（水分寄与 " + r.dilutionContrib.toFixed(1) + " mEq/L）"); }
      else if (r.dilutionContrib <= -1.5) { s5 += 10; r5.push("水分希釈寄与（" + r.dilutionContrib.toFixed(1) + " mEq/L）"); }

      if (r.urineDailyMl < 600) { s5 += 12; r5.push("乏尿・尿量低下（" + r.urineDailyMl + " mL/日：有効循環血漿量低下）"); }
      if (r.bunCrRatio >= 20) { s5 += 12; r5.push("BUN/Cr比上昇（" + r.bunCrRatio.toFixed(1) + "：うっ血性腎前性要素）"); }
      if (crDiff >= 0.15 && (r.deltaVMl >= 600 || r.effectiveWeightDiffKg >= 0.6)) {
        s5 += 6;
        r5.push("体液過剰下のCr上昇（" + fmtSign(crDiff, 2) + "：心腎連関・うっ血腎を示唆）");
      }
      if (diu.loop && (r.deltaVMl > 500 || r.effectiveWeightDiffKg >= 0.5)) {
        s5 += 15;
        r5.push("ループ利尿薬治療中の浮腫性疾患（うっ血下でのNa保持/利尿抵抗性）");
      }
      if (r.egfrToday < 20 && r.estUNa >= 20 && !isOligUnrel) {
        s5 -= 16;
        r5.push("高度CKD G5（eGFR " + r.egfrToday.toFixed(1) + "）が背景の主体");
      }

      if (r.deltaVMl <= 0) {
        s5 = Math.min(s5, 12);
      } else if (r.estUNa >= 35 && !diu.loop && !isOligUnrel) {
        s5 = Math.min(s5, (r.deltaVMl >= 1000 && isDilutionDominant) ? 32 : 15);
      }

      candidates.push({
        id: "edematous",
        name: "⑤ 浮腫性・希釈性低Na（心不全・肝硬変・ネフローゼ等）型",
        score: clamp(s5, 5, 98),
        reasons: r5.length ? r5 : ["心不全・肝硬変・ネフローゼ等の体液過剰下での有効循環血漿量低下"],
        policy: "水・Na制限＋ループ利尿薬等でうっ血解除（等張液負荷はうっ血悪化のため回避）",
        policyCls: "tb-amber"
      });

      // ⑥ 副腎不全・低アルドステロン症（原発性・正常K早期例／中枢性はSIADと重複）
      const adr = computePrimaryAdrenalScore(r);
      candidates.push({
        id: "adrenal_primary",
        name: diu.mra
          ? "⑥ 薬剤性(MRA) / 副腎不全・低アルドステロン型"
          : "⑥ 副腎不全・低アルドステロン症（原発性・正常K早期例／中枢性はSIAD重複）",
        score: adr.score,
        reasons: adr.reasons.length ? adr.reasons : ["低Na下では高K欠如のみで副腎不全は完全除外不可"],
        policy: diu.mra
          ? "水制限は禁忌（MRA中止＋生食補充＋コルチゾール・アルドステロン評価で副腎不全を除外）"
          : "水制限は禁忌（生食補充＋早朝コルチゾール/ACTH/レニン/アルドステロン測定＋疑い時ヒドロコルチゾン検討）",
        policyCls: "tb-red"
      });

      candidates.sort((a, b) => b.score - a.score);
      return candidates;
    }

    function evaluateStep3(r, naS1) {
      const ctx = naS1.primaryContext;
      const diu = r.diuretics || { thiazide: false, loop: false, mra: false, vaptan: false, any: false, labels: [] };

      // -----------------------------------------------------------------------
      // 文脈①：ON_TRACK（適正軌道・腎応答フェーズ評価のみ）
      // -----------------------------------------------------------------------
      if (ctx === "ON_TRACK") {
        let renalPhase = "水・電解質排泄バランス均衡フェーズ（治療奏効中）";
        const phaseTags = [];
        if (r.estUNaK < 60 && r.predictedSg < 1.006) {
          renalPhase = "希釈尿化・自由水排泄回復フェーズ（ADH抑制傾向）";
          phaseTags.push("推定U-Na+K " + r.estUNaK.toFixed(0) + " mEq/L（低張尿）", "予想SG " + r.predictedSg.toFixed(3));
        } else if (r.estUNa < 20) {
          renalPhase = "Na保持を伴う循環回復・維持フェーズ";
          phaseTags.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（Na保持）", "FENa " + r.estFeNa.toFixed(2) + "%");
        } else {
          phaseTags.push("推定U-Na " + r.estUNa.toFixed(0) + " / U-K " + r.estUK.toFixed(0) + " mEq/L", "日Na収支 " + fmtSign(r.dailyNaBalance, 0) + " mEq/日");
        }
        if (r.egfrToday < 45) phaseTags.push("背景CKD（eGFR " + r.egfrToday.toFixed(1) + "）");
        if (r.kToday < 3.5) phaseTags.push("低K合併（S-K " + r.kToday.toFixed(1) + "）");
        if (diu.any) phaseTags.push("併用利尿薬: " + diu.labels.join("＋"));

        return {
          mode: "A", primaryContext: ctx,
          modeLabel: "文脈① 適正軌道：腎応答フェーズ評価（異常病態ラベル非起動）",
          sectionTitle: "STEP 3-A：現在の腎応答フェーズ評価（Na軌道 適正のため異常病態ラベル非起動）",
          renalPhase, phaseTags, candidates: [], top: null, subHypoCandidates: [],
          isTie: false, tieSecond: null, tieThird: null, tieDiff: 0, tieTitle: "", tieMessage: "", tieThirdNote: "",
          showCentralAiGate: false, showAcuteHyperNote: false, showRapidDropWarning: false
        };
      }

      let candidates = [];
      let subHypoCandidates = [];
      let modeLabel = "";
      let sectionTitle = "";

      // -----------------------------------------------------------------------
      // 文脈②：HYPO_CAUSE（低Na 6病態）
      // -----------------------------------------------------------------------
      if (ctx === "HYPO_CAUSE") {
        candidates = computeHypoCandidates(r);
        modeLabel = naS1.isRapidDropAlert
          ? "文脈② 低Na急速発症（脳浮腫警戒＋低Na 6病態スコアリング）"
          : "文脈② 低Na原因探索：低Na 6病態スコアリング（希釈性心不全・SIAD・副腎不全対応）";
        sectionTitle = "STEP 3-A：低Na原因病態スコアリング（6病態・SIAD/副腎不全/希釈性分離）";

      // -----------------------------------------------------------------------
      // 文脈③：HYPER_CAUSE（高Na 4病態）
      // -----------------------------------------------------------------------
      } else if (ctx === "HYPER_CAUSE") {
        let h1 = 10; const rh1 = [];
        if (diu.vaptan) { h1 += 35; rh1.push("【バプタン作用中】V2受容体拮抗による強力な自由水喪失・高Na化警戒"); }
        if (r.estUNaK < 40) { h1 += 36; rh1.push("希釈尿（U-Na+K " + r.estUNaK.toFixed(0) + "・予想SG " + r.predictedSg.toFixed(3) + "）"); }
        if (r.urineDailyMl >= 1600) { h1 += 26; rh1.push("尿量増加〜多尿（" + r.urineDailyMl + " mL/日）"); }
        if (r.deltaVMl <= -200) { h1 += 10; rh1.push("自由水喪失によるマイナス収支（" + r.deltaVMl + " mL）"); }
        if (r.isClipped && r.deltaVMl > 500 && !diu.vaptan) h1 -= 22;
        candidates.push({
          id: "aquaresis",
          name: diu.vaptan ? "① 水利尿・ADH抑制（バプタン作用中）型" : "① 水利尿・尿崩症（Aquaresis）型",
          score: clamp(h1, 5, 98),
          reasons: rh1.length ? rh1 : ["中枢性/腎性尿崩症・バプタン等による大量の自由水喪失"],
          policy: diu.vaptan
            ? "バプタン休薬/減量＋自由飲水または5%ブドウ糖液で喪失自由水を補填"
            : "水制限は厳禁（5%ブドウ糖液・必要時DDAVPで喪失自由水を定量補填）",
          policyCls: "tb-red"
        });

        let h2 = 10; const rh2 = [];
        if (r.dilutionContrib > 2.0) { h2 += 36; rh2.push("水分喪失による濃縮が主因（水分寄与 +" + r.dilutionContrib.toFixed(1) + "）"); }
        if (r.deltaVMl < -400 || r.effectiveWeightDiffKg <= -0.5) { h2 += 26; rh2.push("水分収支マイナス（" + r.deltaVMl + " mL）/ 体重減少（" + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）"); }
        if (r.urineDailyMl <= 900) { h2 += 15; rh2.push("尿量減少・濃縮傾向（" + r.urineDailyMl + " mL/日）"); }
        if (r.bunToday >= 30 || r.bunCrRatio >= 20) { h2 += 15; rh2.push("高BUN（" + r.bunToday + " mg/dL, 比 " + r.bunCrRatio.toFixed(1) + "）"); }
        if (r.estUNa < 30) { h2 += 10; rh2.push("腎前性Na保持（推定U-Na " + r.estUNa.toFixed(0) + "）"); }
        if (r.deltaVMl > 400) h2 -= 35;
        candidates.push({
          id: "pure_water_def",
          name: "② 純水欠乏・腎前性脱水型",
          score: clamp(h2, 5, 98),
          reasons: rh2.length ? rh2 : ["飲水不足・不感蒸泄過多による純水欠乏性高Na血症"],
          policy: "水制限は禁忌（5%ブドウ糖液で自由水補充＋循環低下時は等張液併用）",
          policyCls: "tb-red"
        });

        let h3 = 10; const rh3 = [];
        if (r.cationContrib > 2.0) { h3 += 32; rh3.push("電解質貯留が主因（電解質寄与 +" + r.cationContrib.toFixed(1) + "）"); }
        if (r.deltaVMl > 300 || r.effectiveWeightDiffKg >= 0.5) { h3 += 28; rh3.push("水分収支プラス（+" + r.deltaVMl + " mL）・体重増加下のNa上昇"); }
        if (r.egfrToday < 45) { h3 += 15; rh3.push("CKD/腎機能低下（eGFR " + r.egfrToday.toFixed(1) + "）によるNa排泄限界"); }
        if (r.isClipped) { h3 += 20; rh3.push("下限クリップ発生（未計上Na負荷・体重誤差の関与示唆）"); }
        if (r.deltaVMl < -500) h3 -= 30;
        candidates.push({
          id: "na_overload",
          name: "③ 過剰Na負荷・塩分貯留型",
          score: clamp(h3, 5, 98),
          reasons: rh3.length ? rh3 : ["高Na輸液負荷または腎Na排泄限界による体液過剰＋Na上昇"],
          policy: "Na負荷中止＋自由水置換・利尿調整（等張液継続は回避）",
          policyCls: "tb-amber"
        });

        let h4 = 10; const rh4 = [];
        if (r.urineDailyMl > 2300) { h4 += 32; rh4.push("多尿（" + r.urineDailyMl + " mL/日 > 2,300）"); }
        if (r.estUNaK >= 30 && r.estUNaK <= 90) { h4 += 25; rh4.push("低張尿（U-Na+K " + r.estUNaK.toFixed(0) + "）での自由水喪失"); }
        if (r.bunToday > 35) { h4 += 20; rh4.push("高BUN（" + r.bunToday + " mg/dL > 35）：尿素浸透圧利尿"); }
        if (r.dilutionContrib > 1.0) { h4 += 12; rh4.push("自由水喪失による濃縮寄与（+" + r.dilutionContrib.toFixed(1) + "）"); }
        candidates.push({
          id: "osmotic_diuresis",
          name: "④ 浸透圧利尿型",
          score: clamp(h4, 5, 98),
          reasons: rh4.length ? rh4 : ["尿素・高血糖等の溶質排泄に伴う自由水喪失"],
          policy: "水制限は禁忌（原因溶質の是正＋喪失自由水の定量補充）",
          policyCls: "tb-red"
        });

        modeLabel = "文脈③ 高Na原因探索：高Na 4病態スコアリング";
        sectionTitle = "STEP 3-A：高Na原因病態スコアリング（4病態）";

      // -----------------------------------------------------------------------
      // 文脈④：HYPO_BRAKE（低Na過補正・ODS警戒：上昇加速 3要因）
      // -----------------------------------------------------------------------
      } else if (ctx === "HYPO_BRAKE") {
        let b1 = 10; const rb1 = [];
        if (diu.vaptan) { b1 += 30; rb1.push("【バプタン作用中】V2受容体拮抗による強力な水利尿加速"); }
        if (r.urineDailyMl >= 2200) { b1 += 32; rb1.push("著明な多尿（" + r.urineDailyMl + " mL/日：ADHオフ転換）"); }
        else if (r.urineDailyMl >= 1600) { b1 += 22; rb1.push("尿量増加（" + r.urineDailyMl + " mL/日）"); }
        if (r.estUNaK < 40) { b1 += 32; rb1.push("著明な希釈尿（推定U-Na+K " + r.estUNaK.toFixed(0) + " mEq/L）"); }
        else if (r.estUNaK < 75) { b1 += 20; rb1.push("希釈尿傾向（推定U-Na+K " + r.estUNaK.toFixed(0) + " mEq/L）"); }
        if (r.predictedSg < 1.006) { b1 += 10; rb1.push("低予想尿比重（" + r.predictedSg.toFixed(3) + "）"); }
        if (r.dilutionContrib > 2.0) { b1 += 16; rb1.push("自由水喪失による濃縮寄与が主因（水分寄与 +" + r.dilutionContrib.toFixed(1) + "）"); }
        if (r.deltaVMl <= -200) { b1 += 10; rb1.push("水分収支マイナス（" + r.deltaVMl + " mL）"); }
        candidates.push({
          id: "brake_aquaresis",
          name: diu.vaptan ? "① ADHオフ・水利尿転換（バプタン加速）型" : "① ADHオフ・水利尿転換（Aquaresis）型",
          score: clamp(b1, 5, 98),
          reasons: rb1.length ? rb1 : ["ADH分泌停止に伴う大量の自由水喪失（過補正の最多原因）"],
          policy: "直ちにNa負荷中止＋5%ブドウ糖液（時間尿量置換）およびDDAVP（2〜4 μg）で緊急ブレーキ",
          policyCls: "tb-red"
        });

        let b2 = 10; const rb2 = [];
        if (r.cationContrib > 3.0) { b2 += 34; rb2.push("電解質貯留が上昇主因（電解質寄与 +" + r.cationContrib.toFixed(1) + " mEq/L）"); }
        else if (r.cationContrib > 1.5) { b2 += 20; rb2.push("電解質負荷寄与あり（+" + r.cationContrib.toFixed(1) + " mEq/L）"); }
        if (r.ivDaily.hasHypertonic) { b2 += 26; rb2.push("高張Na製剤（3%NaCl・10%NaCl等）投与中"); }
        else if (r.ivDaily.hasIsotonic) { b2 += 14; rb2.push("等張液（生食・リンゲル等）投与中"); }
        if (r.inDailyNaMeq >= 200) { b2 += 14; rb2.push("高Na投与総量（" + Math.round(r.inDailyNaMeq) + " mEq/日）"); }
        if (r.deltaK > 0 || r.inDailyKMeq >= 40) { b2 += 12; rb2.push("K補充/上昇に伴うEdelman効果（K 40 mEq保持 ≒ S-Na +" + r.naRisePer40K.toFixed(1) + "）"); }
        if (r.deltaVMl >= 0) { b2 += 10; rb2.push("水分収支はプラス〜均衡（希釈喪失ではない）"); }
        candidates.push({
          id: "brake_na_k_load",
          name: "② 医原性Na・K負荷過剰（高張液・Edelman効果）型",
          score: clamp(b2, 5, 98),
          reasons: rb2.length ? rb2 : ["高張/等張液やK補充の合算による過度な有効陽イオン負荷"],
          policy: "高張・等張輸液を直ちに中止/減量し、5%ブドウ糖液へ切替えて上昇ペースを減速",
          policyCls: "tb-red"
        });

        let b3 = 10; const rb3 = [];
        if (r.urineDailyMl > 2200 && r.estUNaK >= 40 && r.estUNaK <= 110) {
          b3 += 26;
          rb3.push("多尿（" + r.urineDailyMl + " mL/日）＋低張尿（U-Na+K " + r.estUNaK.toFixed(0) + "）：浸透圧利尿");
        }
        if (r.bunToday > 30) { b3 += 18; rb3.push("高BUN（" + r.bunToday + " mg/dL）：尿素浸透圧利尿の関与"); }
        if (r.insensibleDailyMl >= 800 || r.stoolDailyMl >= 300) {
          b3 += 26;
          rb3.push("非腎性水分ロス増大（不感蒸泄 " + r.insensibleDailyMl + " / 排便 " + r.stoolDailyMl + " mL/日）");
        }
        if (r.dilutionContrib > 1.5) { b3 += 14; rb3.push("水分喪失による濃縮寄与（+" + r.dilutionContrib.toFixed(1) + "）"); }
        candidates.push({
          id: "brake_osmotic_insensible",
          name: "③ 浸透圧利尿・不感蒸泄過多（自由水喪失加速）型",
          score: clamp(b3, 5, 98),
          reasons: rb3.length ? rb3 : ["高血糖・高BUNによる浸透圧利尿や発熱・下痢による自由水喪失"],
          policy: "原因溶質・発熱/下痢の是正＋喪失自由水を5%ブドウ糖液で定量補填して減速",
          policyCls: "tb-amber"
        });

        modeLabel = "文脈④ 低Na過補正警戒（ODS予防）：上昇加速 3要因スコアリング";
        sectionTitle = "STEP 3-A：S-Na上昇加速の3要因分析（低Na過補正・ODS緊急ブレーキ）";

      // -----------------------------------------------------------------------
      // 文脈⑤：HYPER_BRAKE（高Na急速低下・脳浮腫警戒：低下加速 3要因 ＋ 低Na転落時は背景鑑別併記）
      // -----------------------------------------------------------------------
      } else {
        let d1 = 10; const rd1 = [];
        if (r.dilutionContrib <= -3.0) { d1 += 40; rd1.push("水分増加による希釈が低下主因（水分寄与 " + r.dilutionContrib.toFixed(1) + " mEq/L）"); }
        else if (r.dilutionContrib <= -1.5) { d1 += 24; rd1.push("水分希釈の寄与あり（水分寄与 " + r.dilutionContrib.toFixed(1) + " mEq/L）"); }
        if (r.deltaVMl >= 500 || r.effectiveWeightDiffKg >= 0.5) { d1 += 24; rd1.push("水分収支プラス（+" + r.deltaVMl + " mL / 体重 " + fmtSign(r.effectiveWeightDiffKg, 1) + " kg）"); }
        if (r.ivDaily.hasHypotonic || r.drinkDailyMl >= 800) { d1 += 14; rd1.push("自由水負荷が多い（低張液／飲水 " + r.drinkDailyMl + " mL/日）"); }
        if (r.dilutionContrib > -1.0) { d1 -= 20; rd1.push("【減点】水分寄与は小さく（" + fmtSign(r.dilutionContrib, 1) + "）、単純な水過剰希釈ではない"); }
        candidates.push({
          id: "hbrake_water_overload",
          name: "① 医原性・自由水負荷過剰（希釈加速）型",
          score: clamp(d1, 5, 98),
          reasons: rd1.length ? rd1 : ["5%ブドウ糖液・低張液・飲水の過剰投与による急速な希釈"],
          policy: "自由水投与量（5%ブドウ糖液・低張液・飲水）を直ちに減量・中止して低下ペースを減速",
          policyCls: "tb-red"
        });

        let d2 = 10; const rd2 = [];
        if (r.cationContrib <= -3.0) { d2 += 42; rd2.push("電解質喪失が低下主因（電解質寄与 " + r.cationContrib.toFixed(1) + " mEq/L vs 水分寄与 " + fmtSign(r.dilutionContrib, 1) + "）"); }
        else if (r.cationContrib <= -1.5) { d2 += 24; rd2.push("陽イオン喪失の寄与あり（電解質寄与 " + r.cationContrib.toFixed(1) + " mEq/L）"); }
        if (r.dailyNaBalance <= -100) { d2 += 24; rd2.push("著明な正味Na赤字（" + Math.round(r.dailyNaBalance) + " mEq/日：尿排泄 " + Math.round(r.dailyUrineNa) + " mEq/日）"); }
        else if (r.dailyNaBalance <= -30) { d2 += 14; rd2.push("正味Na赤字（" + Math.round(r.dailyNaBalance) + " mEq/日）"); }
        if (r.estUNa >= 100) { d2 += 16; rd2.push("高濃度Na利尿（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L）"); }
        else if (r.estUNa >= 50) { d2 += 8; rd2.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L"); }
        if (r.ivDaily.hasHypotonic || r.drinkDailyMl >= 500) { d2 += 10; rd2.push("大量Na排泄下にNa密度の低い補液/飲水が継続"); }
        if (r.cationContrib > -1.0) { d2 -= 22; rd2.push("【減点】電解質寄与は軽微（" + fmtSign(r.cationContrib, 1) + "）"); }
        candidates.push({
          id: "hbrake_desalination",
          name: "② 高Na回復期の大量Na排泄（脱塩加速）型",
          score: clamp(d2, 5, 98),
          reasons: rd2.length ? rd2 : ["高Na回復過程の大量Na排泄と低張補液の組み合わせによる急速低下"],
          policy: "単純な水制限は脱水リスク。低張液を等張液（フィジオ140・ヴィーンF等）へシフトしNa密度を上げて安全減速",
          policyCls: "tb-red"
        });

        let d3 = 10; const rd3 = [];
        if (r.urineDailyMl < 1000) { d3 += 28; rd3.push("尿量減少（" + r.urineDailyMl + " mL/日 < 1,000）"); }
        else if (r.urineDailyMl < 1400) { d3 += 14; rd3.push("非多尿（" + r.urineDailyMl + " mL/日）"); }
        if (r.estUOsm >= 450 || r.predictedSg >= 1.015) { d3 += 24; rd3.push("高度尿濃縮（推定Uosm " + r.estUOsm.toFixed(0) + " / 予想SG " + r.predictedSg.toFixed(3) + "）"); }
        else if (r.estUOsm >= 350) { d3 += 12; rd3.push("尿濃縮傾向（推定Uosm " + r.estUOsm.toFixed(0) + "）"); }
        if (r.deltaVMl > 0) { d3 += 12; rd3.push("自由水保持に伴う水分収支プラス（+" + r.deltaVMl + " mL）"); }
        if (r.urineDailyMl >= 1800) { d3 -= 18; rd3.push("【減点】多尿状態のため抗利尿回復は主因ではない"); }
        candidates.push({
          id: "hbrake_adh_rebound",
          name: "③ 尿濃縮の急回復（ADH回復・浸透圧利尿停止）型",
          score: clamp(d3, 5, 98),
          reasons: rd3.length ? rd3 : ["DDAVP過剰や高血糖/尿素利尿停止後の自由水貯留による急降下"],
          policy: "抗利尿介入（DDAVP等）の再調整と自由水投与量の下方修正（低下目標 -6〜-8 mEq/L/日以内）",
          policyCls: "tb-amber"
        });

        if (naS1.needsHypoSubEval && r.naToday < 135) {
          subHypoCandidates = computeHypoCandidates(r).slice(0, 3);
        }

        modeLabel = naS1.needsHypoSubEval
          ? "文脈⑤ 高Na→低Na飛び出し（緊急ブレーキ＋低Na背景鑑別）"
          : "文脈⑤ 高Na急速低下警戒（脳浮腫予防）：低下加速 3要因スコアリング";
        sectionTitle = "STEP 3-A：S-Na低下加速の3要因分析（高Na急速低下・脳浮腫警戒）";
      }

      candidates.sort((a, b) => b.score - a.score);
      const top = candidates[0];
      const second = candidates[1] || null;
      const third = candidates[2] || null;
      const tieDiff = second ? top.score - second.score : 99;
      const isTie = !!(second && second.score > 10 && tieDiff <= 30);

      let tieTitle = "";
      let tieMessage = "";
      let tieThirdNote = "";
      if (isTie) {
        const pair = [top.id, second.id];
        tieTitle = "⚖️ 病態拮抗・並存アラート（1位 " + top.score + "% vs 2位 " + second.score + "%：スコア差 " + tieDiff + "% ≤ 30%）";
        if (pair.includes("edematous") && pair.includes("ckd")) {
          tieMessage = "<strong>心不全・肝硬変等の浮腫性有効循環血漿量低下（希釈性低Na）と、CKD/AKIによる自由水排泄障害が重なった心腎連関（うっ血腎）像が強く示唆されます。</strong>いずれも治療の軸は『低張液の中止・厳格な水Na制限・うっ血評価（心エコー/BNP/IVC/胸部X線）と利尿調整』で一致します。" + (r.isPhysioUnreliableUNa ? "なお逆算U-Naが上限超過しているため、<strong>実測尿Naと血糖値（高血糖による移行性低Na除外）</strong>も併せて確認してください。" : "");
        } else if (pair.includes("siadh") && pair.includes("ckd")) {
          tieMessage = "<strong>CKDによる自由水排泄の予備能低下を土壌に、侵襲・疼痛・薬剤・加齢等による非浸透圧性ADH分泌（SIAD）が重なっている並存像が示唆されます。</strong>いずれも治療の軸は『低張液中止と水制限』で一致しますが、<strong>①中枢性副腎不全の除外（早朝コルチゾール・ACTH）</strong>、および<strong>②侵襲改善・原因除去に伴うSIAD解除時の急激な水利尿・過補正（ODS）</strong>に留意してください。";
        } else if (pair.includes("siadh") && pair.includes("adrenal_primary")) {
          tieMessage = "<strong>SIAD/SIADHと副腎不全・低アルドステロン症が拮抗しています。</strong>水制限の可否が正反対（副腎不全で水制限は循環虚脱リスク）となるため、<strong>早朝コルチゾール・ACTH・アルドステロン測定</strong>および循環ボリューム評価を最優先で行ってください。";
        } else if (pair.includes("siadh") && pair.includes("csw")) {
          tieMessage = "<strong>SIADH/SIADと腎性塩類喪失（RSW）が拮抗しています。</strong>数値のみでの断定は避け、<strong>身体所見（IVC径・頸静脈・起立性低血圧・皮膚ツルゴール）</strong>を確認のうえ、<strong>生理食塩液負荷テスト（500〜1,000 mL投与後のS-Na反応：低下すればSIAD、上昇すればRSW）</strong>および早朝コルチゾール・ACTH測定での見極めを推奨します。";
        } else if (pair.includes("csw") && pair.includes("adrenal_primary")) {
          tieMessage = "<strong>腎性塩類喪失（RSW）と原発性副腎不全・低アルドステロン症が拮抗しています。</strong>いずれも水制限は禁忌です。生理食塩液補充を先行しつつ、<strong>早朝コルチゾール・ACTH・血漿レニン活性・アルドステロン</strong>の測定" + (diu.mra ? "（およびMRA中止）" : "") + "で鑑別してください。";
        } else if (pair.includes("ckd") && pair.includes("adrenal_primary")) {
          tieMessage = "<strong>副腎不全・低アルドステロン症とCKD/AKI自由水排泄障害が拮抗しています。</strong>治療方針（水制限の可否）が真逆になり得るため、<strong>早朝コルチゾール・ACTH測定</strong>と循環ボリューム評価（IVC・血圧・浮腫）で速やかに見極めてください。";
        } else if (pair.includes("siadh")) {
          tieMessage = "<strong>" + top.name + " と " + second.name + " が拮抗しています。</strong>水制限の可否が逆転し得るため、身体所見・IVC・実測尿電解質に加え、<strong>中枢性副腎不全の除外（早朝コルチゾール・ACTH・TSH/FT4）</strong>を併せて実施してください。";
        } else if (ctx === "HYPO_BRAKE" || ctx === "HYPER_BRAKE") {
          tieMessage = "<strong>" + top.name + " と " + second.name + " が複合的に補正ペースを加速させています（差 " + tieDiff + "%）。</strong>水分側・電解質側の双方からバランスを取り、安全速度域へ減速してください。";
        } else {
          tieMessage = "<strong>" + top.name + " と " + second.name + " の適合度が近接しています（差 " + tieDiff + "%）。</strong>治療方針（特に水制限の可否）の相違点に留意し、循環ボリュームの身体所見および実測尿電解質・尿比重で再評価のうえ最終判断してください。";
        }

        if (third && third.score >= 30 && (top.score - third.score) <= 30) {
          tieThirdNote = third.id === "adrenal_primary"
            ? "※ 3位：<strong>" + third.name + "（" + third.score + "%・1位との差 " + (top.score - third.score) + "%）</strong>も射程圏内です。高K欠如のみで除外せず、早朝コルチゾール・ACTHの測定を推奨します。"
            : third.id === "siadh"
              ? "※ 3位：<strong>" + third.name + "（" + third.score + "%・1位との差 " + (top.score - third.score) + "%）</strong>も射程圏内です。侵襲・薬剤によるSIAD並存および中枢性副腎不全の除外を併せて検討してください。"
              : "※ 3位：<strong>" + third.name + "（" + third.score + "%・1位との差 " + (top.score - third.score) + "%）</strong>も射程圏内のため併せて鑑別してください。";
        }
      }

      const siadhInTop3Tie =
        top.id === "siadh" ||
        (isTie && second && second.id === "siadh") ||
        (isTie && third && third.id === "siadh" && (top.score - third.score) <= 30);
      const showCentralAiGate =
        r.kToday < 4.8 &&
        ((ctx === "HYPO_CAUSE" && siadhInTop3Tie) ||
         (subHypoCandidates.length > 0 && subHypoCandidates.some((c) => c.id === "siadh" && c.score >= 35)));

      return {
        mode: "B", primaryContext: ctx,
        modeLabel, sectionTitle,
        renalPhase: "", phaseTags: [], candidates, top, subHypoCandidates,
        isTie, tieSecond: second, tieThird: third, tieDiff, tieTitle, tieMessage, tieThirdNote,
        showCentralAiGate,
        showAcuteHyperNote: ctx === "HYPER_BRAKE",
        showRapidDropWarning: ctx === "HYPO_CAUSE" && !!naS1.isRapidDropAlert
      };
    }

    // =========================================================================
    // 7. 入力7ブロックの重要度連動リアルタイム・ハイライト ＆ クイックナビバー
    // =========================================================================
    function setBlockHighlight(blockId, chipId, level, text) {
      const box = document.getElementById(blockId);
      const chip = document.getElementById(chipId);
      if (box) {
        box.classList.remove("hl-ok", "hl-warn", "hl-orange", "hl-danger");
        box.classList.add("hl-" + level);
      }
      if (chip) {
        chip.className = "status-chip chip-" + level;
        const iconMap = { ok: "🟢", warn: "🟡", orange: "🟠", danger: "🔴" };
        chip.textContent = iconMap[level] + " " + text;
      }
    }

    function updateInputHighlightsAndQuickNav(r, naS1, kS1, step2) {
      const sevOrder = { ok: 0, warn: 1, orange: 2, danger: 3 };
      const pickHigher = (cur, next) => (sevOrder[next.level] > sevOrder[cur.level] ? next : cur);

      // (1) 血清Naブロック
      let naHl = { level: naS1.level, text: naS1.badge };
      if (r.naBase <= 120 && sevOrder[naHl.level] < sevOrder.orange) {
        naHl = { level: "orange", text: "ODS最高リスク群" };
      }
      setBlockHighlight("block-na", "chip-na", naHl.level, naHl.text);

      // (2) 血清Kブロック
      let kHl = { level: kS1.level, text: kS1.badge };
      if (r.kToday < 3.5 && (naS1.isFastOrOver || r.naBase < 125)) {
        kHl = pickHigher(kHl, { level: "danger", text: "K補充→Na過補正注意" });
      }
      setBlockHighlight("block-k", "chip-k", kHl.level, kHl.text);

      // (3) 腎機能ブロック
      let renalHl = { level: "ok", text: "安定 (eGFR " + r.egfrToday.toFixed(0) + ")" };
      const crDiff = r.crToday - r.crBase;
      const crRatio = r.crToday / r.crBase;
      if (crDiff >= 0.3 || crRatio >= 1.5) renalHl = { level: "orange", text: "AKI警戒 (Cr " + fmtSign(crDiff, 2) + ")" };
      else if (crDiff >= 0.2 || crRatio >= 1.2) renalHl = { level: "warn", text: "Cr軽度上昇 (" + fmtSign(crDiff, 2) + ")" };
      else if (r.bunCrRatio > 20 && r.bunToday >= 25) renalHl = { level: "warn", text: "BUN/Cr比高値 (" + r.bunCrRatio.toFixed(1) + ")" };
      else if (r.egfrToday < 30) renalHl = { level: "warn", text: "高度CKD (eGFR " + r.egfrToday.toFixed(0) + ")" };
      setBlockHighlight("block-renal", "chip-renal", renalHl.level, renalHl.text);

      // (4) 詳細キャリブレーションブロック
      let calibHl = { level: "ok", text: "体液・整合性 適正" };
      if (r.isUrineInconsistent) calibHl = { level: "danger", text: "予測尿量 不整合(入力確認)" };
      else if (r.deltaVMl >= 1500 || r.effectiveWeightDiffKg >= 1.5) calibHl = { level: "orange", text: "溢水・体重増加警戒" };
      else if (r.deltaVMl <= -1000 || r.effectiveWeightDiffKg <= -1.5) calibHl = { level: "orange", text: "脱水・体重減少警戒" };
      else if (r.isClipped) calibHl = { level: "warn", text: "下限クリップ(入力確認)" };
      else if (!r.useWeightDelta && state.isTodayWeightManuallyEdited && Math.abs(r.wtIoGapMl) >= 500) calibHl = { level: "warn", text: "体重/収支 乖離あり" };
      setBlockHighlight("block-calib", "chip-calib", calibHl.level, calibHl.text);

      // (5) 補液ブロック（5文脈連動）
      const ctx = naS1.primaryContext;
      let ivHl = { level: "ok", text: "補液構成 適正" };
      if (naS1.isEmergencyBrake) ivHl = { level: "danger", text: "緊急ブレーキ切替要" };
      else if (ctx === "HYPO_CAUSE" && r.ivDaily.hasHypotonic) ivHl = { level: "orange", text: "低張液継続を見直し" };
      else if (ctx === "HYPER_BRAKE" && r.ivDaily.hasHypotonic) ivHl = { level: "orange", text: "減速要：低張液→等張/減量検討" };
      else if (ctx === "HYPER_CAUSE" && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) ivHl = { level: "orange", text: "高Na輸液を見直し" };
      else if (ctx === "HYPO_BRAKE" && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) ivHl = { level: "orange", text: "減速要：Na負荷を減量検討" };
      else if (r.kToday > 5.0 && r.ivDaily.kMeq > 0) ivHl = { level: "orange", text: "K含有輸液を中止" };
      setBlockHighlight("block-iv", "chip-iv", ivHl.level, ivHl.text);

      // (6) 食事・飲水ブロック（5文脈連動）
      let dietHl = { level: "ok", text: "経口In 適正" };
      if (ctx === "HYPER_BRAKE" && r.dailyNaBalance < -30) dietHl = { level: "orange", text: "脱塩加速 (Na収支 " + Math.round(r.dailyNaBalance) + ")" };
      else if (ctx === "HYPO_CAUSE" && r.dailyNaBalance < -30 && r.rateNa < 0) dietHl = { level: "orange", text: "Na赤字 (" + Math.round(r.dailyNaBalance) + " mEq/日)" };
      else if (ctx === "HYPO_CAUSE" && r.dailyNaBalance < -30) dietHl = { level: "warn", text: "Na収支マイナス傾向" };
      else if (ctx === "HYPO_CAUSE" && r.deltaVMl > 800 && r.drinkDailyMl >= 1000) dietHl = { level: "warn", text: "飲水制限を検討" };
      else if (ctx === "HYPER_BRAKE" && r.drinkDailyMl >= 800) dietHl = { level: "warn", text: "自由水(飲水)ペース確認" };
      setBlockHighlight("block-diet", "chip-diet", dietHl.level, dietHl.text);

      // (7) 1日平均尿量ブロック
      const uKind = r.useWeightDelta ? "予測尿量" : "実測尿量";
      let urineHl = { level: "ok", text: uKind + " " + r.urineDailyMl + " mL" };
      if (r.isUrineInconsistent) urineHl = { level: "danger", text: "算出不整合 (生値 " + Math.round(r.rawPredictedUrineDailyMl) + " mL)" };
      else if (r.urineDailyMl < 500) urineHl = { level: "orange", text: uKind + " 乏尿・AKI警戒" };
      else if (r.urineDailyMl > 2500) urineHl = { level: naS1.isFastOrOver ? "danger" : "warn", text: uKind + " 多尿・急変警戒" };
      else if (naS1.isHypoRelated && r.rateNa > 0 && (r.predictedSg < 1.006 || r.estUNaK < 60)) urineHl = { level: "warn", text: "尿希釈化・水利尿予兆" };
      setBlockHighlight("block-urine", "chip-urine", urineHl.level, urineHl.text);

      // クイックナビバーのチップ構築
      const navContainer = document.getElementById("quick-nav-chips");
      const chips = [];
      const naIcon = naS1.icon;
      const kIcon = kS1.icon;
      chips.push({ sev: naS1.level, target: "step1-section", label: naIcon + " Na: " + naS1.badge });
      chips.push({ sev: kS1.level, target: "step1-section", label: kIcon + " K: " + kS1.badge });

      const counts = { danger: 0, orange: 0, warn: 0 };
      step2.issues.forEach((it) => { if (counts[it.sev] !== undefined) counts[it.sev]++; });
      if (counts.danger > 0) chips.push({ sev: "danger", target: "step2-section", label: "🔴 緊急課題 " + counts.danger + "件" });
      if (counts.orange > 0) chips.push({ sev: "orange", target: "step2-section", label: "🟠 要介入 " + counts.orange + "件" });
      if (counts.warn > 0)   chips.push({ sev: "warn", target: "step2-section", label: "🟡 要確認 " + counts.warn + "件" });
      if (step2.issues.length === 0) chips.push({ sev: "ok", target: "step2-section", label: "🟢 抽出課題なし" });

      navContainer.innerHTML =
        '<span class="quick-nav-title">🔍 リアルタイム検出:</span>' +
        chips.map((c) => '<button type="button" class="qnav-chip sev-' + c.sev + '" onclick="scrollToEl(\'' + c.target + '\')">' + c.label + "</button>").join("");
    }

    // =========================================================================
    // 8. 各結果セクションのレンダリング
    // =========================================================================
    function renderIvSlots(days) {
      const container = document.getElementById("iv-slots-container");
      // 既存スロット数が同じならDOMを破棄せず計算テキストのみ更新（入力中フォーカス維持＆ブレ防止）
      const existingCards = container.querySelectorAll(".slot-card");
      if (existingCards.length === state.ivSlots.length) {
        state.ivSlots.forEach((slot, idx) => {
          const card = existingCards[idx];
          const f = getFluid(slot.fluidId);
          const periodMl = slot.dailyMl * days;
          const periodNa = Math.round((periodMl / 1000) * f.na);
          const periodK = Math.round((periodMl / 1000) * f.k);
          const sel = card.querySelector(".slot-select");
          if (sel && document.activeElement !== sel && sel.value !== slot.fluidId) sel.value = slot.fluidId;
          const inp = card.querySelector(".vol-spinner");
          if (inp) {
            inp.step = String(f.step || 100);
            const dispVal = slot.isBlank ? "" : String(slot.dailyMl);
            if (document.activeElement !== inp && inp.value !== dispVal) inp.value = dispVal;
          }
          const pill = card.querySelector(".total-pill");
          if (pill) pill.textContent = "期間計(" + days + "日): " + periodMl.toLocaleString() + " mL";
          const btm = card.querySelector(".slot-bottom");
          if (btm) {
            const leftInfo = f.isAdditive
              ? "混注(1日): <strong>Na " + Math.round((slot.dailyMl / 1000) * f.na) + " / K " + Math.round((slot.dailyMl / 1000) * f.k) + " mEq</strong> ｜ 刻み <strong>" + (f.step || 10) + " mL</strong>"
              : "1日平均: <strong>" + (slot.dailyMl / 24).toFixed(1) + " mL/hr</strong> ｜ 有効陽イオン <strong>" + f.effCation + " mEq/L</strong>";
            btm.innerHTML =
              "<span>" + leftInfo + "</span>" +
              "<span>期間総負荷(" + days + "日): <strong>Na " + periodNa + " mEq / K " + periodK + " mEq</strong></span>";
          }
        });
        return;
      }
      container.innerHTML = state.ivSlots
        .map((slot, idx) => {
          const f = getFluid(slot.fluidId);
          const periodMl = slot.dailyMl * days;
          const periodNa = Math.round((periodMl / 1000) * f.na);
          const periodK = Math.round((periodMl / 1000) * f.k);
          const opts = IV_FLUIDS.map(
            (item) => '<option value="' + item.id + '"' + (item.id === slot.fluidId ? " selected" : "") + ">" + item.name + " [Na:" + item.na + " / K:" + item.k + "]</option>"
          ).join("");

          return (
            '<div class="slot-card">' +
              '<div class="slot-top">' +
                '<span class="slot-num">#' + (idx + 1) + "</span>" +
                '<div class="slot-select-wrap">' +
                  '<select class="slot-select" aria-label="投与輸液 #' + (idx + 1) + '" onchange="onIvFluidChange(' + idx + ', this.value)">' + opts + "</select>" +
                "</div>" +
                '<div class="slot-vol-group">' +
                  '<span style="font-size:11.5px; font-weight:700; color:#475569;">1日量:</span>' +
                  '<input type="number" class="vol-spinner" value="' + (slot.isBlank ? "" : slot.dailyMl) + '" placeholder="0" step="' + (f.step || 100) + '" min="0" max="10000" onchange="onIvVolChange(' + idx + ', this.value)" oninput="onIvVolChange(' + idx + ', this.value)" />' +
                  '<span class="unit-text">mL/日</span>' +
                  '<span class="total-pill">期間計(' + days + "日): " + periodMl.toLocaleString() + " mL</span>" +
                  (state.ivSlots.length > 1 ? '<button type="button" class="btn-remove" onclick="removeIvSlot(' + idx + ')" title="削除">×</button>' : "") +
                "</div>" +
              "</div>" +
              '<div class="slot-bottom">' +
                "<span>" + (f.isAdditive
                  ? "混注(1日): <strong>Na " + Math.round((slot.dailyMl / 1000) * f.na) + " / K " + Math.round((slot.dailyMl / 1000) * f.k) + " mEq</strong> ｜ 刻み <strong>" + (f.step || 10) + " mL</strong>"
                  : "1日平均: <strong>" + (slot.dailyMl / 24).toFixed(1) + " mL/hr</strong> ｜ 有効陽イオン <strong>" + f.effCation + " mEq/L</strong>") + "</span>" +
                "<span>期間総負荷(" + days + "日): <strong>Na " + periodNa + " mEq / K " + periodK + " mEq</strong></span>" +
              "</div>" +
            "</div>"
          );
        })
        .join("");
    }

    function renderStep1(r, naS1, kS1) {
      document.getElementById("step1-triage-grid").innerHTML =
        '<div class="triage-card level-' + naS1.level + '">' +
          '<div class="triage-head">' +
            '<span class="triage-domain">💧 血清Na 軌道トリアージ（遷移 #' + naS1.transId + ": " + naS1.transLabel + "）</span>" +
            '<span class="triage-badge">' + naS1.icon + " " + naS1.badge + "</span>" +
          "</div>" +
          '<div class="triage-metrics">' +
            '<span class="triage-main-val">' + r.naBase + " → " + r.naToday + ' <span style="font-size:12px;">mEq/L</span></span>' +
            '<span class="triage-sub-val">（' + fmtSign(r.rateNa, 1) + " mEq/L/日 ／ 累積 " + fmtSign(r.deltaNa, 0) + "）</span>" +
          "</div>" +
          '<span class="triage-phase-tag">' + naS1.phaseTitle + "</span>" +
          '<div class="triage-summary">' + naS1.summary + "</div>" +
        "</div>" +
        '<div class="triage-card level-' + kS1.level + '">' +
          '<div class="triage-head">' +
            '<span class="triage-domain">⚡ 血清K 軌道トリアージ（遷移 #' + kS1.transId + ": " + kS1.transLabel + (kS1.isOverride ? "・絶対値優先" : "") + "）</span>" +
            '<span class="triage-badge">' + kS1.icon + " " + kS1.badge + "</span>" +
          "</div>" +
          '<div class="triage-metrics">' +
            '<span class="triage-main-val">' + r.kBase.toFixed(1) + " → " + r.kToday.toFixed(1) + ' <span style="font-size:12px;">mEq/L</span></span>' +
            '<span class="triage-sub-val">（' + fmtSign(r.rateK, 2) + " mEq/L/日 ／ 累積 " + fmtSign(r.deltaK, 1) + "）</span>" +
          "</div>" +
          '<span class="triage-phase-tag">推定 U-K ' + r.estUK.toFixed(0) + " mEq/L（日排泄 " + Math.round(r.dailyUrineK) + " mEq/日 / U-K:Cr比 " + r.estUKCrRatio.toFixed(0) + "）</span>" +
          '<div class="triage-summary">' + kS1.summary + "</div>" +
        "</div>";
    }

    function renderStep2(r, step2) {
      const stack = document.getElementById("step2-issues-stack");
      const badge = document.getElementById("issue-count-badge");
      const list = step2.issues;
      badge.textContent = "抽出 " + list.length + " 件";
      badge.className = "pill-info " + (list.length === 0 ? "neutral" : "warn");

      if (list.length === 0) {
        stack.innerHTML = '<div class="issue-ok-banner">✅ 5軸監視レーダーで特段の懸念・問題点は抽出されませんでした。現行管理を継続してください。</div>';
        return;
      }

      const sevIcon = { danger: "🔴", orange: "🟠", warn: "🟡" };
      stack.innerHTML = list
        .map((item) => {
          let extra = "";
          if (item.isClipDetail) {
            extra =
              '<div class="clip-subgrid">' +
                '<div class="clip-check-box"><strong>① 未計上の「隠れNa負荷」確認</strong>抗菌薬溶解用生食（1日200〜400 mLで30〜60 mEq）、メイロン、食塩錠、食事塩分の過小入力を確認。</div>' +
                '<div class="clip-check-box"><strong>② 本日体重の測定誤差確認</strong>着衣・食後等で +0.5〜1.0 kg 高めに測られるとTBW増が過大評価され、U-Naが0へ張り付きます。</div>' +
                '<div class="clip-check-box"><strong>③ 不感蒸泄の過小評価確認</strong>発熱・頻呼吸・発汗で純水喪失が多いと濃縮効果が過小評価され、見かけ上Na貯留が増えます。</div>' +
              "</div>" +
              '<div class="sensitivity-bar">' +
                '<span><strong style="color:#0f766e;">🔍 感度チェック:</strong> In/Out収支（ΔV ' + fmtSign(r.deltaVioL * 1000, 0) + " mL）→ <strong>U-Na " + r.altIoSol.estUNa.toFixed(0) + " / U-K " + r.altIoSol.estUK.toFixed(0) + "</strong> ｜ 体重変化0kg仮定 → <strong>U-Na " + r.altZeroSol.estUNa.toFixed(0) + " / U-K " + r.altZeroSol.estUK.toFixed(0) + " mEq/L</strong></span>" +
                '<button type="button" class="btn-switch-dv" onclick="setDeltaVMode(\'' + (r.useWeightDelta ? "io" : "weight") + '\')">' + (r.useWeightDelta ? "💧 In/Out収支モードへ切替" : "⚖️ 実測体重モードへ切替") + "</button>" +
              "</div>";
          } else if (item.isGapSwitch) {
            extra =
              '<div class="sensitivity-bar">' +
                '<span style="color:#475569;">ワンクリックで水分収支（ΔV）の算出元を切り替えて結果を比較できます。</span>' +
                '<button type="button" class="btn-switch-dv" onclick="setDeltaVMode(\'' + (r.useWeightDelta ? "io" : "weight") + '\')">' + (r.useWeightDelta ? "💧 In/Out収支モードへ切替" : "⚖️ 実測体重モードへ切替") + "</button>" +
              "</div>";
          }
          return (
            '<div class="issue-card sev-' + item.sev + '">' +
              '<div class="issue-head">' +
                '<span class="issue-title">' + sevIcon[item.sev] + " " + item.title + "</span>" +
                '<span class="issue-radar-tag">' + item.radar + "</span>" +
              "</div>" +
              '<div class="issue-body">' + item.body + "</div>" +
              extra +
            "</div>"
          );
        })
        .join("");
    }

    function renderKpiDecompTubular(r) {
      const balStr = (r.deltaVMl >= 0 ? "+" : "") + r.deltaVMl.toLocaleString();
      const balCls = r.deltaVMl > 300 ? "sky" : r.deltaVMl < -300 ? "amber" : "emerald";
      document.getElementById("kpi-grid-3col").innerHTML =
        '<div class="kpi-card">' +
          "<div>" +
            '<div class="kpi-header"><span>推定 尿中電解質 (' + (r.days * 24) + 'h平均)</span><span style="color:#fda4af;">U-Na+K ' + r.estUNaK.toFixed(0) + " mEq/L</span></div>" +
            '<div class="kpi-main-row"><span class="kpi-val rose">Na ' + r.estUNa.toFixed(0) + '</span><span class="kpi-unit">/</span><span class="kpi-val sky">K ' + r.estUK.toFixed(0) + '</span><span class="kpi-unit">mEq/L</span></div>' +
          "</div>" +
          '<div class="kpi-footer">' +
            '<div class="kpi-line"><span>1日排泄量目安</span><strong>Na ' + Math.round(r.dailyUrineNa) + " / K " + Math.round(r.dailyUrineK) + " mEq/日</strong></div>" +
            '<div class="kpi-line"><span>補正前 単純逆算U-K参考</span><strong style="color:#94a3b8;">' + r.simpleUKConc.toFixed(0) + " mEq/L (便排泄 " + Math.round(r.giRate * 100) + "%)</strong></div>" +
          "</div>" +
        "</div>" +
        '<div class="kpi-card">' +
          "<div>" +
            '<div class="kpi-header"><span>変化スピード ＆ 累積水分収支</span><span>' + (r.useWeightDelta ? "実測体重ΔV" : "In/Out収支ΔV") + "</span></div>" +
            '<div class="kpi-main-row"><span class="kpi-val ' + balCls + '">' + balStr + '</span><span class="kpi-unit">mL</span><span style="font-size:11px; color:#cbd5e1; font-weight:700;">（ΔNa ' + fmtSign(r.deltaNa, 0) + " / ΔK " + fmtSign(r.deltaK, 1) + "）</span></div>" +
          "</div>" +
          '<div class="kpi-footer">' +
            '<div class="io-pill-box"><span style="font-weight:800; color:#38bdf8;">IN(' + r.days + "日)</span><span>輸液 <strong>" + Math.round(r.ivDaily.volMl * r.days).toLocaleString() + "</strong> / 経口 <strong>" + Math.round(r.oralDailyWaterMl * r.days).toLocaleString() + "</strong> mL</span></div>" +
            '<div class="io-pill-box"><span style="font-weight:800; color:#fbbf24;">OUT(' + r.days + "日)</span><span>" + (r.useWeightDelta ? "予測尿 " : "実測尿 ") + "<strong>" + Math.round(r.urineDailyMl * r.days).toLocaleString() + "</strong> / 不感 <strong>" + Math.round(r.insensibleDailyMl * r.days).toLocaleString() + "</strong> / 排便 <strong>" + Math.round(r.stoolDailyMl * r.days).toLocaleString() + "</strong> mL</span></div>" +
          "</div>" +
        "</div>" +
        '<div class="kpi-card">' +
          "<div>" +
            '<div class="kpi-header"><span>予想尿比重 (Predicted SG)</span><span>推定Posm ' + r.estPOsm.toFixed(0) + "</span></div>" +
            '<div class="kpi-main-row"><span class="kpi-val emerald">' + r.predictedSg.toFixed(3) + '</span><span class="kpi-unit">（Uosm ' + r.estUOsm.toFixed(0) + " mOsm/kg）</span></div>" +
          "</div>" +
          '<div class="kpi-footer">' +
            '<div class="kpi-line"><span>日Na収支 (投与 − 尿排泄)</span><strong style="color:' + (r.dailyNaBalance < -30 ? "#fda4af" : r.dailyNaBalance > 30 ? "#38bdf8" : "#34d399") + ';">' + fmtSign(r.dailyNaBalance, 0) + " mEq/日</strong></div>" +
            '<div class="kpi-line"><span>' + (r.useWeightDelta ? "実測体重" : "予測体重") + ' / eGFR</span><strong>' + r.weightBase.toFixed(1) + "→" + r.predictedWeightToday.toFixed(1) + " kg / " + r.egfrToday.toFixed(1) + "</strong></div>" +
          "</div>" +
        "</div>";

      // 要因分解バー
      const maxM = Math.max(2.0, Math.abs(r.dilutionContrib), Math.abs(r.cationContrib), Math.abs(r.deltaNa));
      const wPct = clamp((Math.abs(r.dilutionContrib) / maxM) * 100, 4, 100);
      const cPct = clamp((Math.abs(r.cationContrib) / maxM) * 100, 4, 100);
      const wTitle = r.dilutionContrib < -0.2 ? "水分プラスによる希釈寄与" : r.dilutionContrib > 0.2 ? "水分マイナスによる濃縮寄与" : "水分収支変化ほぼなし";
      const cTitle = r.cationContrib < -0.2 ? "陽イオン(Na+K)体外喪失による低下寄与" : r.cationContrib > 0.2 ? "陽イオン(Na+K)体内貯留による上昇寄与" : "陽イオン収支ほぼ均衡";

      document.getElementById("decomp-panel").innerHTML =
        '<div class="decomp-header">' +
          '<div class="decomp-title">📊 血清Na変化の要因分解（水分収支による希釈/濃縮 vs 電解質収支の寄与）</div>' +
          '<div class="decomp-eq">実測 ΔS-Na (' + fmtSign(r.deltaNa, 0) + ") ＝ 水分寄与 (" + fmtSign(r.dilutionContrib, 1) + ") ＋ 電解質寄与 (" + fmtSign(r.cationContrib, 1) + ") mEq/L</div>" +
        "</div>" +
        '<div class="decomp-grid-2">' +
          '<div class="factor-card">' +
            '<div class="factor-top"><span style="color:#0369a1;">💧 ' + wTitle + '</span><span style="color:#0284c7; font-size:14px;">' + fmtSign(r.dilutionContrib, 1) + " mEq/L</span></div>" +
            '<div class="bar-track"><div class="bar-fill-water" style="width:' + wPct + '%;"></div></div>' +
            '<div class="factor-desc">採用ΔV <strong>' + fmtSign(r.deltaVMl, 0) + " mL</strong>（TBW " + r.tbwBase.toFixed(1) + " → " + r.tbwToday.toFixed(1) + " L）のみによる純粋な希釈・濃縮効果です。</div>" +
          "</div>" +
          '<div class="factor-card">' +
            '<div class="factor-top"><span style="color:#be123c;">⚡ ' + cTitle + '</span><span style="color:#be123c; font-size:14px;">' + fmtSign(r.cationContrib, 1) + " mEq/L</span></div>" +
            '<div class="bar-track"><div class="bar-fill-cation" style="width:' + cPct + '%;"></div></div>' +
            '<div class="factor-desc">体内総陽イオン増減（<strong>' + fmtSign(r.deltaBodyNaK, 0) + " mEq</strong>）と日Na収支（<strong>" + fmtSign(r.dailyNaBalance, 0) + " mEq/日</strong>）の寄与分です。</div>" +
          "</div>" +
        "</div>";

      // 尿細管指標 4カード
      document.getElementById("est-ucr-label").textContent = "※ 推算U-Cr (" + r.estUCrMgDl.toFixed(0) + " mg/dL) を用いて自動算出";
      const fenaB = r.estFeNa < 1.0 ? { c: "tb-amber", t: "< 1.0%：腎前性Na保持" } : r.estFeNa >= 2.0 ? { c: "tb-red", t: "≥ 2.0%：腎性Na喪失 / CKD適応" } : { c: "tb-blue", t: "1.0〜2.0%：中間域" };
      const fekB = r.kToday < 3.5 && r.estFeK >= 10 ? { c: "tb-red", t: "低K下で高値：腎性K喪失" } : r.kToday > 5.0 && r.estFeK < 10 ? { c: "tb-amber", t: "高K下で低値：K排泄不全" } : { c: "tb-green", t: "標準排泄域" };
      const ukcrB = r.kToday < 3.5 && r.estUKCrRatio > 15 ? { c: "tb-red", t: "> 15：腎性K喪失を示唆" } : r.kToday < 3.5 ? { c: "tb-green", t: "≤ 15：腎のK保持は正常" } : { c: "tb-blue", t: "参考レンジ" };
      let ttkgValHtml = '<span style="font-size:15px; color:#64748b;">適用外</span>';
      let ttkgB = { c: "tb-gray", t: "Uosm ≤ Posm または U-Na < 25" };
      if (r.isTtkgValid) {
        ttkgValHtml = r.estTtkg.toFixed(1);
        ttkgB = r.estTtkg >= 7.0 ? { c: "tb-red", t: "≥ 7.0：アルドステロン作用亢進" } : r.estTtkg <= 4.0 ? { c: "tb-amber", t: "≤ 4.0：アルドステロン作用低下" } : { c: "tb-green", t: "4.0〜7.0：標準域" };
      }

      const fenaLoopNote = r.diuretics && r.diuretics.loop
        ? " <strong style='color:#92400e;'>※ループ利尿薬使用中のため偽高値に注意（FEUN等で評価）</strong>"
        : "";

      document.getElementById("tubular-grid-4").innerHTML =
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 FENa</span><span>Na排泄率</span></div><div class="tubular-val">' + r.estFeNa.toFixed(2) + ' <span style="font-size:12px;">%</span></div><span class="tbadge ' + fenaB.c + '">' + fenaB.t + '</span><div class="tubular-note">1%未満で腎前性Na保持、2%以上で尿細管Na喪失・CKD適応排泄を示唆します。' + fenaLoopNote + '</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 FEK</span><span>K排泄率</span></div><div class="tubular-val">' + r.estFeK.toFixed(1) + ' <span style="font-size:12px;">%</span></div><span class="tbadge ' + fekB.c + '">' + fekB.t + '</span><div class="tubular-note">糸球体濾過Kに対する尿中排泄割合。CKD進行時は残存ネフロン適応で高値となります。</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 U-K / Cr 比</span><span>随時尿K喪失指標</span></div><div class="tubular-val">' + r.estUKCrRatio.toFixed(0) + ' <span style="font-size:12px;">mEq/gCr</span></div><span class="tbadge ' + ukcrB.c + '">' + ukcrB.t + '</span><div class="tubular-note">低K血症時に 15 mEq/gCr 超であれば腎臓からの不適切なK喪失（腎性）と判定します。</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 TTKG</span><span>集合管K分泌勾配</span></div><div class="tubular-val">' + ttkgValHtml + '</div><span class="tbadge ' + ttkgB.c + '">' + ttkgB.t + '</span><div class="tubular-note">Uosm &gt; Posm かつ U-Na ≥ 25 を満たす場合のみ算出。アルドステロン作用を評価します。</div></div>';
    }

    function renderStep3(r, naS1, step2, step3) {
      const periodStr = r.days === 1 ? "過去24時間" : r.days === 2 ? "過去48時間" : "過去72時間";
      const ctx = step3.primaryContext;
      const diu = r.diuretics || { thiazide: false, loop: false, mra: false, vaptan: false, any: false, labels: [] };
      let topBlockHtml = "";

      if (ctx === "ON_TRACK") {
        topBlockHtml =
          '<div class="ai-sec">' +
            '<div class="ai-sec-head"><span>' + step3.sectionTitle + '</span><span class="tbadge tb-green">🟢 適正軌道</span></div>' +
            '<div class="phase-box">' +
              '<div style="font-size:13px; font-weight:800; color:#166534;">現在の腎応答フェーズ：' + step3.renalPhase + "</div>" +
              '<div class="phase-tags-row">' + step3.phaseTags.map((t) => '<span class="tbadge tb-blue">' + t + "</span>").join("") + "</div>" +
              '<div class="ai-prose">' + periodStr + "で S-Na は <strong>" + r.naBase + " → " + r.naToday + " mEq/L（" + fmtSign(r.rateNa, 1) + " mEq/L/日）</strong>と安全域内で順調に推移しており、現行のNa補正方針は機能しています。異常病態ラベルは当てはめず、<strong>現行ベースを維持（正常到達時はギアダウン）しながら、STEP 2で抽出された副次的課題（" + step2.issues.length + "件）のみへピンポイント介入することを推奨します。</strong></div>" +
            "</div>" +
          "</div>";
      } else {
        const top = step3.top;
        const rapidDropHtml = step3.showRapidDropWarning
          ? '<div class="rapid-drop-box">🚨 <strong>急速低下・脳浮腫警戒：</strong>24時間あたり <strong>' + fmtSign(r.rateNa, 1) + " mEq/L（累積 " + fmtSign(r.deltaNa, 0) + " mEq/L）</strong> と極めて急速に低Na域へ転落しています。急性低Na発症に伴う<strong>脳浮腫・意識障害・痙攣リスク</strong>に厳重警戒し、以下の原因病態（副腎不全・SIAD・希釈性等）への介入と同時に神経症状・2〜4時間ごとの採血フォローを推奨します。</div>"
          : "";

        const acuteHyperHtml = step3.showAcuteHyperNote
          ? '<div class="acute-note-box">ℹ️ <strong>慢性／急性高Na血症に関する安全注記：</strong>本アラートは発症48時間以上の<strong>慢性高Na血症</strong>を前提に、安全重視で脳浮腫予防の減速（-8〜-10 mEq/L/日以内）を推奨しています。<strong>発症48時間以内の急性高Na血症が明確な場合は、急速な補正も臨床的に許容されます。</strong></div>'
          : "";

        const subHypoHtml = (step3.subHypoCandidates && step3.subHypoCandidates.length > 0)
          ? '<div class="sub-hypo-panel">' +
              '<div class="sub-hypo-head"><span>🔎 補助鑑別：低Na域（' + r.naToday + ' mEq/L）へ転落した背景病態（上位3候補）</span><span class="tbadge tb-blue">緊急ブレーキと並行して検索</span></div>' +
              '<div class="diff-grid">' +
                step3.subHypoCandidates.map((c, idx) =>
                  '<div class="diff-card">' +
                    "<div>" +
                      '<div class="diff-top-row"><span class="diff-badge">背景 #' + (idx + 1) + '</span><span class="diff-score">適合度 ' + c.score + "%</span></div>" +
                      '<div class="diff-name" style="margin-top:4px;">' + c.name + "</div>" +
                      '<div class="score-bar-bg" style="margin-top:4px;"><div class="score-bar-fill" style="width:' + c.score + '%;"></div></div>' +
                      '<div class="diff-reason" style="margin-top:5px;">・' + c.reasons.slice(0, 3).join("<br />・") + "</div>" +
                    "</div>" +
                  "</div>"
                ).join("") +
              "</div>" +
            "</div>"
          : "";

        const tieHtml = step3.isTie
          ? '<div class="tie-alert-box">' +
              '<div class="tie-alert-head"><span>' + step3.tieTitle + '</span><span class="tbadge tb-amber">断定回避・鑑別/並存考慮</span></div>' +
              '<div class="ai-prose" style="font-size:12px;">' + step3.tieMessage + "</div>" +
              (step3.tieThirdNote ? '<div class="tie-third-note">' + step3.tieThirdNote + "</div>" : "") +
            "</div>"
          : "";

        const centralAiHtml = step3.showCentralAiGate
          ? '<div class="central-ai-box">' +
              '<div class="central-ai-head"><span>🧠 SIAD/SIADH連動・必須除外ゲート：中枢性副腎不全・甲状腺機能低下症</span><span class="tbadge tb-purple">数値上SIADと区別不能</span></div>' +
              '<div class="ai-prose" style="font-size:12px;">' +
                '<strong>【検査推奨】</strong>数値プロファイル上は中枢性副腎不全（ACTH欠損・ステロイド離脱等）と100%重複します。SIADH/SIADと確定する前に<strong>早朝コルチゾール・ACTH（およびTSH/FT4）の測定</strong>を推奨します。<br />' +
                '<strong>【治療上の落とし穴（ODS警戒）】</strong>副腎不全に対して<strong>ステロイド補充を開始すると、ADH抑制が解除されて数時間以内に劇的な水利尿とS-Na急上昇（過補正・ODS）が起きやすい</strong>ため、補充開始後は尿量・尿比重・S-Naの頻回チェックが必要です。' +
              "</div>" +
            "</div>"
          : "";

        const diffCardsHtml = step3.candidates
          .map((c, idx) =>
            '<div class="diff-card ' + (idx === 0 ? "top-match" : "") + '" style="' + (c.score <= 5 ? "opacity:0.65;" : "") + '">' +
              "<div>" +
                '<div class="diff-top-row"><span class="diff-badge">' + (idx === 0 ? "★ 最有力" : "候補 #" + (idx + 1)) + '</span><span class="diff-score">適合度 ' + c.score + "%</span></div>" +
                '<div class="diff-name" style="margin-top:5px;">' + c.name + "</div>" +
                '<div class="score-bar-bg" style="margin-top:5px;"><div class="score-bar-fill" style="width:' + c.score + '%;"></div></div>' +
                '<div class="diff-reason" style="margin-top:6px;">・' + c.reasons.join("<br />・") + "</div>" +
              "</div>" +
            "</div>"
          )
          .join("");

        topBlockHtml =
          '<div class="ai-sec">' +
            '<div class="ai-sec-head"><span>' + step3.sectionTitle + '</span><span class="tbadge ' + top.policyCls + '">最有力: ' + top.name + "</span></div>" +
            '<div class="ai-prose">STEP 1の軌道判定（<strong>' + naS1.badge + "</strong>）と要因分解（水分寄与 " + fmtSign(r.dilutionContrib, 1) + " / 電解質寄与 " + fmtSign(r.cationContrib, 1) + " mEq/L）の結果、<strong>【" + top.name + "】（適合度 " + top.score + "%）が最も強く予想されるため</strong>、" + top.reasons[0] + "に注意し、<strong>" + top.policy + "</strong>を軸とした処方調整を推奨します。</div>" +
            rapidDropHtml +
            acuteHyperHtml +
            tieHtml +
            centralAiHtml +
            '<div class="diff-grid">' + diffCardsHtml + "</div>" +
            subHypoHtml +
          "</div>";
      }

      const b1Body =
        "現行の補液（" + Math.round(r.ivDaily.volMl) + " mL/日）・食事・尿排泄ペース（日Na収支 " + fmtSign(r.dailyNaBalance, 0) + " mEq/日）が明日まで続いた場合、<strong>24時間後の予測 S-Na は " + r.nextNa24.toFixed(1) + " mEq/L（" + fmtSign(r.nextDeltaNa24, 1) + "）、予測 S-K は " + r.nextK24.toFixed(1) + " mEq/L</strong>へ推移することが予想されるため、" +
        (r.kToday < 3.5 && (naS1.isHypoRelated || r.rateNa > 0)
          ? "K補充による追加のS-Na押し上げ（K 40 mEq保持で約 +" + r.naRisePer40K.toFixed(1) + " mEq/L）も合算したペース配分に注意し、"
          : "安全域逸脱に注意し、") +
        "次項のアクションを推奨します。";

      let b2BadgeHtml = "";
      let b2Body = "";
      let b3Body = "";
      let retestLabel = "12〜24時間後";
      let b4Body = "";

      if (ctx === "ON_TRACK") {
        const isDone = naS1.transId === 2 || naS1.transId === 8;
        b2BadgeHtml = '<span class="tbadge tb-green">' + (isDone ? "補正完了・維持へ移行" : "現行Na方針を原則維持") + "</span>";
        b2Body = isDone
          ? "目標の正常Na域（" + r.naToday + " mEq/L）へ安全に到達したため、<strong>同じ補正強度を続けることによるオーバーシュートに注意し、維持方針へギアダウンすることを推奨します。</strong>"
          : "現行レジメンで S-Na が安全域内（" + fmtSign(r.rateNa, 1) + " mEq/L/日）で順調に推移しているため、<strong>Na補正方針の無理な変更や過度な水制限は不要</strong>です。STEP 2の副次課題へのピンポイント対応に注力してください。";

        const pins = [];
        if (r.kToday < 3.5) pins.push("低K血症（" + r.kToday.toFixed(1) + " mEq/L）に対し<strong>KCL 20〜40 mEq/日の追加補充</strong>（および血清Mg確認）を行いつつ、Edelman効果（約 +" + r.naRisePer40K.toFixed(1) + " mEq/L/40mEqK）を見込んでNa負荷を微調整");
        else if (r.kToday > 5.0) pins.push("高K血症に対し<strong>K含有輸液" + (diu.mra ? "・MRA" : "") + "の中止および排便管理</strong>を実施");
        if (r.crToday - r.crBase >= 0.2) pins.push("Cr軽度上昇に対し過度なマイナス収支を避け循環ボリュームを維持");
        if (pins.length === 0) pins.push("現行の補液・飲水・食事バランスを維持し、食事摂取量に応じて微調整");
        b3Body = "<strong>【Na管理】</strong>" + (isDone ? "補正完了につき維持へギアダウン。" : "現行Na負荷ペースを維持。") + "<br /><strong>【ピンポイント介入】</strong>" + pins.join("。") + "することを推奨します。";

        if (r.predictedSg < 1.006 || r.estUNaK < 60 || diu.vaptan) {
          retestLabel = "6〜12時間後";
          b4Body = "現時点では適正ペースですが、<strong>" + (diu.vaptan ? "バプタン併用中であり水利尿が加速しやすい" : "予想SG " + r.predictedSg.toFixed(3) + " と尿の希釈化が進んでおり、明日以降に水利尿へ転換して急上昇するリスクがある") + "ため</strong>、時間尿量増加に注意し、<strong>6〜12時間後の採血（Na/K/Cr）と実測尿比重の再検を推奨します。</strong>";
        } else {
          b4Body = "安定した推移が予想されますが、食事量やK補充開始に伴いペースが変化する可能性があるため、<strong>12〜24時間後の採血（Na/K/Cr）および実測尿比重での確認を推奨します。</strong>";
        }

      } else if (ctx === "HYPO_BRAKE") {
        const top = step3.top;
        b2BadgeHtml = '<span class="tbadge tb-red">' + (naS1.isEmergencyBrake ? "🚨 ODS緊急ブレーキ最優先" : "⚠️ 上昇減速（ODS警戒）") + "</span>";
        if (top.id === "brake_aquaresis") {
          b2Body = "ADH抑制解除による<strong>水利尿（Aquaresis）転換が上昇加速の主因</strong>と予想されます。<strong>水制限は絶対禁忌</strong>であり、直ちにNa負荷を中止して自由水置換・DDAVPでブレーキをかけることを推奨します。";
          b3Body = "高張・等張輸液" + (diu.vaptan ? "およびバプタン" : "") + "を直ちに中止し、<strong>5%ブドウ糖液（500〜1,000 mLの計画投与または時間尿量と同量置換）</strong>および必要に応じ<strong>DDAVP（2〜4 μg）</strong>を併用することを推奨します。";
        } else if (top.id === "brake_na_k_load") {
          b2Body = "<strong>医原性のNa・K負荷過剰（電解質寄与 +" + r.cationContrib.toFixed(1) + " mEq/L）が上昇加速の主因</strong>と予想されます。直ちに高張・等張液の投与を中止/減量し、5%ブドウ糖液への切替による減速を推奨します。";
          b3Body = "3%NaCl・等張液を中止し、<strong>5%ブドウ糖液（500 mL〜）</strong>へシフト" + (r.kToday < 3.5 ? "（低K補充を継続する場合はEdelman上昇分を5%ブドウ糖液で相殺）" : "") + "することを推奨します。";
        } else {
          b2Body = "<strong>浸透圧利尿や不感蒸泄過多による自由水喪失が上昇を加速</strong>させています。原因溶質・発熱の是正と喪失自由水の補填を推奨します。";
          b3Body = "Na負荷を止め、<strong>5%ブドウ糖液で喪失自由水を定量補填</strong>しつつ、血糖・高BUN・発熱の原因管理を行ってください。";
        }
        retestLabel = naS1.isEmergencyBrake ? "2〜4時間ごと（厳重監視）" : "4〜6時間後";
        b4Body = "低Naからの過補正は<strong>数時間単位でさらに急上昇してODSへ直結しやすい</strong>ため、" + retestLabel + "の血清Na採血と時間尿量・実測尿比重の追跡を推奨します。";

      } else if (ctx === "HYPER_BRAKE") {
        const top = step3.top;
        b2BadgeHtml = '<span class="tbadge ' + (naS1.isEmergencyBrake ? "tb-red" : "tb-amber") + '">' + (naS1.isEmergencyBrake ? "🚨 脳浮腫警戒・緊急減速" : "⚠️ 低下ペース減速推奨") + "</span>";
        if (top.id === "hbrake_desalination") {
          b2Body = "水分増加は乏しい（水分寄与 " + fmtSign(r.dilutionContrib, 1) + "）一方、<strong>高Na回復期の大量Na排泄（推定U-Na " + r.estUNa.toFixed(0) + " mEq/L・日Na収支 " + Math.round(r.dailyNaBalance) + " mEq/日）による脱塩が低下を加速</strong>させています。単純な水制限は脱水を招くため、<strong>投与液のNa密度を引き上げて安全に減速</strong>することを推奨します（※急性発症が明確なら急速補正も許容）。";
          b3Body = "低張液（ソルデム3A・5%ブドウ糖液等）を減量・中止し、<strong>フィジオ140またはヴィーンF等の等張液（1,000 mL/日前後）へシフト</strong>してNa補充密度を上げ、低下目標を <strong>-6〜-8 mEq/L/日以内</strong> に抑えることを推奨します。";
        } else if (top.id === "hbrake_water_overload") {
          b2Body = "<strong>自由水負荷過剰による急速希釈（水分寄与 " + fmtSign(r.dilutionContrib, 1) + " mEq/L）が低下加速の主因</strong>と予想されます。慢性高Naでは脳浮腫リスクがあるため、直ちに自由水投与を減量・中止することを推奨します（※急性発症が明確なら許容）。";
          b3Body = "5%ブドウ糖液・3号液の投与速度を半減〜中止し、必要に応じ<strong>フィジオ140または生理食塩液</strong>へ切り替えて低下ペースを <strong>-6〜-8 mEq/L/日以内</strong> へ調整することを推奨します。";
        } else {
          b2Body = "<strong>尿濃縮の急回復（ADH作用回復・浸透圧利尿停止）に伴い自由水が予想以上に保持</strong>されて急降下しています。抗利尿介入と自由水量の再調整を推奨します（※急性発症が明確なら許容）。";
          b3Body = "DDAVP等の抗利尿介入を見直し、<strong>自由水投与量（5%ブドウ糖液・飲水）を下方修正</strong>して、等張液ベースへ一部シフトすることを推奨します。";
        }
        retestLabel = naS1.isEmergencyBrake ? "2〜4時間ごと（厳重監視）" : "4〜6時間後";
        b4Body = "慢性高Na血症では<strong>-10 mEq/L/日超の急速低下で脳浮腫・意識障害をきたすリスク</strong>があるため、神経症状（頭痛・嘔気・傾眠）の観察と<strong>" + retestLabel + "の血清Na再検</strong>を推奨します。";

      } else {
        // HYPO_CAUSE または HYPER_CAUSE
        const top = step3.top;
        b2BadgeHtml = '<span class="tbadge ' + top.policyCls + '">' + top.policy + "</span>";
        if (top.id === "adrenal_primary") {
          b2Body = diu.mra
            ? "Na喪失×K貯留の解離パターンであり、<strong>MRAの薬理作用が最有力ですが原発性副腎不全の合併も除外が必要なため</strong>、循環虚脱リスクのある水制限は避け、MRA中止・生食補充と内分泌精査を推奨します。"
            : "腎性Na排泄持続・K排泄鈍化などから<strong>原発性副腎不全・低アルドステロン症が強く疑われるため</strong>、<strong>水制限は循環虚脱（副腎クリーゼ）を招くため絶対禁忌</strong>です。直ちに内分泌採血と生食補充・ステロイド検討を推奨します。";
          b3Body = (diu.mra ? "<strong>MRAおよびK含有輸液を即時中止</strong>し、" : "<strong>K含有輸液を即時中止</strong>し、") + "<strong>生理食塩液（1,000〜1,500 mL/日）</strong>で循環・Naを補充しつつ、<strong>早朝コルチゾール・ACTH・レニン・アルドステロン測定</strong>（クリーゼ疑い時は結果待ちせずヒドロコルチゾン検討）を推奨します。";
          retestLabel = "4〜6時間後";
          b4Body = "<strong>ステロイド補充または生食補充を開始すると、ADH抑制解除により数時間以内に急激な水利尿・S-Na過補正（ODS）へ転じやすい</strong>ため、4〜6時間ごとの採血（Na/K）と時間尿量・尿比重の監視を推奨します。";
        } else if (top.id === "csw") {
          b2Body = diu.thiazide
            ? "サイアザイド系利尿薬による腎性Na/K喪失と希釈障害が主因と予想されるため、<strong>原因薬剤の即時中止と等張液・K補充を軸とし、過度な水制限による脱水悪化を避けることを推奨します。</strong>"
            : "低下の主因は水過剰ではなく<strong>正味のNa・K喪失（電解質寄与 " + r.cationContrib.toFixed(1) + " mEq/L、Na赤字 " + Math.round(r.dailyNaBalance) + " mEq/日）が予想されるため</strong>、総水分制限による脱水悪化・Cr上昇に注意し、<strong>水制限は行わず投与液の電解質密度を引き上げることを推奨します。</strong>";
          b3Body = (diu.thiazide ? "<strong>サイアザイド系を中止</strong>し、" : "") + (r.ivDaily.hasHypotonic ? "低張維持液（ソルデム3A等）を中止して、" : "") + "<strong>フィジオ140または生理食塩液（1,000〜1,500 mL/日）</strong>へシフトして1日Na投与量を " + Math.max(150, Math.round(r.dailyUrineNa)) + " mEq以上へ引き上げ、" + (r.kToday < 3.5 ? "腎性K喪失に対し<strong>KCL 20〜40 mEq/日の補充</strong>（Edelman効果でS-Naも約 +" + r.naRisePer40K.toFixed(1) + " 押し上げ）を併用" : "血清Kを確認しつつ補充") + "することを推奨します。";
          retestLabel = "6〜8時間後";
          b4Body = (diu.thiazide ? "サイアザイド中止後および" : "") + "等張液補充で循環血液量が回復した瞬間に<strong>ADHが急停止して水利尿（過補正）へ転換することが予想されるため</strong>、尿量急増と尿比重低下に注意し、<strong>6〜8時間後の採血・尿比重再検を推奨します。</strong>";
        } else if (top.id === "siadh") {
          b2Body = "侵襲・薬剤・加齢等を含む<strong>非浸透圧性ADH分泌（SIAD/SIADH）による不適切な尿濃縮（推定Uosm " + r.estUOsm.toFixed(0) + " > Posm " + r.estPOsm.toFixed(0) + "）</strong>が予想されるため、<strong>生理食塩液でかえって下がる点（Desalination）と中枢性副腎不全の除外（早朝コルチゾール・ACTH測定）</strong>に注意し、低張液中止・水制限または症候性なら3%NaCl投与を推奨します。";
          b3Body = "低張液・不要な等張液を減量・中止し、<strong>総水分（飲水＋輸液）を " + Math.max(500, Math.round(r.urineDailyMl * 0.7)) + " mL/日以下へ制限</strong>、または神経症状があれば <strong>3%NaCl による少量補正</strong>へ切り替えることを推奨します。";
          retestLabel = "6〜8時間後";
          b4Body = "侵襲改善・原因薬剤中止（または中枢性副腎不全判明後のステロイド開始）に伴い突然の希釈尿化（水利尿）へ転じることが予想されるため、<strong>急激な過補正に注意し、6〜8時間後の採血と尿比重確認を推奨します。</strong>";
        } else if (top.id === "edematous") {
          b2Body = "体液過剰（+" + r.deltaVMl + " mL）・希釈優位（水分寄与 " + r.dilutionContrib.toFixed(1) + " mEq/L）から<strong>心不全・肝硬変・ネフローゼ等の浮腫性希釈性低Na（有効循環血漿量低下）</strong>が最有力と予想されます。<strong>等張液負荷は肺うっ血・浮腫を悪化させるため回避</strong>し、厳格な水・Na制限と利尿によるうっ血解除を推奨します。";
          const tgtEdem = Math.max(500, Math.round((r.urineDailyMl + r.insensibleDailyMl - 400) / 100) * 100);
          b3Body = "低張維持液（ソルデム3A等）を中止し、<strong>総水分Inを約 " + tgtEdem.toLocaleString() + " mL/日以下へ制限</strong>のうえ、心エコー・IVC・胸部X線・BNP評価のもと<strong>ループ利尿薬（利尿抵抗性や難治性低Na時はバプタン併用も検討）</strong>による除水を推奨します。" + (r.isPhysioUnreliableUNa ? "併せて実測尿Naと血糖値を確認してください。" : "");
          retestLabel = "6〜8時間後";
          b4Body = "うっ血解除や利尿薬開始に伴い<strong>急激な利尿・過補正、または腎前性AKI・低K血症</strong>へ振れる可能性があるため、時間尿量・体重推移と<strong>6〜8時間後の採血（Na/K/Cr）</strong>を推奨します。";
        } else if (top.id === "ckd") {
          b2Body = "腎機能低下（eGFR " + r.egfrToday.toFixed(1) + "）に伴う最大自由水排泄能の限界を超えた水負荷が予想されるため、<strong>うっ血や希釈性低Naの遷延に注意し</strong>、総水分Inを「実測尿量＋不感蒸泄」以下へ制限することを推奨します。";
          const tgt = Math.max(500, Math.round((r.urineDailyMl + r.insensibleDailyMl - 300) / 100) * 100);
          b3Body = "低張維持液を減量・中止し、<strong>総水分Inを約 " + tgt.toLocaleString() + " mL/日以下</strong>に抑えることを推奨します。";
          retestLabel = "6〜12時間後";
          b4Body = "腎機能低下・乏尿に伴う水・K蓄積の加速が予想されるため、<strong>高K血症・肺うっ血に注意し、6〜12時間後の採血（Na/K/Cr）を推奨します。</strong>";
        } else if (top.id === "aquaresis") {
          b2Body = (diu.vaptan ? "バプタン作用による強力な水利尿が持続しているため、" : "ADH抑制・尿崩症による大量の自由水喪失が起きているため、") + "<strong>水制限は厳禁</strong>です。自由水欠乏の悪化を防ぐため喪失分の自由水補填を推奨します。";
          b3Body = (diu.vaptan ? "<strong>バプタンの休薬・減量</strong>を検討し、" : "") + "<strong>5%ブドウ糖液（時間尿量に合わせた自由水置換）</strong>または自由飲水を確保することを推奨します。";
          retestLabel = "4〜6時間後";
          b4Body = "時間尿量に応じた急激なS-Na変動が起きやすいため、<strong>4〜6時間ごとの採血と時間尿量・尿比重の追跡を推奨します。</strong>";
        } else if (top.id === "pure_water_def") {
          b2Body = "純水欠乏に伴う高Na血症・濃縮脱水（水分寄与 +" + r.dilutionContrib.toFixed(1) + " mEq/L）が予想されるため、<strong>急速低下（-10 mEq/L/日超）による脳浮腫に注意し</strong>、5%ブドウ糖液による計画的な自由水補充を推奨します。";
          b3Body = "<strong>5%ブドウ糖液（1,000〜1,500 mL/日）</strong>を中心に自由水を補充（低下目標 -6〜-8 mEq/L/日）、血圧低下があれば<strong>フィジオ140（500 mL/日）</strong>を併用することを推奨します。";
          retestLabel = "6〜8時間後";
          b4Body = "自由水補充に伴い循環・尿量が回復すると低下ペースが変化するため、<strong>6〜8時間後の採血（Na/K/Cr）を推奨します。</strong>";
        } else {
          b2Body = "<strong>" + top.name + "</strong>が予想されるため、<strong>" + top.policy + "</strong>を軸に処方修正を行うことを推奨します。";
          b3Body = top.policy + "に基づき、現行輸液の組成・投与量を調整することを推奨します。";
          retestLabel = "6〜12時間後";
          b4Body = "治療介入後の尿量・尿比重変化に伴うフェーズ転換に注意し、<strong>6〜12時間後の採血再検を推奨します。</strong>";
        }
      }

      const sg = r.predictedSg;
      const lowTh = Math.max(1.003, sg - 0.007).toFixed(3);
      const highTh = Math.min(1.032, sg + 0.007).toFixed(3);
      const midLo = Math.max(1.001, sg - 0.005).toFixed(3);
      const midHi = Math.min(1.035, sg + 0.005).toFixed(3);

      const nextBannerBadge =
        ctx === "HYPO_BRAKE" ? (naS1.isEmergencyBrake ? "ODS緊急ブレーキ" : "上昇減速ガイド")
        : ctx === "HYPER_BRAKE" ? (naS1.isEmergencyBrake ? "脳浮腫緊急減速" : "低下減速ガイド")
        : ctx === "ON_TRACK" ? "維持＋ピンポイント調整"
        : "処方修正ガイド";
      const nextBannerCls =
        naS1.isEmergencyBrake ? "tb-red"
        : ctx === "ON_TRACK" ? "tb-green"
        : "tb-amber";

      document.getElementById("step3-ai-shell").innerHTML =
        '<div class="ai-banner"><div class="ai-banner-title">🤖 【STEP 3】5文脈ルーター連動・臨床推論レポート ＆ Next 24h アクションガイド</div><span class="ai-mode-pill">' + step3.modeLabel + "</span></div>" +
        '<div class="ai-stack">' +
          topBlockHtml +
          '<div class="ai-sec sec-next">' +
            '<div class="ai-sec-head"><span>STEP 3-B：Next 24h 臨床判断ガイド（4ブロック構成）</span><span class="tbadge ' + nextBannerCls + '">' + nextBannerBadge + "</span></div>" +
            '<div class="sec2-grid-4">' +
              '<div class="sec2-block"><div class="sec2-head"><span>① 24時間後の定量シミュレーション</span><span class="tbadge tb-blue">S-Na ' + r.nextNa24.toFixed(1) + " / S-K " + r.nextK24.toFixed(1) + '</span></div><div class="sec2-body">' + b1Body + "</div></div>" +
              '<div class="sec2-block ' + (naS1.isEmergencyBrake ? "urgent" : "") + '"><div class="sec2-head"><span>② 治療方針コア判定（水制限・減速の可否）</span>' + b2BadgeHtml + '</div><div class="sec2-body">' + b2Body + "</div></div>" +
              '<div class="sec2-block"><div class="sec2-head"><span>③ 具体的処方シフト・微調整案</span><span class="tbadge tb-green">製剤・K補充提案</span></div><div class="sec2-body">' + b3Body + "</div></div>" +
              '<div class="sec2-block"><div class="sec2-head"><span>④ 警戒すべきフェーズ転換 ＆ 再検時期</span><span class="tbadge tb-amber">再検目安: ' + retestLabel + '</span></div><div class="sec2-body">' + b4Body + "</div></div>" +
            "</div>" +
          "</div>" +
          '<div class="ai-sec sec-sg">' +
            '<div class="ai-sec-head"><span>STEP 3-C：緊急尿定性・予想尿比重（Predicted SG: ' + sg.toFixed(3) + '）乖離ガイド</span><span style="font-size:11px; color:#0f766e;">推定Uosm ' + r.estUOsm.toFixed(0) + " mOsm/kg</span></div>" +
            '<div class="sg-grid-3">' +
              '<div class="sg-card low"><div style="font-size:12px; font-weight:800; color:#991b1b;">▼ 実測SG &lt; ' + lowTh + '（予想より大きく低い）</div><div style="font-size:11.5px; color:#475569;"><strong>ADH分泌停止による水利尿（Aquaresis）転換が予想されるため</strong>、急激な過補正（ODS）に注意し、5%ブドウ糖液/DDAVPの準備を推奨します。</div></div>' +
              '<div class="sg-card mid"><div style="font-size:12px; font-weight:800; color:#166534;">● 実測SG ' + midLo + " 〜 " + midHi + '（予想付近）</div><div style="font-size:11.5px; color:#475569;">過去期間の腎応答が現在も維持されていると予想されるため、<strong>推定 U-Na ' + r.estUNa.toFixed(0) + " / U-K " + r.estUK.toFixed(0) + " mEq/L を補液プランナーへ引き継ぐことを推奨します。</strong></div></div>" +
              '<div class="sg-card high"><div style="font-size:12px; font-weight:800; color:#92400e;">▲ 実測SG &gt; ' + highTh + '（予想より大きく高い）</div><div style="font-size:11.5px; color:#475569;"><strong>急激な脱水進行・ADH再上昇、または尿糖・造影剤・蛋白尿の混入が予想されるため</strong>、血糖・循環ボリュームの再確認を推奨します。</div></div>' +
            "</div>" +
          "</div>" +
        "</div>";
    }


    // =========================================================================
    // 8-b. 必須入力チェック・未入力フィールド発光強調 ＆ 結果待機画面
    // =========================================================================
    function validateRequiredInputs() {
      const readNum = (id) => {
        const el = document.getElementById(id);
        if (!el) return null;
        const raw = el.value.trim();
        if (raw === "") return null;
        const v = parseFloat(raw);
        return isNaN(v) ? null : v;
      };

      const isWeight = state.deltaVMode === "weight";
      const readStr = (id) => {
        const el = document.getElementById(id);
        return el ? el.value.trim() : "";
      };

      const specs = [
        { id: "na-base",           block: "block-na",    label: "💧 基準日 血清Na",   isStr: false, ok: (v) => v !== null && v >= 80 && v <= 200 },
        { id: "na-today",          block: "block-na",    label: "💧 本日 血清Na",     isStr: false, ok: (v) => v !== null && v >= 80 && v <= 200 },
        { id: "k-base",            block: "block-k",     label: "⚡ 基準日 血清K",    isStr: false, ok: (v) => v !== null && v >= 1.0 && v <= 9.5 },
        { id: "k-today",           block: "block-k",     label: "⚡ 本日 血清K",      isStr: false, ok: (v) => v !== null && v >= 1.0 && v <= 9.5 },
        { id: "cr-base",           block: "block-renal", label: "🧬 基準日 Cr",       isStr: false, ok: (v) => v !== null && v > 0 },
        { id: "cr-today",          block: "block-renal", label: "🧬 本日 Cr",         isStr: false, ok: (v) => v !== null && v > 0 },
        { id: "bun-today",         block: "block-renal", label: "🧬 本日 BUN",        isStr: false, ok: (v) => v !== null && v > 0 },
        { id: "input-body-type",   block: "block-calib", label: "👤 体格・性別",      isStr: true,  ok: (v) => v !== "" },
        { id: "input-weight-base", block: "block-calib", label: "⚖️ 基準日の体重",    isStr: false, ok: (v) => v !== null && v > 0 }
      ];

      if (isWeight) {
        specs.push({ id: "input-weight-today", block: "block-calib", label: "⚖️ 本日の実測体重", isStr: false, ok: (v) => v !== null && v > 0 });
      } else {
        specs.push({ id: "urine-ml-top", block: "block-calib", syncId: "urine-ml", syncBlock: "block-urine", label: "🚽 1日平均尿量（実測）", isStr: false, ok: (v) => v !== null && v > 0 });
      }

      [
        "na-base", "na-today", "k-base", "k-today",
        "cr-base", "cr-today", "bun-today",
        "input-body-type", "input-weight-base", "input-weight-today", "urine-ml-top", "urine-ml"
      ].forEach((id) => {
        const el = document.getElementById(id);
        if (el) el.classList.remove("req-missing-input");
      });
      ["block-na", "block-k", "block-renal", "block-calib", "block-urine"].forEach((bid) => {
        const b = document.getElementById(bid);
        if (b) b.classList.remove("has-missing-req");
      });

      const missing = [];
      const missingByBlock = {};
      specs.forEach((sp) => {
        const v = sp.isStr ? readStr(sp.id) : readNum(sp.id);
        if (!sp.ok(v)) {
          missing.push(sp);
          const el = document.getElementById(sp.id);
          if (el) el.classList.add("req-missing-input");
          if (sp.syncId) {
            const sel = document.getElementById(sp.syncId);
            if (sel && !sel.disabled) sel.classList.add("req-missing-input");
          }
          missingByBlock[sp.block] = (missingByBlock[sp.block] || 0) + 1;
          const blk = document.getElementById(sp.block);
          if (blk) blk.classList.add("has-missing-req");
          if (sp.syncBlock) {
            missingByBlock[sp.syncBlock] = (missingByBlock[sp.syncBlock] || 0) + 1;
            const sblk = document.getElementById(sp.syncBlock);
            if (sblk) sblk.classList.add("has-missing-req");
          }
        }
      });

      return { missing, missingByBlock };
    }

    function renderIncompleteState(validation) {
      const { missing, missingByBlock } = validation;
      const days = state.days;
      const isWeight = state.deltaVMode === "weight";
      state.lastEval = null;

      updateDeltaVModeVisuals();
      renderIvSlots(days);

      const getVal = (id) => {
        const el = document.getElementById(id);
        if (!el || el.value.trim() === "") return null;
        const n = parseFloat(el.value);
        return isNaN(n) ? null : n;
      };
      const naB = getVal("na-base"), naT = getVal("na-today");
      const kB = getVal("k-base"), kT = getVal("k-today");
      const crT = getVal("cr-today"), bunT = getVal("bun-today"), uaT = getVal("ua-today");
      const wB = getVal("input-weight-base"), wT = getVal("input-weight-today");

      document.getElementById("delta-na-meta").textContent = (naB !== null && naT !== null)
        ? "変化: " + fmtSign(naT - naB, 0) + " (" + fmtSign((naT - naB) / days, 1) + "/日)"
        : "変化: —（必須未入力）";
      document.getElementById("na-zone-meta").textContent = (naB !== null && naT !== null)
        ? ({ hypo: "低Na", normal: "正常", hyper: "高Na" }[getNaZone(naB)] + " → " + { hypo: "低Na", normal: "正常", hyper: "高Na" }[getNaZone(naT)])
        : "未入力";

      document.getElementById("delta-k-meta").textContent = (kB !== null && kT !== null)
        ? "変化: " + fmtSign(kT - kB, 1) + " (" + fmtSign((kT - kB) / days, 2) + "/日)"
        : "変化: —（必須未入力）";
      document.getElementById("k-zone-meta").textContent = (kB !== null && kT !== null)
        ? ({ hypo: "低K", normal: "正常", hyper: "高K" }[getKZone(kB)] + " → " + { hypo: "低K", normal: "正常", hyper: "高K" }[getKZone(kT)])
        : "未入力";

      document.getElementById("egfr-meta").textContent = "本日eGFR: —";
      document.getElementById("buncr-meta").textContent = (bunT !== null && crT !== null && crT > 0)
        ? "BUN/Cr比: " + (bunT / crT).toFixed(1)
        : "BUN/Cr比: —";
      document.getElementById("ua-meta").textContent = "UA: " + (uaT !== null ? uaT.toFixed(1) : "未入力");

      document.getElementById("tbw-badge").textContent = wB !== null ? "基準TBW: 計算待機" : "基準TBW: —（体重未入力）";
      document.getElementById("edelman-mini-hint").textContent = "K40≒—";
      document.getElementById("weight-diff-pill").textContent = (wB !== null && wT !== null) ? fmtSign(wT - wB, 1) + " kg" : "— kg";

      const dvBadge = document.getElementById("delta-v-mode-badge");
      dvBadge.className = "pill-info warn";
      dvBadge.textContent = isWeight ? "採用ΔV: 実測体重（入力待ち）" : "採用ΔV: In/Out収支（入力待ち）";

      const wPrev = document.getElementById("dv-weight-preview");
      if (wPrev) {
        wPrev.innerHTML = "<span>実測体重差 ΔV: <strong>" + ((wB !== null && wT !== null) ? fmtSign(Math.round((wT - wB) * 1000), 0) + " mL" : "—") + "</strong></span><span>→ 予測1日尿量: <strong>入力待ち</strong></span>";
      }
      const ioPrev = document.getElementById("dv-io-preview");
      if (ioPrev) {
        ioPrev.innerHTML = "<span>In/Out収支 ΔV: <strong>—</strong></span><span>→ 予測本日体重: <strong>入力待ち</strong></span>";
      }
      const topHrPill = document.getElementById("urine-top-hr-pill");
      if (topHrPill) {
        topHrPill.textContent = state.measuredUrineDailyMl ? (state.measuredUrineDailyMl / 24).toFixed(1) + " mL/hr" : "— mL/hr";
      }

      const uTitle = document.getElementById("urine-block-title");
      const uSub = document.getElementById("urine-block-sub");
      const uDesc = document.getElementById("urine-block-desc");
      const uLbl = document.getElementById("urine-input-label");
      const uInput = document.getElementById("urine-ml");
      const uAlert = document.getElementById("urine-mismatch-alert");
      const uNote = document.getElementById("urine-mode-note");
      const uBtn = document.getElementById("btn-urine-switch-mode");

      if (uAlert) uAlert.classList.remove("show");
      if (isWeight) {
        if (uTitle) uTitle.textContent = "🚽 予測1日尿量（実測体重と総Inから逆算）";
        if (uSub) uSub.textContent = "予測式 ＝ 1日総In − 不感蒸泄 − 排便ロス − (体重差÷日数)";
        if (uDesc) uDesc.textContent = "実測体重モード中は自動逆算（入力ロック）";
        if (uLbl) uLbl.textContent = "予測1日尿量:";
        if (uInput) {
          uInput.disabled = true;
          uInput.readOnly = true;
          uInput.value = "";
          uInput.placeholder = "自動計算";
          uInput.classList.add("is-predicted");
          uInput.classList.remove("is-predicted-err", "req-missing-input");
        }
        if (uNote) {
          uNote.className = "mode-role-note";
          uNote.textContent = "必須項目の入力後に予測尿量を自動逆算します";
        }
        if (uBtn) {
          uBtn.style.display = "inline-block";
          uBtn.textContent = "実測尿量を入力";
          uBtn.onclick = function () { setDeltaVMode("io"); };
        }
      } else {
        if (uTitle) uTitle.textContent = "🚽 1日平均尿量（実測・上段カードと連動）";
        if (uSub) uSub.textContent = "蓄尿・バルーン・計量からの平均（上段と自動同期）";
        if (uDesc) uDesc.textContent = "100 mL刻みまたは自由入力（必須）";
        if (uLbl) uLbl.textContent = "1日平均尿量:";
        if (uInput) {
          uInput.disabled = false;
          uInput.readOnly = false;
          uInput.placeholder = "必須";
          if (document.activeElement !== uInput) uInput.value = state.measuredUrineDailyMl ? String(state.measuredUrineDailyMl) : "";
          uInput.classList.remove("is-predicted", "is-predicted-err");
          if (!state.measuredUrineDailyMl) uInput.classList.add("req-missing-input");
        }
        if (uNote) {
          uNote.className = "mode-role-note active-link";
          uNote.textContent = "In/Out収支モード中：実測尿量を入力してください";
        }
        if (uBtn) {
          uBtn.style.display = "inline-block";
          uBtn.textContent = "実測体重モードへ";
          uBtn.onclick = function () { setDeltaVMode("weight"); };
        }
      }

      const dietKey = document.getElementById("diet-preset").value;
      const diet = DIET_PRESETS[dietKey] || DIET_PRESETS.npo;
      const dietPct = Math.max(0, parseFloat(document.getElementById("diet-pct").value) || 0) / 100;
      const drinkMl = Math.max(0, parseFloat(document.getElementById("drink-ml").value) || 0);
      document.getElementById("diet-summary-hint").textContent =
        "1日平均: 水 " + Math.round(diet.water * dietPct) + " mL / Na " + Math.round(diet.na * dietPct) + " / K " + Math.round(diet.k * dietPct) + " mEq";
      document.getElementById("drink-summary-hint").textContent =
        "期間合計（" + days + "日）: " + Math.round(drinkMl * days).toLocaleString() + " mL";
      document.getElementById("urine-summary-hint").textContent = "必須項目の入力待ちです";
      document.getElementById("period-io-summary-pill").textContent = "必須入力待ち（残り " + missing.length + " 項目）";

      const blockChipMap = [
        ["block-na", "chip-na", "入力済み"],
        ["block-k", "chip-k", "入力済み"],
        ["block-renal", "chip-renal", "入力済み"],
        ["block-calib", "chip-calib", "入力済み"],
        ["block-iv", "chip-iv", "任意（0可）"],
        ["block-diet", "chip-diet", "任意（0可）"],
        ["block-urine", "chip-urine", isWeight ? "自動逆算待ち" : "入力済み"]
      ];
      blockChipMap.forEach(([bid, cid, okText]) => {
        const cnt = missingByBlock[bid] || 0;
        if (cnt > 0) {
          setBlockHighlight(bid, cid, "danger", "必須未入力 (" + cnt + "項目)");
        } else {
          const box = document.getElementById(bid);
          const chip = document.getElementById(cid);
          if (box) box.classList.remove("hl-ok", "hl-warn", "hl-orange", "hl-danger", "has-missing-req");
          if (chip) {
            chip.className = "status-chip chip-neutral";
            chip.textContent = "⚪ " + okText;
          }
        }
      });

      const diu = getDiuretics();
      const diuBox = document.getElementById("block-diuretic");
      const diuChip = document.getElementById("chip-diuretic");
      if (diuBox && diuChip) {
        diuBox.classList.remove("hl-ok", "hl-warn", "hl-orange", "hl-danger");
        if (diu.any) {
          diuBox.classList.add("hl-warn");
          diuChip.className = "status-chip chip-warn";
          diuChip.textContent = "💊 併用: " + diu.labels.join("＋");
        } else {
          diuChip.className = "status-chip chip-neutral";
          diuChip.textContent = "なし";
        }
      }

      const navContainer = document.getElementById("quick-nav-chips");
      navContainer.innerHTML =
        '<span class="quick-nav-title">⚠️ 必須未入力 (' + missing.length + '件):</span>' +
        missing.map((m) => '<button type="button" class="qnav-chip sev-danger" onclick="focusInputEl(\'' + m.id + '\')">' + m.label + "</button>").join("");

      const waitMsg = '<div class="missing-placeholder-box">⚠️ 必須入力項目が <strong>' + missing.length + ' 件</strong> 未入力のため、計算・評価を待機しています（赤く光っている入力欄をご入力ください）。</div>';
      document.getElementById("step1-triage-grid").innerHTML = waitMsg;
      document.getElementById("step2-issues-stack").innerHTML = waitMsg;
      document.getElementById("decomp-panel").innerHTML = waitMsg;
      document.getElementById("tubular-grid-4").innerHTML = "";
      document.getElementById("est-ucr-label").textContent = "※ 必須項目の入力後に自動算出されます";

      const s1Badges = document.getElementById("step1-summary-badges");
      if (s1Badges) s1Badges.innerHTML = '<span class="status-chip chip-danger">🔴 必須未入力 (' + missing.length + '件)</span>';

      const issueBadge = document.getElementById("issue-count-badge");
      if (issueBadge) {
        issueBadge.textContent = "待機中";
        issueBadge.className = "pill-info neutral";
      }
      const s2Badges = document.getElementById("step2-summary-badges");
      if (s2Badges) s2Badges.innerHTML = '<span class="status-chip chip-danger">🔴 入力待ち</span>';
      const s2Details = document.getElementById("step2-section");
      if (s2Details) s2Details.classList.remove("alert-danger", "alert-orange", "alert-warn");
      const s2Cta = document.getElementById("step2-cta-wrap");
      if (s2Cta) s2Cta.innerHTML = "";
      const dBadges = document.getElementById("detail-summary-badges");
      if (dBadges) dBadges.innerHTML = '<span class="status-chip chip-neutral">必須入力待ち</span>';
      syncToggleAllLabel();

      document.getElementById("kpi-grid-3col").innerHTML =
        '<div class="kpi-card" style="opacity:0.78;"><div><div class="kpi-header"><span>推定 尿中電解質</span><span>入力待ち</span></div><div class="kpi-main-row"><span class="kpi-val rose">Na —</span><span class="kpi-unit">/</span><span class="kpi-val sky">K —</span><span class="kpi-unit">mEq/L</span></div></div><div class="kpi-footer"><div class="kpi-line"><span>必須未入力</span><strong style="color:#fda4af;">残り ' + missing.length + ' 項目</strong></div></div></div>' +
        '<div class="kpi-card" style="opacity:0.78;"><div><div class="kpi-header"><span>変化スピード ＆ 累積水分収支</span><span>入力待ち</span></div><div class="kpi-main-row"><span class="kpi-val emerald">—</span><span class="kpi-unit">mL</span></div></div><div class="kpi-footer"><div class="kpi-line"><span>算出モード</span><strong>' + (isWeight ? "実測体重モード" : "In/Out収支モード") + '</strong></div></div></div>' +
        '<div class="kpi-card" style="opacity:0.78;"><div><div class="kpi-header"><span>予想尿比重 (Predicted SG)</span><span>入力待ち</span></div><div class="kpi-main-row"><span class="kpi-val amber">—</span></div></div><div class="kpi-footer"><div class="kpi-line"><span>ステータス</span><strong>全必須項目の入力後に算出</strong></div></div></div>';

      const jumpButtonsHtml = missing
        .map((m) => '<button type="button" class="btn-missing-jump" onclick="focusInputEl(\'' + m.id + '\')"><span>' + m.label + '</span><span style="font-size:10px; opacity:0.8;">→ 入力</span></button>')
        .join("");

      document.getElementById("step3-ai-shell").innerHTML =
        '<div class="ai-banner"><div class="ai-banner-title">🤖 【STEP 3】臨床推論レポート ＆ Next 24h アクションガイド</div><span class="ai-mode-pill" style="background-color:rgba(220,38,38,0.55); border-color:#fca5a5;">⚠️ 必須項目未入力（残り ' + missing.length + ' 件）</span></div>' +
        '<div class="ai-stack">' +
          '<div class="missing-result-banner">' +
            '<div class="missing-result-title"><span>⚠️ 必須入力項目が未入力のため、解析結果を表示できません（残り ' + missing.length + ' 項目）</span></div>' +
            '<div class="missing-result-desc">誤った仮定値による誤判定を防ぐため、以下の<strong>必須項目</strong>をすべて入力すると自動的に尿中電解質の逆算・3段階トリアージ評価が実行されます。<br />下の項目ボタンをクリックすると該当の入力欄へ移動します（入力欄は赤く光って強調表示されています）。<br /><span style="font-size:11px; color:#9a3412;">※ 補液・食事・飲水・排便・UA・身長・年齢は任意（未入力時：不感蒸泄は標準 550 mL/日、その他は 0 として計算）です。</span></div>' +
            '<div class="missing-jump-grid">' + jumpButtonsHtml + "</div>" +
          "</div>" +
        "</div>";
    }

    // =========================================================================
    // 9. 全体再計算 ＆ カルテ記載コピー
    // =========================================================================
    function updateDiureticAndAccordionSummaries(r, naS1, kS1, step2) {
      const box = document.getElementById("block-diuretic");
      const chip = document.getElementById("chip-diuretic");
      if (box && chip) {
        box.classList.remove("hl-ok", "hl-warn", "hl-orange", "hl-danger");
        if (r.diuretics.any) {
          box.classList.add("hl-warn");
          chip.className = "status-chip chip-warn";
          chip.textContent = "💊 併用: " + r.diuretics.labels.join("＋");
        } else {
          chip.className = "status-chip chip-neutral";
          chip.textContent = "なし";
        }
      }

      const s1Badges = document.getElementById("step1-summary-badges");
      if (s1Badges) {
        s1Badges.innerHTML =
          '<span class="status-chip chip-' + naS1.level + '">Na: ' + naS1.icon + " " + naS1.badge + "</span>" +
          '<span class="status-chip chip-' + kS1.level + '">K: ' + kS1.icon + " " + kS1.badge + "</span>";
      }

      const s2Badges = document.getElementById("step2-summary-badges");
      const s2Details = document.getElementById("step2-section");
      const s2Cta = document.getElementById("step2-cta-wrap");
      const s2Title = document.getElementById("step2-summary-title");
      const counts = { danger: 0, orange: 0, warn: 0 };
      step2.issues.forEach((it) => { if (counts[it.sev] !== undefined) counts[it.sev]++; });

      if (s2Badges) {
        const parts = [];
        if (counts.danger > 0) parts.push('<span class="status-chip chip-danger">🔴 緊急 ' + counts.danger + "</span>");
        if (counts.orange > 0) parts.push('<span class="status-chip chip-orange">🟠 要介入 ' + counts.orange + "</span>");
        if (counts.warn > 0) parts.push('<span class="status-chip chip-warn">🟡 要確認 ' + counts.warn + "</span>");
        if (parts.length === 0) parts.push('<span class="status-chip chip-ok">🟢 問題なし</span>');
        s2Badges.innerHTML = parts.join("");
      }

      if (s2Details) {
        s2Details.classList.remove("alert-danger", "alert-orange", "alert-warn");
        if (counts.danger > 0) s2Details.classList.add("alert-danger");
        else if (counts.orange > 0) s2Details.classList.add("alert-orange");
        else if (counts.warn > 0) s2Details.classList.add("alert-warn");
      }

      if (s2Cta) {
        const isOnTrackHidden = naS1.primaryContext === "ON_TRACK" && (counts.danger > 0 || counts.orange > 0);
        if (counts.danger > 0) {
          s2Cta.innerHTML = '<span class="step2-cta-pill cta-danger">🚨 ' + (isOnTrackHidden ? "軌道適正だが緊急課題あり・要展開" : "緊急課題あり・開いて確認") + "</span>";
        } else if (counts.orange > 0) {
          s2Cta.innerHTML = '<span class="step2-cta-pill cta-orange">⚠️ ' + (isOnTrackHidden ? "軌道適正だが要介入あり・要展開" : "要介入あり・開いて確認") + "</span>";
        } else if (counts.warn > 0) {
          s2Cta.innerHTML = '<span class="step2-cta-pill cta-warn">● 要確認あり</span>';
        } else {
          s2Cta.innerHTML = "";
        }
      }

      if (s2Title) {
        s2Title.textContent = step2.issues.length > 0
          ? "【STEP 2】監視レーダー抽出「現在の問題点・注意点リスト」"
          : "【STEP 2】監視レーダー抽出「現在の問題点・注意点リスト」（クリックで詳細展開）";
      }
      syncToggleAllLabel();

      const dBadges = document.getElementById("detail-summary-badges");
      if (dBadges) {
        dBadges.innerHTML =
          '<span class="status-chip chip-neutral">水分 ' + fmtSign(r.dilutionContrib, 1) + " / 電解質 " + fmtSign(r.cationContrib, 1) + "</span>" +
          '<span class="status-chip chip-neutral">FENa ' + r.estFeNa.toFixed(2) + "%</span>" +
          '<span class="status-chip chip-neutral">U-K:Cr ' + r.estUKCrRatio.toFixed(0) + "</span>";
      }
    }

    function recalculate() {
      const validation = validateRequiredInputs();
      if (validation.missing.length > 0) {
        renderIncompleteState(validation);
        return;
      }
      const r = computeDynamics();
      const naS1 = evaluateNaStep1(r);
      const kS1 = evaluateKStep1(r);
      const step2 = extractStep2Issues(r, naS1, kS1);
      const step3 = evaluateStep3(r, naS1);
      state.lastEval = { r, naS1, kS1, step2, step3 };

      document.getElementById("delta-na-meta").textContent = "変化: " + fmtSign(r.deltaNa, 0) + " (" + fmtSign(r.rateNa, 1) + "/日)";
      document.getElementById("na-zone-meta").textContent = naS1.transLabel;
      document.getElementById("delta-k-meta").textContent = "変化: " + fmtSign(r.deltaK, 1) + " (" + fmtSign(r.rateK, 2) + "/日)";
      document.getElementById("k-zone-meta").textContent = kS1.transLabel;
      document.getElementById("egfr-meta").textContent = "本日eGFR: " + r.egfrToday.toFixed(1);
      document.getElementById("buncr-meta").textContent = "BUN/Cr比: " + r.bunCrRatio.toFixed(1);
      document.getElementById("ua-meta").textContent = "UA: " + (r.uaToday !== null ? r.uaToday.toFixed(1) : "未入力");

      updateDeltaVModeVisuals();
      document.getElementById("tbw-badge").textContent = "基準TBW: " + r.tbwMethod;
      document.getElementById("weight-diff-pill").textContent = fmtSign(r.weightDiffKg, 1) + " kg";
      document.getElementById("edelman-mini-hint").textContent = "K40≒Na+" + r.naRisePer40K.toFixed(1);

      const dvBadge = document.getElementById("delta-v-mode-badge");
      dvBadge.className = "pill-info " + (r.useWeightDelta ? "" : "warn");
      dvBadge.textContent = (r.useWeightDelta ? "採用ΔV: 実測体重 (" : "採用ΔV: In/Out収支 (") + fmtSign(r.deltaVMl, 0) + " mL)";

      const wPrev = document.getElementById("dv-weight-preview");
      if (wPrev) {
        const predUDisp = Math.round(r.rawPredictedUrineDailyMl).toLocaleString();
        wPrev.innerHTML =
          "<span>実測体重差 ΔV: <strong>" + fmtSign(Math.round(r.deltaVwtL * 1000), 0) + " mL</strong></span>" +
          "<span>→ 予測1日尿量: <strong style='color:" + (r.rawPredictedUrineDailyMl < 100 ? "#dc2626" : "#0f766e") + ";'>" + predUDisp + " mL/日</strong></span>";
      }

      const topUrineEl = document.getElementById("urine-ml-top");
      if (topUrineEl && document.activeElement !== topUrineEl) {
        topUrineEl.value = String(r.measuredUrineDailyMl);
      }
      const topHrPill = document.getElementById("urine-top-hr-pill");
      if (topHrPill) {
        topHrPill.textContent = (r.measuredUrineDailyMl / 24).toFixed(1) + " mL/hr";
      }

      const ioPrev = document.getElementById("dv-io-preview");
      if (ioPrev) {
        const ioPredWt = (r.weightBase + r.deltaVioL).toFixed(1);
        ioPrev.innerHTML =
          "<span>In/Out収支 ΔV: <strong>" + fmtSign(Math.round(r.deltaVioL * 1000), 0) + " mL</strong></span>" +
          "<span>→ 予測本日体重: <strong>" + ioPredWt + " kg</strong></span>";
      }

      const drinkNote = document.getElementById("drink-mode-note");
      if (drinkNote) {
        drinkNote.className = "mode-role-note active-link";
        drinkNote.textContent = r.useWeightDelta
          ? "※実測体重モード中：予測1日尿量（総In）の逆算に連動中"
          : "※In/Out収支モード中：水分収支（ΔV）の算出に連動中";
      }

      // 下段 尿量ブロックのモード連動（実測体重モード＝入力ロック＆予測尿量表示／In/Outモード＝実測入力＆上段同期）
      const uTitle = document.getElementById("urine-block-title");
      const uSub = document.getElementById("urine-block-sub");
      const uDesc = document.getElementById("urine-block-desc");
      const uLbl = document.getElementById("urine-input-label");
      const uInput = document.getElementById("urine-ml");
      const uAlert = document.getElementById("urine-mismatch-alert");
      const uNote = document.getElementById("urine-mode-note");
      const uBtn = document.getElementById("btn-urine-switch-mode");

      if (r.useWeightDelta) {
        if (uTitle) uTitle.textContent = "🚽 予測1日尿量（実測体重と総Inから逆算）";
        if (uSub) uSub.textContent = "予測式 ＝ 1日総In − 不感蒸泄 − 排便ロス − (体重差÷日数)";
        if (uDesc) uDesc.textContent = "実測体重モード中は自動逆算（入力ロック）";
        if (uLbl) uLbl.textContent = "予測1日尿量:";
        if (uInput) {
          uInput.disabled = true;
          uInput.readOnly = true;
          uInput.value = String(Math.round(r.rawPredictedUrineDailyMl));
          uInput.classList.toggle("is-predicted", !r.isUrineInconsistent);
          uInput.classList.toggle("is-predicted-err", r.isUrineInconsistent);
        }
        if (uAlert) {
          if (r.isUrineInconsistent) {
            uAlert.classList.add("show");
            uAlert.textContent = "⚠️ 逆算生値 " + Math.round(r.rawPredictedUrineDailyMl).toLocaleString() + " mL/日（下限未満）：飲水申告漏れ・体重測定誤差・無尿/乏尿を確認してください（濃度算出は 100 mL/日で仮算定）。";
          } else {
            uAlert.classList.remove("show");
          }
        }
        if (uNote) {
          uNote.className = "mode-role-note";
          uNote.textContent = "実測体重と質量保存が一致する予測尿量を使用中";
        }
        if (uBtn) {
          uBtn.style.display = "inline-block";
          uBtn.textContent = "実測尿量を入力";
          uBtn.onclick = function () { setDeltaVMode("io"); };
        }
      } else {
        if (uTitle) uTitle.textContent = "🚽 1日平均尿量（実測・上段カードと連動）";
        if (uSub) uSub.textContent = "蓄尿・バルーン・計量からの平均（上段と自動同期）";
        if (uDesc) uDesc.textContent = "100 mL刻みまたは自由入力（ΔV・予測体重へ連動）";
        if (uLbl) uLbl.textContent = "1日平均尿量:";
        if (uInput) {
          uInput.disabled = false;
          uInput.readOnly = false;
          if (document.activeElement !== uInput) uInput.value = String(r.measuredUrineDailyMl);
          uInput.classList.remove("is-predicted", "is-predicted-err");
        }
        if (uAlert) uAlert.classList.remove("show");
        if (uNote) {
          uNote.className = "mode-role-note active-link";
          uNote.textContent = "In/Out収支モード中：尿量からΔVと予測体重を算出";
        }
        if (uBtn) {
          uBtn.style.display = "inline-block";
          uBtn.textContent = "実測体重モードへ";
          uBtn.onclick = function () { setDeltaVMode("weight"); };
        }
      }

      document.getElementById("period-io-summary-pill").textContent =
        "期間総In(" + r.days + "日): " + Math.round(r.totalInPeriodMl).toLocaleString() + " mL / 期間総Out(" + r.days + "日): " + Math.round(r.totalOutPeriodMl).toLocaleString() + " mL";
      document.getElementById("diet-summary-hint").textContent =
        "1日平均: 水 " + Math.round(r.dietDailyWaterMl) + " mL / Na " + Math.round(r.dietDailyNaMeq) + " / K " + Math.round(r.dietDailyKMeq) + " mEq";
      document.getElementById("drink-summary-hint").textContent =
        "期間合計（" + r.days + "日）: " + Math.round(r.drinkDailyMl * r.days).toLocaleString() + " mL";
      document.getElementById("urine-summary-hint").textContent =
        (r.useWeightDelta ? "予測合計（" : "期間合計（") + r.days + "日）: " + Math.round(r.urineDailyMl * r.days).toLocaleString() + " mL（" + (r.urineDailyMl / 24).toFixed(1) + " mL/hr）" + (r.isUrineInconsistent ? " ※下限仮算定" : "");

      renderIvSlots(r.days);
      updateInputHighlightsAndQuickNav(r, naS1, kS1, step2);
      renderStep1(r, naS1, kS1);
      renderStep2(r, step2);
      renderKpiDecompTubular(r);
      renderStep3(r, naS1, step2, step3);
      updateDiureticAndAccordionSummaries(r, naS1, kS1, step2);
    }

    function copyClinicalReport() {
      if (!state.lastEval) {
        const toast = document.getElementById("toast-banner");
        if (toast) {
          const v = validateRequiredInputs();
          toast.textContent = "⚠️ 必須入力項目（残り " + v.missing.length + " 件）が未入力のためコピーできません";
          toast.classList.add("show");
          setTimeout(() => {
            toast.classList.remove("show");
            toast.textContent = "カルテ記載＆補液プランナー引き継ぎ用テキストをコピーしました";
          }, 2600);
        }
        return;
      }
      const { r, naS1, kS1, step2, step3 } = state.lastEval;
      const diu = r.diuretics || { any: false, labels: [] };
      const ivList = state.ivSlots.filter((s) => s.dailyMl > 0).map((s) => getFluid(s.fluidId).short + " " + s.dailyMl + " mL/日");
      const ivText = ivList.length ? ivList.join(" + ") : "補液なし (0 mL/日)";
      const diuText = diu.any ? diu.labels.join("＋") : "なし";
      const issueLines = step2.issues.length
        ? step2.issues.map((it, i) => "  " + (i + 1) + ") [" + it.radar + "] " + it.title)
        : ["  特段の問題点抽出なし（現行維持可）"];
      const step3Summary = step3.primaryContext === "ON_TRACK"
        ? step3.modeLabel + ": " + step3.renalPhase
        : step3.modeLabel + ": " + step3.top.name + " (適合度 " + step3.top.score + "%) / " + step3.top.policy;

      const extraStep3Lines = [];
      if (step3.showRapidDropWarning) {
        extraStep3Lines.push("  ・【急速低下・脳浮腫警戒】急激な低Na転落（" + fmtSign(r.rateNa, 1) + "/日）につき脳浮腫・神経症状を厳重監視");
      }
      if (step3.showAcuteHyperNote) {
        extraStep3Lines.push("  ・【慢性/急性注記】発症48時間以上の慢性高Naを前提に安全重視で脳浮腫警戒（発症48時間以内の急性高Naが明確なら急速補正も許容）");
      }
      if (step3.subHypoCandidates && step3.subHypoCandidates.length > 0) {
        extraStep3Lines.push("  ・【低Na転落・背景補助鑑別】" + step3.subHypoCandidates.map((c, i) => (i + 1) + "位 " + c.name + " (" + c.score + "%)").join(" / "));
      }
      if (step3.isTie && step3.tieSecond) {
        extraStep3Lines.push("  ・【拮抗・並存アラート】1位 " + step3.top.name + " (" + step3.top.score + "%) vs 2位 " + step3.tieSecond.name + " (" + step3.tieSecond.score + "%)（差 " + step3.tieDiff + "%）");
        if (step3.tieThird && step3.tieThird.score >= 30 && (step3.top.score - step3.tieThird.score) <= 30) {
          extraStep3Lines.push("  ・【3位射程圏内】3位 " + step3.tieThird.name + " (" + step3.tieThird.score + "%) も鑑別・除外対象");
        }
      }
      if (step3.showCentralAiGate) {
        extraStep3Lines.push("  ・【必須除外】中枢性副腎不全・甲状腺機能低下症（早朝コルチゾール・ACTH・TSH/FT4測定推奨／ステロイド開始後の水利尿・ODS警戒）");
      }

      const lines = [
        "【尿中電解質予測・3段階臨床トリアージ評価（過去" + (r.days * 24) + "時間逆算）】",
        "■ STEP 1 総合トリアージ:",
        "  ・血清Na (" + naS1.transLabel + "): " + r.naBase + " → " + r.naToday + " mEq/L (" + fmtSign(r.rateNa, 1) + "/日, 累積 " + fmtSign(r.deltaNa, 0) + ") → " + naS1.icon + " " + naS1.badge,
        "  ・血清K (" + kS1.transLabel + "): " + r.kBase.toFixed(1) + " → " + r.kToday.toFixed(1) + " mEq/L (" + fmtSign(r.rateK, 2) + "/日, 累積 " + fmtSign(r.deltaK, 1) + ") → " + kS1.icon + " " + kS1.badge,
        "■ STEP 2 抽出問題点 (" + step2.issues.length + "件):",
        ...issueLines,
        "■ 水電解質ダイナミクス・逆算値:",
        "  ・要因分解: ΔS-Na (" + fmtSign(r.deltaNa, 0) + ") = 水分寄与 (" + fmtSign(r.dilutionContrib, 1) + ") + 電解質寄与 (" + fmtSign(r.cationContrib, 1) + ") mEq/L",
        "  ・腎機能: Cr " + r.crBase.toFixed(2) + " → " + r.crToday.toFixed(2) + " mg/dL (eGFR " + r.egfrToday.toFixed(1) + "), BUN " + r.bunToday + " mg/dL (BUN/Cr比 " + r.bunCrRatio.toFixed(1) + ")" + (r.uaToday !== null ? ", UA " + r.uaToday.toFixed(1) : ""),
        "  ・併用利尿薬: " + diuText,
        "  ・投与In/Out(1日平均): 補液[" + ivText + "], 食事[" + r.diet.name + " " + Math.round(r.dietPct * 100) + "%] + 飲水 " + r.drinkDailyMl + " mL/日, " + (r.useWeightDelta ? "予測尿量 " : "実測尿量 ") + r.urineDailyMl + " mL/日 (不感蒸泄 " + r.insensibleDailyMl + " / 排便 " + r.stoolDailyMl + " mL/日)",
        "  ・期間水分収支(" + r.days + "日): " + fmtSign(r.deltaVMl, 0) + " mL (" + (r.useWeightDelta ? "実測体重モード" : "In/Out収支モード") + ") / " + (r.useWeightDelta ? "実測体重 " : "予測体重 ") + r.weightBase.toFixed(1) + "→" + r.predictedWeightToday.toFixed(1) + " kg",
        "  ・逆算 推定尿中電解質: 推定 U-Na " + r.estUNa.toFixed(0) + " mEq/L / 推定 U-K " + r.estUK.toFixed(0) + " mEq/L (U-Na+K " + r.estUNaK.toFixed(0) + ", 日排泄 Na " + Math.round(r.dailyUrineNa) + " / K " + Math.round(r.dailyUrineK) + " mEq/日)",
        "  ・予測尿細管指標: FENa " + r.estFeNa.toFixed(2) + "%" + (diu.loop ? "(ループ影響注意)" : "") + ", FEK " + r.estFeK.toFixed(1) + "%, U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + " mEq/gCr, TTKG " + (r.isTtkgValid ? r.estTtkg.toFixed(1) : "適用外"),
        "  ・予想尿比重 (Predicted SG): " + r.predictedSg.toFixed(3) + " (推定Uosm " + r.estUOsm.toFixed(0) + " mOsm/kg)",
        "  ・Edelman K→Na連動目安: KCL 40 mEq体内保持で S-Na 約 +" + r.naRisePer40K.toFixed(1) + " mEq/L 追加上昇",
        "■ STEP 3 評価 ＆ Next 24h 予測:",
        "  ・" + step3Summary,
        ...extraStep3Lines,
        "  ・現行継続時 24h後予測: S-Na " + r.nextNa24.toFixed(1) + " mEq/L (" + fmtSign(r.nextDeltaNa24, 1) + "), S-K " + r.nextK24.toFixed(1) + " mEq/L",
        "▶ 補液プランナー引き継ぎ入力値: U-Na = " + r.estUNa.toFixed(0) + " mEq/L, U-K = " + r.estUK.toFixed(0) + " mEq/L, " + (r.useWeightDelta ? "予測1日尿量 = " : "実測1日尿量 = ") + r.urineDailyMl + " mL/日"
      ];

      const ta = document.createElement("textarea");
      ta.value = lines.join("\n");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand("copy");
        const toast = document.getElementById("toast-banner");
        toast.textContent = "カルテ記載＆補液プランナー引き継ぎ用テキストをコピーしました";
        toast.classList.add("show");
        setTimeout(() => toast.classList.remove("show"), 2600);
      } finally {
        document.body.removeChild(ta);
      }
    }

    // =========================================================================
    // 10. 初期化・イベントバインド
    // =========================================================================
    window.addEventListener("DOMContentLoaded", () => {
      document.getElementById("input-weight-base").addEventListener("input", (e) => {
        if (!state.isTodayWeightManuallyEdited) {
          document.getElementById("input-weight-today").value = e.target.value;
        }
        recalculate();
      });

      document.getElementById("input-weight-today").addEventListener("focus", () => {
        setDeltaVMode("weight");
      });
      document.getElementById("input-weight-today").addEventListener("input", () => {
        state.isTodayWeightManuallyEdited = true;
        state.deltaVMode = "weight";
        recalculate();
      });
      const topUrineInput = document.getElementById("urine-ml-top");
      if (topUrineInput) {
        topUrineInput.addEventListener("focus", () => setDeltaVMode("io"));
        topUrineInput.addEventListener("input", (e) => syncUrineInputsFromUser(e.target.value, true));
        topUrineInput.addEventListener("change", (e) => syncUrineInputsFromUser(e.target.value, true));
      }
      const botUrineInput = document.getElementById("urine-ml");
      if (botUrineInput) {
        botUrineInput.addEventListener("input", (e) => syncUrineInputsFromUser(e.target.value, false));
        botUrineInput.addEventListener("change", (e) => syncUrineInputsFromUser(e.target.value, false));
      }

      document.getElementById("diet-preset").addEventListener("change", (e) => {
        const pct = document.getElementById("diet-pct");
        if (e.target.value === "npo") {
          pct.value = "0";
        } else if (parseFloat(pct.value) === 0) {
          pct.value = "100";
        }
        recalculate();
      });

      [
        "na-base", "na-today", "k-base", "k-today",
        "cr-base", "cr-today", "bun-today", "ua-today",
        "input-body-type", "input-height", "input-age",
        "input-insensible", "input-stool",
        "diet-pct", "drink-ml",
        "diuretic-thiazide", "diuretic-loop", "diuretic-mra", "diuretic-vaptan"
      ].forEach((id) => {
        const el = document.getElementById(id);
        if (el) {
          el.addEventListener("input", recalculate);
          el.addEventListener("change", recalculate);
        }
      });

      ["step1-section", "step2-section", "detail-metrics-section"].forEach((id) => {
        const el = document.getElementById(id);
        if (el) el.addEventListener("toggle", syncToggleAllLabel);
      });

      resetCaseInputs(false);
    });
  </script>
</body>
</html>
"""

components.html(html_code, height=2100, scrolling=True)
