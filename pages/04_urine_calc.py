import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="尿中電解質予測システム", layout="wide")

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

    /* クイックナビバー */
    .quick-nav-bar {
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-md);
      padding: 9px 14px;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .quick-nav-left {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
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
          <div class="brand-sub">STEP 1（Na/K独立9遷移トリアージ）→ STEP 2（5軸問題点＆Edelman K→Na連動）→ STEP 3（モード連動型臨床アクション）</div>
        </div>
      </div>

      <div class="preset-bar">
        <span class="preset-label">症例テスト (5種):</span>
        <button type="button" id="preset-ok_k" class="btn-preset active" onclick="applyCasePreset('ok_k')">① 低Na適正改善＋腎性K喪失・CKD (72h)</button>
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
      <div style="display:flex; gap:6px; flex-wrap:wrap;">
        <button type="button" class="qnav-jump-btn" onclick="scrollToEl('step1-section')">▼ STEP 1へ</button>
        <button type="button" class="qnav-jump-btn" onclick="scrollToEl('step2-section')">▼ STEP 2問題点へ</button>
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
          <button type="button" id="period-btn-1" class="btn-period" onclick="setDays(1)">過去24時間（1日）</button>
          <button type="button" id="period-btn-2" class="btn-period" onclick="setDays(2)">過去48時間（2日）</button>
          <button type="button" id="period-btn-3" class="btn-period active" onclick="setDays(3)">過去72時間（3日）</button>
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
                <input type="number" id="na-base" class="input-lab" value="121" step="1" min="80" max="200" />
              </div>
              <span class="arrow-sep">→</span>
              <div>
                <span class="lab-sub-lbl">本日</span>
                <input type="number" id="na-today" class="input-lab" value="124" step="1" min="80" max="200" />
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
                <input type="number" id="k-base" class="input-lab" value="3.4" step="0.1" min="1.0" max="9.5" />
              </div>
              <span class="arrow-sep">→</span>
              <div>
                <span class="lab-sub-lbl">本日</span>
                <input type="number" id="k-today" class="input-lab" value="3.2" step="0.1" min="1.0" max="9.5" />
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
                    <input type="number" id="cr-base" class="input-lab" value="1.30" step="0.01" min="0.1" max="20.0" />
                  </div>
                  <span class="arrow-sep">→</span>
                  <div>
                    <span class="lab-sub-lbl">本日 Cr</span>
                    <input type="number" id="cr-today" class="input-lab" value="1.50" step="0.01" min="0.1" max="20.0" />
                  </div>
                </div>
              </div>
              <div>
                <span class="lab-sub-lbl">本日 BUN (mg/dL)</span>
                <input type="number" id="bun-today" class="input-lab" value="32" step="1" min="1" max="200" />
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

        <!-- (4) 詳細キャリブレーションブロック（常時展開） -->
        <div id="block-calib" class="hl-box input-block">
          <div class="block-head" style="border-bottom:1px solid var(--border-light); padding-bottom:7px;">
            <span class="block-title">⚖️ 詳細キャリブレーション（常時展開：体重自動同期・体格/性別・身長・年齢・不感蒸泄・排便ロス）</span>
            <div style="display:flex; flex-wrap:wrap; align-items:center; gap:6px;">
              <span id="tbw-badge" class="pill-info">基準TBW: 32.3 L</span>
              <span id="delta-v-mode-badge" class="pill-info neutral">採用ΔV: In/Out収支</span>
              <span id="chip-calib" class="status-chip chip-ok">適正</span>
            </div>
          </div>

          <div class="calib-grid-3">
            <!-- 体格・性別 -->
            <div class="calib-item">
              <div class="field-label">
                <span>体格・性別</span>
                <span style="font-size:10px; color:#0f766e; font-weight:800;">TBW・eGFR算出用</span>
              </div>
              <select id="input-body-type" class="select-md" aria-label="体格・性別">
                <option value="adult_male">成人男性</option>
                <option value="adult_female">成人女性</option>
                <option value="elderly_male">高齢男性</option>
                <option value="elderly_female" selected>高齢女性</option>
              </select>
            </div>

            <!-- 身長・年齢 -->
            <div class="calib-item">
              <div class="field-label">
                <span>身長 (cm) / 年齢 (歳)</span>
                <span style="font-size:10px; color:#64748b;">Watson式TBW</span>
              </div>
              <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px;">
                <input type="number" id="input-height" class="input-md" value="156" step="0.5" min="80" max="230" aria-label="身長" />
                <input type="number" id="input-age" class="input-md" value="78" step="1" min="15" max="120" aria-label="年齢" />
              </div>
            </div>

            <!-- 基準日体重 -->
            <div class="calib-item">
              <div class="field-label">
                <span>基準日の体重</span>
                <span style="font-size:10px; color:#64748b;">変更時は本日体重へ同期</span>
              </div>
              <div class="num-row">
                <input type="number" id="input-weight-base" class="input-md" value="72.0" step="0.1" min="15" max="250" />
                <span class="unit-text">kg</span>
              </div>
            </div>

            <!-- 本日体重 -->
            <div class="calib-item">
              <div class="field-label">
                <span>本日の実測体重</span>
                <button type="button" class="btn-sync-sm" onclick="syncTodayWeightToBase()">基準日と同値に同期</button>
              </div>
              <div class="num-row">
                <input type="number" id="input-weight-today" class="input-md" value="72.0" step="0.1" min="15" max="250" />
                <span class="unit-text">kg</span>
                <span id="weight-diff-pill" class="pill-info neutral" style="padding:2px 6px;">±0.0</span>
              </div>
            </div>

            <!-- 不感蒸泄 -->
            <div class="calib-item">
              <div class="field-label">
                <span>不感蒸泄（1日平均）</span>
                <span style="font-size:10px; color:#64748b;">標準 550 mL/日</span>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <input type="number" id="input-insensible" class="vol-spinner" value="550" step="50" min="0" max="3000" />
                <span class="unit-text">mL/日</span>
              </div>
            </div>

            <!-- 排便・その他水分ロス -->
            <div class="calib-item">
              <div class="field-label">
                <span>排便・その他水分ロス</span>
                <span id="edelman-mini-hint" style="font-size:10px; color:#0f766e; font-weight:800;">K40≒Na+1.4</span>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <input type="number" id="input-stool" class="vol-spinner" value="0" step="100" min="0" max="5000" />
                <span class="unit-text">mL/日</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 入力セクション2：補液・食事・飲水・尿量 -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">2</span>
          <h2 class="card-title">期間中の補液・食事・飲水・尿量（1日平均 × <span id="days-header-label">3日間・72時間</span>）</h2>
        </div>
        <span id="period-io-summary-pill" class="pill-info neutral">期間総In: 7,800 mL / 期間総Out: 7,950 mL</span>
      </div>

      <div class="card-body">
        <!-- (5) 補液ブロック -->
        <div id="block-iv" class="hl-box input-block">
          <div class="block-head">
            <span class="block-title">💉 投与補液（17製剤マスタ・複数ルート対応・1日投与量）</span>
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
                    <option value="low_salt" selected>減塩・腎臓病食 [水950 / Na94 / K38]</option>
                    <option value="npo">絶食・なし [水0 / Na0 / K0]</option>
                    <option value="enteral_1000">経腸栄養 1000kcal [水800 / Na45 / K35]</option>
                  </select>
                </div>
                <div class="num-row" style="justify-content:space-between;">
                  <span class="field-label">摂取率:</span>
                  <div class="num-row">
                    <input type="number" id="diet-pct" class="vol-spinner" value="40" step="10" min="0" max="200" />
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
                    <input type="number" id="drink-ml" class="vol-spinner" value="1200" step="100" min="0" max="5000" />
                    <span class="unit-text">mL/日</span>
                  </div>
                </div>
                <div id="drink-summary-hint" style="font-size:11px; color:#0f766e; font-weight:700;">期間合計（3日）: 3,600 mL</div>
              </div>
            </div>
          </div>

          <!-- (7) 1日平均尿量 -->
          <div id="block-urine" class="hl-box input-block">
            <div class="block-head">
              <span class="block-title">🚽 1日平均尿量（実測）</span>
              <span id="chip-urine" class="status-chip chip-ok">適正</span>
            </div>
            <div class="sub-white-box" style="flex:1;">
              <div>
                <div class="field-label">蓄尿・バルーン・計量からの平均</div>
                <p style="font-size:10.5px; color:#64748b; margin-top:2px;">100 mL刻みまたは自由入力</p>
              </div>
              <div class="num-row" style="justify-content:space-between;">
                <span class="field-label">1日平均尿量:</span>
                <div class="num-row">
                  <input type="number" id="urine-ml" class="vol-spinner" value="2100" step="100" min="100" max="10000" />
                  <span class="unit-text">mL/日</span>
                </div>
              </div>
              <div id="urine-summary-hint" style="font-size:11px; color:#0f766e; font-weight:700;">期間合計（3日）: 6,300 mL（87.5 mL/hr）</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 結果セクション3：STEP 1 → STEP 2 → KPI/要因分解/尿細管 → STEP 3 -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">3</span>
          <h2 class="card-title">3段階・臨床トリアージ解析結果 ＆ 尿中電解質予測ダッシュボード</h2>
        </div>

        <button type="button" class="btn-copy" onclick="copyClinicalReport()">
          <span>📋</span>
          <span>カルテ記載 ＆ 補液プランナー引き継ぎ用コピー</span>
        </button>
      </div>

      <div class="card-body">
        <!-- STEP 1 -->
        <div id="step1-section">
          <div class="step-section-label">
            <span>【STEP 1】血清Na・血清K 独立並走トリアージ（3×3全9遷移マトリクス × 厳密速度境界）</span>
            <span style="font-size:11px; font-weight:700; color:#64748b;">枠線色調で緊急度をさりげなく表示</span>
          </div>
          <div id="step1-triage-grid" class="triage-grid-2"></div>
        </div>

        <!-- STEP 2 -->
        <div id="step2-section">
          <div class="step-section-label">
            <span>【STEP 2】5軸監視レーダー抽出「現在の問題点・注意点リスト」（重要度順：🔴→🟠→🟡）</span>
            <span id="issue-count-badge" class="pill-info neutral">抽出 0 件</span>
          </div>
          <div id="step2-issues-stack" class="issues-stack"></div>
        </div>

        <!-- 3列KPIダッシュボード -->
        <div id="kpi-grid-3col" class="kpi-grid-3col"></div>

        <!-- S-Na変化の要因分解バー -->
        <div id="decomp-panel" class="decomp-panel"></div>

        <!-- 予測尿細管指標 4カード -->
        <div>
          <div class="step-section-label">
            <span>🧪 予測尿細管指標（FENa / FEK / U-K:Cr比 / TTKG）</span>
            <span id="est-ucr-label" style="font-size:11px; font-weight:700; color:#64748b;">※ 推算U-Crから自動算出</span>
          </div>
          <div id="tubular-grid-4" class="tubular-grid-4"></div>
        </div>

        <!-- STEP 3 モード連動型レポート -->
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
      { id: "elneopa_2",   name: "エルネオパNF2号 (高カロリー輸液)",    short: "エルネオパNF2号", na: 50,  k: 27, effCation: 77 }
    ];

    const DIET_PRESETS = {
      regular:      { name: "常食",               water: 1000, na: 135, k: 65, ureaDaily: 250 },
      low_salt:     { name: "減塩・腎臓病食",     water: 950,  na: 94,  k: 38, ureaDaily: 200 },
      npo:          { name: "絶食・なし",         water: 0,    na: 0,   k: 0,  ureaDaily: 120 },
      enteral_1000: { name: "経腸栄養 1000kcal",  water: 800,  na: 45,  k: 35, ureaDaily: 195 }
    };

    const state = {
      days: 3,
      isTodayWeightManuallyEdited: false,
      ivSlots: [
        { fluidId: "soldem_3a", dailyMl: 500 },
        { fluidId: "veen_d", dailyMl: 500 }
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
      if (el) {
        el.scrollIntoView({ behavior: "smooth", block: "start" });
      }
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

    function syncTodayWeightToBase() {
      const baseVal = document.getElementById("input-weight-base").value;
      document.getElementById("input-weight-today").value = baseVal;
      state.isTodayWeightManuallyEdited = false;
      recalculate();
    }

    function addIvSlot() {
      state.ivSlots.push({ fluidId: "physio140", dailyMl: 0 });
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
      state.ivSlots[idx].dailyMl = Math.max(0, Math.round(parseFloat(val) || 0));
      recalculate();
    }

    function applyCasePreset(key) {
      ["ok_k", "csw", "siadh", "ods", "hyper"].forEach((k) => {
        const btn = document.getElementById("preset-" + k);
        if (btn) btn.className = "btn-preset" + (k === key ? " active" : "");
      });

      const presets = {
        ok_k: {
          days: 3, naBase: 121, naToday: 124, kBase: 3.4, kToday: 3.2, crBase: 1.30, crToday: 1.50,
          bun: 32, ua: "", wBase: 72.0, wToday: 72.0, bodyType: "elderly_female", height: 156, age: 78,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }, { fluidId: "veen_d", dailyMl: 500 }],
          diet: "low_salt", dietPct: 40, drink: 1200, urine: 2100
        },
        csw: {
          days: 3, naBase: 133, naToday: 128, kBase: 3.4, kToday: 3.2, crBase: 1.30, crToday: 1.50,
          bun: 32, ua: "", wBase: 72.0, wToday: 72.0, bodyType: "elderly_female", height: 156, age: 78,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }, { fluidId: "veen_d", dailyMl: 500 }],
          diet: "low_salt", dietPct: 40, drink: 1200, urine: 2100
        },
        siadh: {
          days: 2, naBase: 128, naToday: 124, kBase: 4.0, kToday: 3.9, crBase: 0.65, crToday: 0.66,
          bun: 9, ua: 2.9, wBase: 58.0, wToday: 58.2, bodyType: "adult_male", height: 168, age: 65,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "ns", dailyMl: 1000 }],
          diet: "regular", dietPct: 50, drink: 800, urine: 1100
        },
        ods: {
          days: 1, naBase: 118, naToday: 129, kBase: 3.3, kToday: 3.5, crBase: 0.85, crToday: 0.78,
          bun: 14, ua: 3.8, wBase: 52.0, wToday: 51.2, bodyType: "elderly_female", height: 152, age: 76,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "nacl_3pct", dailyMl: 200 }, { fluidId: "ns", dailyMl: 500 }],
          diet: "npo", dietPct: 0, drink: 200, urine: 2600
        },
        hyper: {
          days: 2, naBase: 142, naToday: 151, kBase: 4.2, kToday: 4.6, crBase: 1.00, crToday: 1.45,
          bun: 38, ua: "", wBase: 55.0, wToday: 53.4, bodyType: "elderly_male", height: 164, age: 82,
          insensible: 550, stool: 0,
          slots: [{ fluidId: "soldem_3a", dailyMl: 500 }],
          diet: "regular", dietPct: 20, drink: 300, urine: 650
        }
      };

      const p = presets[key] || presets.ok_k;
      state.days = p.days;
      state.ivSlots = p.slots.map((s) => ({ fluidId: s.fluidId, dailyMl: s.dailyMl }));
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
          if (f.na <= 90 && s.dailyMl > 0) acc.hasHypotonic = true;
          if (f.na >= 130 && f.na <= 160 && s.dailyMl > 0) acc.hasIsotonic = true;
          if (f.na >= 400 && s.dailyMl > 0) acc.hasHypertonic = true;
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

      // アウトプット
      const urineDailyMl = Math.max(100, parseFloat(document.getElementById("urine-ml").value) || 1000);
      const insensibleDailyMl = Math.max(0, parseFloat(document.getElementById("input-insensible").value) || 0);
      const stoolDailyMl = Math.max(0, parseFloat(document.getElementById("input-stool").value) || 0);

      const totalOutDailyMl = urineDailyMl + insensibleDailyMl + stoolDailyMl;
      const totalOutPeriodMl = totalOutDailyMl * days;

      // ΔV判定
      const deltaVioL = (totalInPeriodMl - totalOutPeriodMl) / 1000;
      const deltaVwtL = weightDiffKg;
      const useWeightDelta = Math.abs(weightDiffKg) >= 0.05;
      const deltaVL = useWeightDelta ? deltaVwtL : deltaVioL;
      const deltaVMl = Math.round(deltaVL * 1000);
      const deltaVDailyMl = Math.round(deltaVMl / days);
      const wtIoGapMl = Math.round((deltaVwtL - deltaVioL) * 1000);

      // CKD代償性便中K排泄率 (eGFR>=60で10% → eGFR<=15で35%)
      const giRate = egfrToday >= 60 ? 0.10 : 0.10 + clamp((60 - egfrToday) / 45, 0, 1) * 0.25;
      const vUrineTotalL = (urineDailyMl * days) / 1000;

      const solverParams = {
        naBase, naToday, kBase, kToday, tbwBase,
        inNaTotal, inKTotal, vUrineTotalL, giRate
      };

      const mainSol = solveReverseElectrolytes(solverParams, deltaVL);
      const altIoSol = solveReverseElectrolytes(solverParams, deltaVioL);
      const altZeroSol = solveReverseElectrolytes(solverParams, 0);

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
        urineDailyMl, insensibleDailyMl, stoolDailyMl, totalOutDailyMl, totalOutPeriodMl,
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
        estUOsm, estPOsm, predictedSg, isTtkgValid, estTtkg,
        naRisePer40K, nextNa24, nextDeltaNa24, nextK24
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
            mode: "B", engineDomain: "hyper", isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: true,
            phaseTitle: "低Naからの過剰補正（緊急ブレーキ必須）",
            summary: "上昇速度が安全上限（+8 mEq/L/日 または累積上限）を超過しており、ODSリスクが極めて高い状態です。直ちにNa負荷を中止し、5%ブドウ糖液・DDAVPによる再低下（ブレーキ）を検討してください。"
          };
        }
        if (isFast) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "やや早め（警戒）",
            mode: "B", engineDomain: "hyper", isEmergencyBrake: false, isFastOrOver: true, isHypoRelated: true,
            phaseTitle: transId === 2 ? "正常域へ急速到達（減速警戒）" : "低Na補正ペースやや早め（上限付近）",
            summary: "1日あたり " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と安全上限に接近しています。過補正を防ぐためNa負荷を一段階減速し、採血間隔を短縮してください。"
          };
        }
        if (rate > 2.0 && rate <= 6.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 2 ? "適正（補正完了・維持へ移行）" : "適正（標準）",
            mode: "A", engineDomain: "none", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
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
            mode: "A", engineDomain: "none", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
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
            mode: "B", engineDomain: "hypo", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
            phaseTitle: "低Na治療停滞（処方見直し要）",
            summary: "変化速度が " + fmtSign(rate, 1) + " mEq/L/日 と改善が頭打ちになっています。STEP 3の低Na 5病態評価に基づき処方を微強化してください。"
          };
        }
        return {
          transId, transLabel, level: "orange", icon: "🟠",
          badge: rate < -2.0 ? "悪化進行（急速）" : "悪化進行",
          mode: "B", engineDomain: "hypo", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
          phaseTitle: "低Na悪化進行（処方転換要）",
          summary: "治療中にもかかわらず " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と低下が進行しています。STEP 3の低Na 5病態判定に基づき処方転換を行ってください。"
        };
      }

      if (zB === "hypo" && zT === "hyper") {
        return {
          transId: 3, transLabel, level: "danger", icon: "🔴",
          badge: "オーバーシュート（緊急）",
          mode: "B", engineDomain: "hyper", isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: true,
          phaseTitle: "低Na→高Naオーバーシュート（緊急ブレーキ）",
          summary: "低Naから高Na域（" + r.naToday + " mEq/L）へ飛び出しており、ODSリスクと高Na化が同時発生しています。直ちにNa負荷を中止し自由水置換へ切り替えてください。"
        };
      }

      if (zB === "normal" && zT === "hypo") {
        const isRapid = rate <= -3.0 || delta <= -6;
        return {
          transId: 4, transLabel, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠",
          badge: isRapid ? "急速新規発症" : "新規発症",
          mode: "B", engineDomain: "hypo", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
          phaseTitle: isRapid ? "新規低Na血症の急速発症" : "新規低Na血症の発症",
          summary: "正常域から低Na域（" + r.naToday + " mEq/L）へ低下しました。STEP 3の低Na 5病態エンジンで原因を特定し、補液組成を修正してください。"
        };
      }

      if (zB === "normal" && zT === "normal") {
        if (Math.abs(rate) <= 2.0 && Math.abs(delta) <= 4) {
          return {
            transId: 5, transLabel, level: "ok", icon: "🟢",
            badge: "正常域安定",
            mode: "A", engineDomain: "none", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "正常Na域の安定維持フェーズ",
            summary: "血清Naは正常範囲内（" + r.naBase + " → " + r.naToday + " mEq/L）で安定しています。STEP 2でK・腎機能・体液収支の潜在課題を確認してください。"
          };
        }
        if (rate > 2.0 || delta >= 5) {
          return {
            transId: 5, transLabel, level: "warn", icon: "🟡",
            badge: "高Na予備軍",
            mode: "B", engineDomain: "hyper", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "正常域内の上昇トレンド（高Na移行警戒）",
            summary: "正常域内ですが " + fmtSign(delta, 0) + " mEq/L（" + fmtSign(rate, 1) + "/日）の上昇トレンドです。高Na移行を防ぐため水分・Na負荷を確認してください。"
          };
        }
        return {
          transId: 5, transLabel, level: "warn", icon: "🟡",
          badge: "低Na予備軍",
          mode: "B", engineDomain: "hypo", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: true,
          phaseTitle: "正常域内の下降トレンド（低Na移行警戒）",
          summary: "正常域内ですが " + fmtSign(delta, 0) + " mEq/L（" + fmtSign(rate, 1) + "/日）の下降トレンドです。低Na移行を防ぐため自由水・塩類収支を確認してください。"
        };
      }

      if (zB === "normal" && zT === "hyper") {
        const isRapid = rate >= 3.0 || delta >= 6;
        return {
          transId: 6, transLabel, level: isRapid ? "danger" : "orange", icon: isRapid ? "🔴" : "🟠",
          badge: isRapid ? "急速新規発症" : "新規発症",
          mode: "B", engineDomain: "hyper", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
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
            mode: "B", engineDomain: "hypo", isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: false,
            phaseTitle: "高Naからの急速低下（脳浮腫警戒）",
            summary: "低下速度が安全上限（-10 mEq/L/日超または累積上限超）に達しており脳浮腫リスクがあります。直ちに自由水投与を中止・減速してください。"
          };
        }
        if (isFast) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "やや早め（警戒）",
            mode: "B", engineDomain: "hypo", isEmergencyBrake: false, isFastOrOver: true, isHypoRelated: false,
            phaseTitle: "高Na低下ペースやや早め（上限付近）",
            summary: "低下速度が " + fmtSign(rate, 1) + " mEq/L/日 と上限付近です。脳浮腫予防のため自由水負荷を一段階緩めてください。"
          };
        }
        if (rate >= -8.0 && rate < -2.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 8 ? "適正（補正完了・維持へ移行）" : "適正（標準）",
            mode: "A", engineDomain: "none", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: transId === 8 ? "高Na補正完了・維持移行フェーズ" : "高Na適正改善フェーズ（標準）",
            summary: "1日あたり " + fmtSign(rate, 1) + " mEq/L/日と安全な標準ペースで低下しています。現行方針を維持（正常到達時はギアダウン）してください。"
          };
        }
        if (rate >= -2.0 && rate <= -1.0) {
          return {
            transId, transLabel, level: "ok", icon: "🟢",
            badge: transId === 8 ? "適正（補正完了・維持へ移行）" : "適正（緩徐）",
            mode: "A", engineDomain: "none", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "高Na適正改善フェーズ（緩徐）",
            summary: "緩やかなペース（" + fmtSign(rate, 1) + " mEq/L/日）で順調に低下しています。原則維持としてください。"
          };
        }
        if (rate > -1.0 && rate <= 0) {
          return {
            transId, transLabel, level: "warn", icon: "🟡",
            badge: "停滞・反応不良",
            mode: "B", engineDomain: "hyper", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
            phaseTitle: "高Na治療停滞（自由水不足・処方見直し要）",
            summary: "低下速度が " + fmtSign(rate, 1) + " mEq/L/日 と反応が鈍化しています。STEP 3の高Na 4病態評価に基づき自由水補充量を強化してください。"
          };
        }
        return {
          transId, transLabel, level: "orange", icon: "🟠",
          badge: rate > 2.0 ? "悪化進行（急速）" : "悪化進行",
          mode: "B", engineDomain: "hyper", isEmergencyBrake: false, isFastOrOver: false, isHypoRelated: false,
          phaseTitle: "高Na悪化進行（処方見直し要）",
          summary: "治療中にもかかわらず " + fmtSign(rate, 1) + " mEq/L/日（累積 " + fmtSign(delta, 0) + "）と高Naが進行しています。STEP 3の高Na 4病態評価に基づき処方を見直してください。"
        };
      }

      return {
        transId: 9, transLabel, level: "danger", icon: "🔴",
        badge: "オーバーシュート（緊急）",
        mode: "B", engineDomain: "hypo", isEmergencyBrake: true, isFastOrOver: true, isHypoRelated: true,
        phaseTitle: "高Na→低Naオーバーシュート（緊急ブレーキ）",
        summary: "高Naから低Na域（" + r.naToday + " mEq/L）へ過剰に低下しています。直ちに自由水・低張液投与を中止し脳浮腫兆候を厳重観察してください。"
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
    // 5. STEP 2：5軸監視レーダー（問題点リスト抽出）
    // =========================================================================
    function extractStep2Issues(r, naS1, kS1) {
      const issues = [];
      const rankMap = { danger: 1, orange: 2, warn: 3 };

      // ① 過補正・フェーズ転換予兆
      if (naS1.isEmergencyBrake) {
        issues.push({
          sev: "danger", radar: "① Na軌道・過補正予兆", blockKey: "na",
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

      // ② K代謝 ＆ Edelman K→Na連動定量計算
      if (r.kToday < 3.5) {
        const isRenalKLoss = r.estUKCrRatio > 15 || r.dailyUrineK > 20 || r.estUK > 20;
        issues.push({
          sev: kS1.level === "danger" ? "danger" : "orange", radar: "② K代謝レーダー", blockKey: "k",
          title: isRenalKLoss
            ? "腎性カリウム喪失（Renal K Wasting）進行中（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / U-K:Cr比 " + r.estUKCrRatio.toFixed(0) + "）"
            : "腎外性K喪失または細胞内シフトを示唆（S-K " + r.kBase.toFixed(1) + "→" + r.kToday.toFixed(1) + " / 推定U-K " + r.estUK.toFixed(0) + "）",
          body: isRenalKLoss
            ? "低K血症下で推定U-K " + r.estUK.toFixed(0) + " mEq/L・U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + " mEq/gCr（日排泄 " + Math.round(r.dailyUrineK) + " mEq/日）と不適切な腎K喪失が続いています。<strong>尿細管障害・利尿薬・低Mg血症が予想されるため</strong>、不整脈に注意し、<strong>KCL 20〜40 mEq/日の追加補充と血清Mg測定を推奨します。</strong>"
            : "低K血症に対し推定U-K " + r.estUK.toFixed(0) + " mEq/Lと腎のK保持は正常です。<strong>消化管喪失（下痢等）や細胞内シフトが予想されるため</strong>、原因精査と適量のK補充を推奨します。"
        });

        if (naS1.isHypoRelated || r.rateNa > 0) {
          const isHighOdsForK = naS1.isFastOrOver || r.naBase < 125;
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
          body: "高K血症に対し推定FEK " + r.estFeK.toFixed(1) + "%・日排泄 " + Math.round(r.dailyUrineK) + " mEq/日です。<strong>心電図確認とK含有輸液の即時中止・排便管理を推奨します。</strong>"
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
          body: "BUN/Cr比が20を超えており、<strong>血管内脱水・腎前性要素または高タンパク異化</strong>の関与に注意してください。"
        });
      }

      if (r.deltaVMl >= 1500 || r.weightDiffKg >= 1.5) {
        issues.push({
          sev: "orange", radar: "③ 腎機能・体液レーダー", blockKey: "calib",
          title: "体液過剰・溢水警戒（累積水分収支 +" + r.deltaVMl.toLocaleString() + " mL / 体重 " + fmtSign(r.weightDiffKg, 1) + " kg）",
          body: "水分プラス収支・体重増加が顕著であり、<strong>血管内うっ血・浮腫や希釈性低Naの遷延が予想されるため</strong>、維持輸液の減量と利尿評価を推奨します。"
        });
      } else if (r.deltaVMl <= -1000 || r.weightDiffKg <= -1.5) {
        issues.push({
          sev: "orange", radar: "③ 腎機能・体液レーダー", blockKey: "calib",
          title: "脱水進行・循環血液量減少警戒（累積水分収支 " + r.deltaVMl.toLocaleString() + " mL / 体重 " + fmtSign(r.weightDiffKg, 1) + " kg）",
          body: "水分マイナス収支・体重減少が進行しており、<strong>血液濃縮・腎前性AKIが予想されるため</strong>、循環量に応じたボリューム補充を推奨します。"
        });
      }

      if (r.urineDailyMl < 500) {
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

      // ④ 補液・電解質収支アンバランス
      if (naS1.mode === "B" && naS1.engineDomain === "hypo" && r.ivDaily.hasHypotonic) {
        issues.push({
          sev: "orange", radar: "④ 補液・収支アンバランス", blockKey: "iv",
          title: "低Na悪化・停滞中に低張液（維持液・開始液・5%Tz等）が継続中",
          body: "低Naの改善が得られていない状態で低張液が入り続けており、<strong>自由水負荷またはNa密度不足により低Naがさらに悪化することが予想されるため</strong>、低張液の中止・等張液への見直しを推奨します。"
        });
      }
      if (naS1.mode === "B" && naS1.engineDomain === "hyper" && !naS1.isEmergencyBrake && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) {
        issues.push({
          sev: "orange", radar: "④ 補液・収支アンバランス", blockKey: "iv",
          title: "高Na悪化・停滞中に等張液／高Na輸液（生食・リンゲル・3%NaCl等）が継続中",
          body: "高Naが改善していない状況で高Na密度の輸液が継続しているため、<strong>さらなる高Na進行が予想されます</strong>。循環が保たれていれば5%ブドウ糖液等への切り替えを推奨します。"
        });
      }
      if (r.dailyNaBalance < -30 && (r.naToday < 135 || r.rateNa < 0)) {
        issues.push({
          sev: r.rateNa < 0 ? "orange" : "warn", radar: "④ 補液・収支アンバランス", blockKey: "diet",
          title: "正味のNa赤字が持続（日Na収支 " + Math.round(r.dailyNaBalance) + " mEq/日：投与 " + Math.round(r.inDailyNaMeq) + " − 尿排泄 " + Math.round(r.dailyUrineNa) + " mEq）",
          body: "1日あたり約 " + Math.abs(Math.round(r.dailyNaBalance)) + " mEq（食塩換算 " + (Math.abs(r.dailyNaBalance) / 17.11).toFixed(1) + " g）のNaが腎臓から逃げ続けており、<strong>水制限のみでは脱水が進行し逆効果となる可能性</strong>に注意が必要です。"
        });
      }

      // ⑤ 質量保存整合性
      if (r.isClipped) {
        issues.push({
          sev: "warn", radar: "⑤ 質量保存整合性", blockKey: "calib",
          title: "⚠️ 質量保存ギャップ検知（下限クリップ発生：不足陽イオン 約 " + Math.round(r.deficitMeq) + " mEq ／ 食塩換算 " + (r.deficitMeq / 17.11).toFixed(1) + " g）",
          body: "入力された水分収支・S-Na変化を満たす体内陽イオン増加量が入力投与総量を上回ったため、生の逆算値が負となり 0 へ丸め処理されています。以下の3点と感度チェック参考値をご確認ください。",
          isClipDetail: true
        });
      } else if (Math.abs(r.wtIoGapMl) >= 500) {
        issues.push({
          sev: "warn", radar: "⑤ 質量保存整合性", blockKey: "calib",
          title: "実測体重変化（" + fmtSign(r.weightDiffKg, 1) + " kg）とIn/Out収支（" + fmtSign(r.deltaVioL * 1000, 0) + " mL）に " + Math.abs(r.wtIoGapMl).toLocaleString() + " mL の乖離",
          body: "代替モデル（" + (r.useWeightDelta ? "In/Out収支ベース" : "体重変化0kg仮定") + "）では推定 U-Na " + (r.useWeightDelta ? r.altIoSol.estUNa : r.altZeroSol.estUNa).toFixed(0) + " / U-K " + (r.useWeightDelta ? r.altIoSol.estUK : r.altZeroSol.estUK).toFixed(0) + " mEq/L となります。体重測定条件や不感蒸泄（発熱・発汗）の再確認を推奨します。"
        });
      }

      issues.sort((a, b) => rankMap[a.sev] - rankMap[b.sev]);
      return { issues };
    }

    // =========================================================================
    // 6. STEP 3：モード連動型 病態評価エンジン
    // =========================================================================
    function evaluateStep3(r, naS1) {
      if (naS1.mode === "A") {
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

        return {
          mode: "A",
          modeLabel: "モードA：適正軌道・腎応答フェーズ評価（異常病態ラベル非起動）",
          renalPhase, phaseTags, candidates: [], top: null
        };
      }

      const candidates = [];
      if (naS1.engineDomain === "hypo") {
        const isSaltLossDominant = r.cationContrib < -2.0 && r.dailyNaBalance < -30;

        // ① SIADH
        let s1 = 15; const r1 = [];
        if (r.egfrToday >= 45) { s1 += 20; r1.push("腎機能保持（eGFR " + r.egfrToday.toFixed(0) + " ≥ 45）"); } else { s1 -= 25; }
        if (r.bunToday < 15) { s1 += 20; r1.push("低BUN（" + r.bunToday + " mg/dL < 15）"); }
        if (r.uaToday !== null && r.uaToday < 4.0) { s1 += 20; r1.push("低尿酸血症（UA " + r.uaToday.toFixed(1) + " < 4.0）"); }
        if (r.estUNa > 30) { s1 += 18; r1.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（>30）"); }
        if (r.estUNaK > r.naToday) { s1 += 15; r1.push("U-Na+K(" + r.estUNaK.toFixed(0) + ") > S-Na(" + r.naToday + ")：Desalination傾向"); }
        if (r.deltaVMl >= -400 && r.deltaVMl <= 650) { s1 += 10; r1.push("体液量は正常均衡"); }
        if (r.deltaVMl < -600) s1 -= 20;
        candidates.push({
          id: "siadh", name: "① SIADH（ADH不適合分泌）型", score: clamp(s1, 5, 98),
          reasons: r1.length ? r1 : ["腎機能保持下での不適切な尿濃縮・Na排泄"],
          policy: "水制限が基本治療（生食はDesalination悪化リスク）", policyCls: "tb-green"
        });

        // ② CKD/AKI自由水排泄障害
        let s2 = 10; const r2 = [];
        if (r.egfrToday < 45) { s2 += r.egfrToday < 30 ? 35 : 22; r2.push("腎機能低下（eGFR " + r.egfrToday.toFixed(1) + "）"); }
        if (r.crToday - r.crBase >= 0.25) { s2 += 12; r2.push("Cr上昇（" + r.crBase.toFixed(2) + "→" + r.crToday.toFixed(2) + "）"); }
        if (r.dilutionContrib <= -1.5) { s2 += 30; r2.push("要因分解で水分希釈が主体（水分寄与 " + r.dilutionContrib.toFixed(1) + "）"); }
        if (r.deltaVMl > 300 || r.weightDiffKg >= 0.5) { s2 += 20; r2.push("水分収支プラス（+" + r.deltaVMl + " mL）"); }
        if (r.urineDailyMl < 700) { s2 += 12; r2.push("尿量低下（" + r.urineDailyMl + " mL/日）"); }
        if (isSaltLossDominant) {
          s2 -= 60;
          r2.push("【要因分解ゲート減点】電解質寄与 " + r.cationContrib.toFixed(1) + "・Na赤字のため希釈主体ではない");
        }
        candidates.push({
          id: "ckd", name: "② CKD/AKI 自由水排泄障害型", score: clamp(s2, 5, 98),
          reasons: r2.length ? r2 : ["GFR低下に伴う最大自由水クリアランス低下"],
          policy: "水制限が最優先（総Inを尿量＋不感蒸泄以下へ）", policyCls: "tb-blue"
        });

        // ③ 腎性塩類喪失・尿細管障害
        let s3 = 10; const r3 = [];
        if (isSaltLossDominant) { s3 += 44; r3.push("正味Na赤字（" + Math.round(r.dailyNaBalance) + " mEq/日）＆電解質寄与 " + r.cationContrib.toFixed(1) + " が低下主因"); }
        else if (r.cationContrib < -1.5) { s3 += 18; r3.push("電解質喪失寄与（" + r.cationContrib.toFixed(1) + " mEq/L）"); }
        if (r.estUNa > 35) { s3 += 18; r3.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L・日排泄 " + Math.round(r.dailyUrineNa) + " mEq/日"); }
        if (r.estFeNa >= 2.0) { s3 += 15; r3.push("高FENa（" + r.estFeNa.toFixed(2) + "% ≥ 2.0%）"); }
        if (r.kToday < 3.5 && r.estUKCrRatio > 15) { s3 += 15; r3.push("腎性K喪失（U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + "）合併"); }
        if (r.urineDailyMl >= 1500) { s3 += 10; r3.push("尿量維持〜多尿（" + r.urineDailyMl + " mL/日）"); }
        candidates.push({
          id: "csw", name: "③ 腎性塩類喪失・尿細管障害型", score: clamp(s3, 5, 98),
          reasons: r3.length ? r3 : ["尿細管障害・塩類喪失性腎症・利尿薬影響によるNa/K喪失"],
          policy: "水制限は禁忌・逆効果（等張液＋K補充で電解質密度上昇）", policyCls: "tb-red"
        });

        // ④ 腎前性・真の脱水
        let s4 = 10; const r4 = [];
        if (r.estUNa < 20) { s4 += 40; r4.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（<20）と強いNa保持"); }
        if (r.bunCrRatio >= 20) { s4 += 18; r4.push("BUN/Cr比上昇（" + r.bunCrRatio.toFixed(1) + " ≥ 20）"); }
        if (r.deltaVMl < -300 || r.weightDiffKg <= -0.5) { s4 += 25; r4.push("水分収支マイナス（" + r.deltaVMl + " mL）/ 体重減少"); }
        if (r.urineDailyMl < 600) { s4 += 15; r4.push("乏尿（" + r.urineDailyMl + " mL/日）"); }
        if (r.deltaVMl > 500 || r.estUNa >= 35) s4 = Math.min(s4, 18);
        candidates.push({
          id: "prerenal_dehyd", name: "④ 腎前性・真の脱水型", score: clamp(s4, 5, 98),
          reasons: r4.length ? r4 : ["循環血液量減少に対する生理的Na保持と非浸透圧性ADH分泌"],
          policy: "水制限は禁忌（等張液でのボリューム補充が最優先）", policyCls: "tb-red"
        });

        // ⑤ 浮腫性有効循環血漿量低下
        let s5 = 10; const r5 = [];
        if (r.estUNa < 20) { s5 += 40; r5.push("推定U-Na " + r.estUNa.toFixed(0) + " mEq/L（<20）とRAAS亢進"); }
        if (r.deltaVMl > 800 || r.weightDiffKg >= 0.8) { s5 += 35; r5.push("水分大幅プラス（+" + r.deltaVMl + " mL）/ 体重増加"); }
        if (r.bunCrRatio >= 20) { s5 += 10; r5.push("BUN/Cr比 " + r.bunCrRatio.toFixed(1)); }
        if (r.deltaVMl <= 0 || r.estUNa >= 35) s5 = Math.min(s5, 15);
        candidates.push({
          id: "edematous", name: "⑤ 浮腫性有効循環血漿量低下型", score: clamp(s5, 5, 98),
          reasons: r5.length ? r5 : ["心不全・肝硬変・ネフローゼ等の体液過剰下での有効循環血漿量低下"],
          policy: "水・Na制限＋利尿薬（等張液負荷はうっ血悪化のため回避）", policyCls: "tb-amber"
        });
      } else {
        // ⑥ 水利尿・ADH抑制
        let h1 = 10; const rh1 = [];
        if (r.estUNaK < 40) { h1 += 36; rh1.push("希釈尿（U-Na+K " + r.estUNaK.toFixed(0) + "・予想SG " + r.predictedSg.toFixed(3) + "）"); }
        if (r.urineDailyMl >= 1600) { h1 += 26; rh1.push("尿量増加〜多尿（" + r.urineDailyMl + " mL/日）"); }
        if (r.naBase < 135 && r.deltaNa >= 6) { h1 += 28; rh1.push("低Naからの急速上昇（+" + r.deltaNa + "）：ADHオフ転換"); }
        if (r.deltaVMl <= -200) { h1 += 10; rh1.push("自由水喪失によるマイナス収支（" + r.deltaVMl + " mL）"); }
        if (r.isClipped && r.deltaVMl > 500) h1 -= 22;
        candidates.push({
          id: "aquaresis", name: "⑥ 水利尿・ADH抑制（Aquaresis）型", score: clamp(h1, 5, 98),
          reasons: rh1.length ? rh1 : ["ADH分泌停止・尿崩症等による大量の自由水喪失"],
          policy: "水制限は厳禁（5%ブドウ糖液/DDAVPで喪失自由水を即座に補填）", policyCls: "tb-red"
        });

        // ⑦ 純水欠乏・腎前性脱水
        let h2 = 10; const rh2 = [];
        if (r.dilutionContrib > 2.0) { h2 += 36; rh2.push("水分喪失による濃縮が主因（水分寄与 +" + r.dilutionContrib.toFixed(1) + "）"); }
        if (r.deltaVMl < -400 || r.weightDiffKg <= -0.5) { h2 += 26; rh2.push("水分収支マイナス（" + r.deltaVMl + " mL）/ 体重減少（" + fmtSign(r.weightDiffKg, 1) + " kg）"); }
        if (r.urineDailyMl <= 900) { h2 += 15; rh2.push("尿量減少・濃縮傾向（" + r.urineDailyMl + " mL/日）"); }
        if (r.bunToday >= 30 || r.bunCrRatio >= 20) { h2 += 15; rh2.push("高BUN（" + r.bunToday + " mg/dL, 比 " + r.bunCrRatio.toFixed(1) + "）"); }
        if (r.estUNa < 30) { h2 += 10; rh2.push("腎前性Na保持（推定U-Na " + r.estUNa.toFixed(0) + "）"); }
        if (r.deltaVMl > 400) h2 -= 35;
        candidates.push({
          id: "pure_water_def", name: "⑦ 純水欠乏・腎前性脱水型", score: clamp(h2, 5, 98),
          reasons: rh2.length ? rh2 : ["飲水不足・不感蒸泄過多による純水欠乏性高Na血症"],
          policy: "水制限は禁忌（5%ブドウ糖液で自由水補充＋必要時等張液併用）", policyCls: "tb-red"
        });

        // ⑧ 過剰Na負荷・塩分貯留
        let h3 = 10; const rh3 = [];
        if (r.cationContrib > 2.0) { h3 += 32; rh3.push("電解質貯留が主因（電解質寄与 +" + r.cationContrib.toFixed(1) + "）"); }
        if (r.deltaVMl > 300 || r.weightDiffKg >= 0.5) { h3 += 28; rh3.push("水分収支プラス（+" + r.deltaVMl + " mL）・体重増加下のNa上昇"); }
        if (r.egfrToday < 45) { h3 += 15; rh3.push("CKD/腎機能低下（eGFR " + r.egfrToday.toFixed(1) + "）によるNa排泄限界"); }
        if (r.isClipped) { h3 += 20; rh3.push("下限クリップ発生（未計上Na負荷・体重誤差の関与示唆）"); }
        if (r.deltaVMl < -500) h3 -= 30;
        candidates.push({
          id: "na_overload", name: "⑧ 過剰Na負荷・塩分貯留型", score: clamp(h3, 5, 98),
          reasons: rh3.length ? rh3 : ["高Na輸液負荷または腎Na排泄限界による体液過剰＋Na上昇"],
          policy: "Na負荷中止＋自由水置換・利尿調整（等張液継続は回避）", policyCls: "tb-amber"
        });

        // ⑨ 浸透圧利尿
        let h4 = 10; const rh4 = [];
        if (r.urineDailyMl > 2300) { h4 += 32; rh4.push("多尿（" + r.urineDailyMl + " mL/日 > 2,300）"); }
        if (r.estUNaK >= 30 && r.estUNaK <= 90) { h4 += 25; rh4.push("低張尿（U-Na+K " + r.estUNaK.toFixed(0) + "）での自由水喪失"); }
        if (r.bunToday > 35) { h4 += 20; rh4.push("高BUN（" + r.bunToday + " mg/dL > 35）：尿素浸透圧利尿"); }
        if (r.dilutionContrib > 1.0) { h4 += 12; rh4.push("自由水喪失による濃縮寄与（+" + r.dilutionContrib.toFixed(1) + "）"); }
        candidates.push({
          id: "osmotic_diuresis", name: "⑨ 浸透圧利尿型", score: clamp(h4, 5, 98),
          reasons: rh4.length ? rh4 : ["尿素・高血糖等の溶質排泄に伴う自由水喪失"],
          policy: "水制限は禁忌（原因溶質の是正＋喪失自由水の定量補充）", policyCls: "tb-red"
        });
      }

      candidates.sort((a, b) => b.score - a.score);
      const domainLabel = naS1.engineDomain === "hypo" ? "低Na 5病態スコアリング" : "高Na・上昇側 4病態スコアリング";
      return {
        mode: "B",
        modeLabel: "モードB：" + domainLabel + "（要因分解連動ゲート適用）",
        renalPhase: "", phaseTags: [], candidates, top: candidates[0]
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
      if (r.deltaVMl >= 1500 || r.weightDiffKg >= 1.5) calibHl = { level: "orange", text: "溢水・体重増加警戒" };
      else if (r.deltaVMl <= -1000 || r.weightDiffKg <= -1.5) calibHl = { level: "orange", text: "脱水・体重減少警戒" };
      else if (r.isClipped) calibHl = { level: "warn", text: "下限クリップ(入力確認)" };
      else if (Math.abs(r.wtIoGapMl) >= 500) calibHl = { level: "warn", text: "体重/収支 乖離あり" };
      setBlockHighlight("block-calib", "chip-calib", calibHl.level, calibHl.text);

      // (5) 補液ブロック
      let ivHl = { level: "ok", text: "補液構成 適正" };
      if (naS1.isEmergencyBrake) ivHl = { level: "danger", text: "緊急ブレーキ切替要" };
      else if (naS1.mode === "B" && naS1.engineDomain === "hypo" && r.ivDaily.hasHypotonic) ivHl = { level: "orange", text: "低張液継続を見直し" };
      else if (naS1.mode === "B" && naS1.engineDomain === "hyper" && (r.ivDaily.hasIsotonic || r.ivDaily.hasHypertonic)) ivHl = { level: "orange", text: "高Na輸液を見直し" };
      else if (r.kToday > 5.0 && r.ivDaily.kMeq > 0) ivHl = { level: "orange", text: "K含有輸液を中止" };
      setBlockHighlight("block-iv", "chip-iv", ivHl.level, ivHl.text);

      // (6) 食事・飲水ブロック
      let dietHl = { level: "ok", text: "経口In 適正" };
      if (r.dailyNaBalance < -30 && r.rateNa < 0) dietHl = { level: "orange", text: "Na赤字 (" + Math.round(r.dailyNaBalance) + " mEq/日)" };
      else if (r.dailyNaBalance < -30 && r.naToday < 135) dietHl = { level: "warn", text: "Na収支マイナス傾向" };
      else if (naS1.engineDomain === "hypo" && r.deltaVMl > 800 && r.drinkDailyMl >= 1000) dietHl = { level: "warn", text: "飲水制限を検討" };
      setBlockHighlight("block-diet", "chip-diet", dietHl.level, dietHl.text);

      // (7) 1日平均尿量ブロック
      let urineHl = { level: "ok", text: "尿量 適正 (" + r.urineDailyMl + " mL)" };
      if (r.urineDailyMl < 500) urineHl = { level: "orange", text: "乏尿・AKI警戒" };
      else if (r.urineDailyMl > 2500) urineHl = { level: naS1.isFastOrOver ? "danger" : "warn", text: "多尿・急変警戒" };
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
                  '<input type="number" class="vol-spinner" value="' + slot.dailyMl + '" step="100" min="0" max="10000" onchange="onIvVolChange(' + idx + ', this.value)" oninput="onIvVolChange(' + idx + ', this.value)" />' +
                  '<span class="unit-text">mL/日</span>' +
                  '<span class="total-pill">期間計(' + days + "日): " + periodMl.toLocaleString() + " mL</span>" +
                  (state.ivSlots.length > 1 ? '<button type="button" class="btn-remove" onclick="removeIvSlot(' + idx + ')" title="削除">×</button>' : "") +
                "</div>" +
              "</div>" +
              '<div class="slot-bottom">' +
                "<span>1日平均: <strong>" + (slot.dailyMl / 24).toFixed(1) + " mL/hr</strong> ｜ 有効陽イオン <strong>" + f.effCation + " mEq/L</strong></span>" +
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
                '<span><strong style="color:#0f766e;">🔍 感度チェック:</strong> In/Out収支モデル（ΔV ' + fmtSign(r.deltaVioL * 1000, 0) + " mL）→ <strong>推定 U-Na " + r.altIoSol.estUNa.toFixed(0) + " / U-K " + r.altIoSol.estUK.toFixed(0) + " mEq/L</strong></span>" +
                '<span style="color:#475569;">体重変化0kg仮定 → <strong>推定 U-Na ' + r.altZeroSol.estUNa.toFixed(0) + " / U-K " + r.altZeroSol.estUK.toFixed(0) + " mEq/L</strong></span>" +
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
            '<div class="io-pill-box"><span style="font-weight:800; color:#fbbf24;">OUT(' + r.days + "日)</span><span>尿 <strong>" + Math.round(r.urineDailyMl * r.days).toLocaleString() + "</strong> / 不感 <strong>" + Math.round(r.insensibleDailyMl * r.days).toLocaleString() + "</strong> / 排便 <strong>" + Math.round(r.stoolDailyMl * r.days).toLocaleString() + "</strong> mL</span></div>" +
          "</div>" +
        "</div>" +
        '<div class="kpi-card">' +
          "<div>" +
            '<div class="kpi-header"><span>予想尿比重 (Predicted SG)</span><span>推定Posm ' + r.estPOsm.toFixed(0) + "</span></div>" +
            '<div class="kpi-main-row"><span class="kpi-val emerald">' + r.predictedSg.toFixed(3) + '</span><span class="kpi-unit">（Uosm ' + r.estUOsm.toFixed(0) + " mOsm/kg）</span></div>" +
          "</div>" +
          '<div class="kpi-footer">' +
            '<div class="kpi-line"><span>日Na収支 (投与 − 尿排泄)</span><strong style="color:' + (r.dailyNaBalance < -30 ? "#fda4af" : r.dailyNaBalance > 30 ? "#38bdf8" : "#34d399") + ';">' + fmtSign(r.dailyNaBalance, 0) + " mEq/日</strong></div>" +
            '<div class="kpi-line"><span>体重 / 本日eGFR</span><strong>' + r.weightBase.toFixed(1) + "→" + r.weightToday.toFixed(1) + " kg / eGFR " + r.egfrToday.toFixed(1) + "</strong></div>" +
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

      document.getElementById("tubular-grid-4").innerHTML =
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 FENa</span><span>Na排泄率</span></div><div class="tubular-val">' + r.estFeNa.toFixed(2) + ' <span style="font-size:12px;">%</span></div><span class="tbadge ' + fenaB.c + '">' + fenaB.t + '</span><div class="tubular-note">1%未満で腎前性Na保持、2%以上で尿細管Na喪失・CKD適応排泄を示唆します。</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 FEK</span><span>K排泄率</span></div><div class="tubular-val">' + r.estFeK.toFixed(1) + ' <span style="font-size:12px;">%</span></div><span class="tbadge ' + fekB.c + '">' + fekB.t + '</span><div class="tubular-note">糸球体濾過Kに対する尿中排泄割合。CKD進行時は残存ネフロン適応で高値となります。</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 U-K / Cr 比</span><span>随時尿K喪失指標</span></div><div class="tubular-val">' + r.estUKCrRatio.toFixed(0) + ' <span style="font-size:12px;">mEq/gCr</span></div><span class="tbadge ' + ukcrB.c + '">' + ukcrB.t + '</span><div class="tubular-note">低K血症時に 15 mEq/gCr 超であれば腎臓からの不適切なK喪失（腎性）と判定します。</div></div>' +
        '<div class="tubular-card"><div class="tubular-kicker"><span>予測 TTKG</span><span>集合管K分泌勾配</span></div><div class="tubular-val">' + ttkgValHtml + '</div><span class="tbadge ' + ttkgB.c + '">' + ttkgB.t + '</span><div class="tubular-note">Uosm &gt; Posm かつ U-Na ≥ 25 を満たす場合のみ算出。アルドステロン作用を評価します。</div></div>';
    }

    function renderStep3(r, naS1, step2, step3) {
      const periodStr = r.days === 1 ? "過去24時間" : r.days === 2 ? "過去48時間" : "過去72時間";
      let topBlockHtml = "";

      if (step3.mode === "A") {
        topBlockHtml =
          '<div class="ai-sec">' +
            '<div class="ai-sec-head"><span>STEP 3-A：現在の腎応答フェーズ評価（Na軌道 適正のため異常病態ラベル非起動）</span><span class="tbadge tb-green">🟢 適正軌道</span></div>' +
            '<div class="phase-box">' +
              '<div style="font-size:13px; font-weight:800; color:#166534;">現在の腎応答フェーズ：' + step3.renalPhase + "</div>" +
              '<div class="phase-tags-row">' + step3.phaseTags.map((t) => '<span class="tbadge tb-blue">' + t + "</span>").join("") + "</div>" +
              '<div class="ai-prose">' + periodStr + "で S-Na は <strong>" + r.naBase + " → " + r.naToday + " mEq/L（" + fmtSign(r.rateNa, 1) + " mEq/L/日）</strong>と安全域内で順調に推移しており、現行のNa補正方針は機能しています。異常病態ラベルは当てはめず、<strong>現行ベースを維持（正常到達時はギアダウン）しながら、STEP 2で抽出された副次的課題（" + step2.issues.length + "件）のみへピンポイント介入することを推奨します。</strong></div>" +
            "</div>" +
          "</div>";
      } else {
        const top = step3.top;
        const diffCardsHtml = step3.candidates
          .map((c, idx) =>
            '<div class="diff-card ' + (idx === 0 ? "top-match" : "") + '">' +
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
            '<div class="ai-sec-head"><span>STEP 3-A：原因病態スコアリング（' + step3.modeLabel + '）</span><span class="tbadge ' + top.policyCls + '">最有力: ' + top.name + "</span></div>" +
            '<div class="ai-prose">STEP 1の軌道判定（<strong>' + naS1.badge + "</strong>）と要因分解（水分寄与 " + fmtSign(r.dilutionContrib, 1) + " / 電解質寄与 " + fmtSign(r.cationContrib, 1) + " mEq/L）の結果、<strong>【" + top.name + "】（適合度 " + top.score + "%）が最も強く予想されるため</strong>、" + top.reasons[0] + "に注意し、<strong>" + top.policy + "</strong>を軸とした処方修正を推奨します。</div>" +
            '<div class="diff-grid">' + diffCardsHtml + "</div>" +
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

      if (step3.mode === "A") {
        const isDone = naS1.transId === 2 || naS1.transId === 8;
        b2BadgeHtml = '<span class="tbadge tb-green">' + (isDone ? "補正完了・維持へ移行" : "現行Na方針を原則維持") + "</span>";
        b2Body = isDone
          ? "目標の正常Na域（" + r.naToday + " mEq/L）へ安全に到達したため、<strong>同じ補正強度を続けることによるオーバーシュートに注意し、維持方針へギアダウンすることを推奨します。</strong>"
          : "現行レジメンで S-Na が安全域内（" + fmtSign(r.rateNa, 1) + " mEq/L/日）で順調に推移しているため、<strong>Na補正方針の無理な変更や過度な水制限は不要</strong>です。STEP 2の副次課題へのピンポイント対応に注力してください。";

        const pins = [];
        if (r.kToday < 3.5) pins.push("低K血症（" + r.kToday.toFixed(1) + " mEq/L）に対し<strong>KCL 20〜40 mEq/日の追加補充</strong>（および血清Mg確認）を行いつつ、Edelman効果（約 +" + r.naRisePer40K.toFixed(1) + " mEq/L/40mEqK）を見込んでNa負荷を微調整");
        else if (r.kToday > 5.0) pins.push("高K血症に対し<strong>K含有輸液の中止・排便管理</strong>を実施");
        if (r.crToday - r.crBase >= 0.2) pins.push("Cr軽度上昇に対し過度なマイナス収支を避け循環ボリュームを維持");
        if (pins.length === 0) pins.push("現行の補液・飲水・食事バランスを維持し、食事摂取量に応じて微調整");
        b3Body = "<strong>【Na管理】</strong>" + (isDone ? "補正完了につき維持へギアダウン。" : "現行Na負荷ペースを維持。") + "<br /><strong>【ピンポイント介入】</strong>" + pins.join("。") + "することを推奨します。";

        if (r.predictedSg < 1.006 || r.estUNaK < 60) {
          retestLabel = "6〜12時間後";
          b4Body = "現時点では適正ペースですが、<strong>予想SG " + r.predictedSg.toFixed(3) + " と尿の希釈化が進んでおり、明日以降に水利尿へ転換して急上昇するリスクが予想されるため</strong>、時間尿量増加に注意し、<strong>6〜12時間後の採血（Na/K/Cr）と実測尿比重の再検を推奨します。</strong>";
        } else {
          b4Body = "安定した推移が予想されますが、食事量やK補充開始に伴いペースが変化する可能性があるため、<strong>12〜24時間後の採血（Na/K/Cr）および実測尿比重での確認を推奨します。</strong>";
        }
      } else {
        const top = step3.top;
        if (naS1.isEmergencyBrake) {
          b2BadgeHtml = '<span class="tbadge tb-red">🚨 緊急ブレーキ最優先</span>';
          b2Body = "安全上限を超える過補正が起きており、<strong>ODS（または脳浮腫）の発症が予想されるため</strong>、さらなる急変に厳重に注意し、<strong>直ちに現行補正輸液を中止してブレーキ処置へ切り替えることを緊急推奨します。</strong>";
          b3Body = (naS1.transId === 9 || naS1.transId === 7 || naS1.transId === 8)
            ? "5%ブドウ糖液や3号液を直ちに中止し、<strong>フィジオ140または生理食塩液</strong>へ切り替えて低下にブレーキをかけることを推奨します。"
            : "高張・等張輸液を直ちに中止し、<strong>5%ブドウ糖液（500〜1,000 mLの計画投与または時間尿量と同量置換）</strong>および必要に応じ<strong>DDAVP（2〜4 μg）</strong>を併用して再低下を図ることを推奨します。";
          retestLabel = "2〜4時間ごと（厳重監視）";
          b4Body = "ADH抑制による大量水利尿が持続することが予想されるため、<strong>数時間単位のさらなる急変に注意し、2〜4時間ごとの血清Na採血と毎時間の尿量・尿比重チェックを推奨します。</strong>";
        } else {
          b2BadgeHtml = '<span class="tbadge ' + top.policyCls + '">' + top.policy + "</span>";
          if (top.id === "csw") {
            b2Body = "低下の主因は水過剰ではなく<strong>正味のNa・K喪失（電解質寄与 " + r.cationContrib.toFixed(1) + " mEq/L、Na赤字 " + Math.round(r.dailyNaBalance) + " mEq/日）が予想されるため</strong>、総水分制限による脱水悪化・Cr上昇に注意し、<strong>水制限は行わず投与液の電解質密度を引き上げることを推奨します。</strong>";
            b3Body = (r.ivDaily.hasHypotonic ? "低張維持液（ソルデム3A等）を中止し、" : "") + "<strong>フィジオ140または生理食塩液（1,000〜1,500 mL/日）</strong>へシフトして1日Na投与量を " + Math.max(150, Math.round(r.dailyUrineNa)) + " mEq以上へ引き上げ、" + (r.kToday < 3.5 ? "腎性K喪失に対し<strong>KCL 20〜40 mEq/日の補充</strong>（Edelman効果でS-Naも約 +" + r.naRisePer40K.toFixed(1) + " 押し上げ）を併用" : "血清Kを確認しつつ補充") + "することを推奨します。";
            retestLabel = "6〜8時間後";
            b4Body = "等張液補充で循環血液量が回復した瞬間に<strong>ADHが急停止して水利尿（過補正）へ転換することが予想されるため</strong>、尿量急増と尿比重低下に注意し、<strong>6〜8時間後の採血・尿比重再検を推奨します。</strong>";
          } else if (top.id === "siadh") {
            b2Body = "不適切なADH分泌による自由水貯留と二次性Na利尿が予想されるため、<strong>生理食塩液投与でかえって血清Naが下がる（Desalination）点に注意し</strong>、厳格な水制限または症候性なら3%NaCl投与を推奨します。";
            b3Body = "等張液・低張液を減量・中止し、<strong>総水分（飲水＋輸液）を " + Math.max(500, Math.round(r.urineDailyMl * 0.7)) + " mL/日以下へ制限</strong>、または神経症状があれば <strong>3%NaCl による少量補正</strong>へ切り替えることを推奨します。";
            retestLabel = "6〜8時間後";
            b4Body = "SIADH解除に伴い突然の希釈尿化（水利尿）へ転じることが予想されるため、<strong>急激な過補正に注意し、6〜8時間後の採血と尿比重確認を推奨します。</strong>";
          } else if (top.id === "ckd") {
            b2Body = "腎機能低下（eGFR " + r.egfrToday.toFixed(1) + "）に伴う最大自由水排泄能の限界を超えた水負荷が予想されるため、<strong>うっ血や希釈性低Naの遷延に注意し</strong>、総水分Inを「実測尿量＋不感蒸泄」以下へ制限することを推奨します。";
            const tgt = Math.max(500, Math.round((r.urineDailyMl + r.insensibleDailyMl - 300) / 100) * 100);
            b3Body = "低張維持液を減量・中止し、<strong>総水分Inを約 " + tgt.toLocaleString() + " mL/日以下</strong>に抑えることを推奨します。";
            retestLabel = "6〜12時間後";
            b4Body = "腎機能低下・乏尿に伴う水・K蓄積の加速が予想されるため、<strong>高K血症・肺うっ血に注意し、6〜12時間後の採血（Na/K/Cr）を推奨します。</strong>";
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
      }

      const sg = r.predictedSg;
      const lowTh = Math.max(1.003, sg - 0.007).toFixed(3);
      const highTh = Math.min(1.032, sg + 0.007).toFixed(3);
      const midLo = Math.max(1.001, sg - 0.005).toFixed(3);
      const midHi = Math.min(1.035, sg + 0.005).toFixed(3);

      document.getElementById("step3-ai-shell").innerHTML =
        '<div class="ai-banner"><div class="ai-banner-title">🤖 【STEP 3】モード連動型・臨床推論レポート ＆ Next 24h アクションガイド</div><span class="ai-mode-pill">' + step3.modeLabel + "</span></div>" +
        '<div class="ai-stack">' +
          topBlockHtml +
          '<div class="ai-sec sec-next">' +
            '<div class="ai-sec-head"><span>STEP 3-B：Next 24h 臨床判断ガイド（4ブロック構成）</span><span class="tbadge ' + (naS1.isEmergencyBrake ? "tb-red" : step3.mode === "A" ? "tb-green" : "tb-amber") + '">' + (naS1.isEmergencyBrake ? "緊急ブレーキ適用" : step3.mode === "A" ? "維持＋ピンポイント調整" : "処方修正ガイド") + "</span></div>" +
            '<div class="sec2-grid-4">' +
              '<div class="sec2-block"><div class="sec2-head"><span>① 24時間後の定量シミュレーション</span><span class="tbadge tb-blue">S-Na ' + r.nextNa24.toFixed(1) + " / S-K " + r.nextK24.toFixed(1) + '</span></div><div class="sec2-body">' + b1Body + "</div></div>" +
              '<div class="sec2-block ' + (naS1.isEmergencyBrake ? "urgent" : "") + '"><div class="sec2-head"><span>② 治療方針コア判定（水制限の可否）</span>' + b2BadgeHtml + '</div><div class="sec2-body">' + b2Body + "</div></div>" +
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
    // 9. 全体再計算 ＆ カルテ記載コピー
    // =========================================================================
    function recalculate() {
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

      document.getElementById("tbw-badge").textContent = "基準TBW: " + r.tbwMethod;
      document.getElementById("weight-diff-pill").textContent = fmtSign(r.weightDiffKg, 1);
      document.getElementById("edelman-mini-hint").textContent = "K40≒Na+" + r.naRisePer40K.toFixed(1);

      const dvBadge = document.getElementById("delta-v-mode-badge");
      dvBadge.className = "pill-info " + (r.useWeightDelta ? "warn" : "neutral");
      dvBadge.textContent = (r.useWeightDelta ? "採用ΔV: 実測体重 (" : "採用ΔV: In/Out収支 (") + fmtSign(r.deltaVMl, 0) + " mL)";

      document.getElementById("period-io-summary-pill").textContent =
        "期間総In(" + r.days + "日): " + Math.round(r.totalInPeriodMl).toLocaleString() + " mL / 期間総Out(" + r.days + "日): " + Math.round(r.totalOutPeriodMl).toLocaleString() + " mL";
      document.getElementById("diet-summary-hint").textContent =
        "1日平均: 水 " + Math.round(r.dietDailyWaterMl) + " mL / Na " + Math.round(r.dietDailyNaMeq) + " / K " + Math.round(r.dietDailyKMeq) + " mEq";
      document.getElementById("drink-summary-hint").textContent =
        "期間合計（" + r.days + "日）: " + Math.round(r.drinkDailyMl * r.days).toLocaleString() + " mL";
      document.getElementById("urine-summary-hint").textContent =
        "期間合計（" + r.days + "日）: " + Math.round(r.urineDailyMl * r.days).toLocaleString() + " mL（" + (r.urineDailyMl / 24).toFixed(1) + " mL/hr）";

      renderIvSlots(r.days);
      updateInputHighlightsAndQuickNav(r, naS1, kS1, step2);
      renderStep1(r, naS1, kS1);
      renderStep2(r, step2);
      renderKpiDecompTubular(r);
      renderStep3(r, naS1, step2, step3);
    }

    function copyClinicalReport() {
      if (!state.lastEval) return;
      const { r, naS1, kS1, step2, step3 } = state.lastEval;
      const ivList = state.ivSlots.filter((s) => s.dailyMl > 0).map((s) => getFluid(s.fluidId).short + " " + s.dailyMl + " mL/日");
      const ivText = ivList.length ? ivList.join(" + ") : "補液なし (0 mL/日)";
      const issueLines = step2.issues.length
        ? step2.issues.map((it, i) => "  " + (i + 1) + ") [" + it.radar + "] " + it.title)
        : ["  特段の問題点抽出なし（現行維持可）"];
      const step3Summary = step3.mode === "A"
        ? "モードA（適正軌道）: " + step3.renalPhase
        : "モードB（病態評価）: " + step3.top.name + " (適合度 " + step3.top.score + "%) / " + step3.top.policy;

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
        "  ・投与In/Out(1日平均): 補液[" + ivText + "], 食事[" + r.diet.name + " " + Math.round(r.dietPct * 100) + "%] + 飲水 " + r.drinkDailyMl + " mL/日, 尿量 " + r.urineDailyMl + " mL/日",
        "  ・期間水分収支(" + r.days + "日): " + fmtSign(r.deltaVMl, 0) + " mL (" + (r.useWeightDelta ? "実測体重採用" : "In/Out収支採用") + ") / 体重 " + r.weightBase.toFixed(1) + "→" + r.weightToday.toFixed(1) + " kg",
        "  ・逆算 推定尿中電解質: 推定 U-Na " + r.estUNa.toFixed(0) + " mEq/L / 推定 U-K " + r.estUK.toFixed(0) + " mEq/L (U-Na+K " + r.estUNaK.toFixed(0) + ", 日排泄 Na " + Math.round(r.dailyUrineNa) + " / K " + Math.round(r.dailyUrineK) + " mEq/日)",
        "  ・予測尿細管指標: FENa " + r.estFeNa.toFixed(2) + "%, FEK " + r.estFeK.toFixed(1) + "%, U-K/Cr比 " + r.estUKCrRatio.toFixed(0) + " mEq/gCr, TTKG " + (r.isTtkgValid ? r.estTtkg.toFixed(1) : "適用外"),
        "  ・予想尿比重 (Predicted SG): " + r.predictedSg.toFixed(3) + " (推定Uosm " + r.estUOsm.toFixed(0) + " mOsm/kg)",
        "  ・Edelman K→Na連動目安: KCL 40 mEq体内保持で S-Na 約 +" + r.naRisePer40K.toFixed(1) + " mEq/L 追加上昇",
        "■ STEP 3 評価 ＆ Next 24h 予測:",
        "  ・" + step3Summary,
        "  ・現行継続時 24h後予測: S-Na " + r.nextNa24.toFixed(1) + " mEq/L (" + fmtSign(r.nextDeltaNa24, 1) + "), S-K " + r.nextK24.toFixed(1) + " mEq/L",
        "▶ 補液プランナー引き継ぎ入力値: U-Na = " + r.estUNa.toFixed(0) + " mEq/L, U-K = " + r.estUK.toFixed(0) + " mEq/L, 推定1日尿量 = " + r.urineDailyMl + " mL/日"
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

      document.getElementById("input-weight-today").addEventListener("input", () => {
        state.isTodayWeightManuallyEdited = true;
        recalculate();
      });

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
        "diet-pct", "drink-ml", "urine-ml"
      ].forEach((id) => {
        const el = document.getElementById(id);
        if (el) {
          el.addEventListener("input", recalculate);
          el.addEventListener("change", recalculate);
        }
      });

      applyCasePreset("ok_k");
    });
  </script>
</body>
</html>
"""

components.html(html_code, height=1950, scrolling=True)