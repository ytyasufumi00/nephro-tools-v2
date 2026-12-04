import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="血清Na異常 補液プランナー", layout="wide")

html_code = r"""
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>血清Na異常 補液プランナー＆24時間推移シミュレーター</title>
  <style>
    :root {
      --bg-page: #f1f5f9;
      --bg-card: #ffffff;
      --bg-sub: #f8fafc;
      --bg-dark: #0f172a;
      --bg-dark-card: #1e293b;
      --border-light: #e2e8f0;
      --border-mid: #cbd5e1;
      --text-main: #0f172a;
      --text-sub: #475569;
      --text-muted: #64748b;
      --primary: #0284c7;
      --primary-hover: #0369a1;
      --primary-soft: #e0f2fe;
      --success: #059669;
      --success-soft: #d1fae5;
      --warning: #d97706;
      --warning-soft: #fef3c7;
      --danger: #e11d48;
      --danger-soft: #ffe4e6;
      --radius-lg: 16px;
      --radius-md: 12px;
      --radius-sm: 8px;
      --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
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
      background-color: var(--bg-dark);
      color: #ffffff;
      padding: 12px 16px;
      position: sticky;
      top: 0;
      z-index: 40;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.25);
    }

    .header-inner {
      max-width: 1120px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-icon {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      background: linear-gradient(135deg, #0284c7, #38bdf8);
      color: #ffffff;
      font-weight: 800;
      font-size: 16px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .brand-title {
      font-size: 15px;
      font-weight: 800;
      letter-spacing: -0.01em;
    }

    .brand-sub {
      font-size: 11px;
      color: #94a3b8;
    }

    .preset-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
    }

    .preset-label {
      font-size: 11px;
      color: #94a3b8;
      font-weight: 600;
      margin-right: 2px;
    }

    .btn-preset {
      border: 1px solid #334155;
      background-color: #1e293b;
      color: #f8fafc;
      font-size: 12px;
      font-weight: 700;
      padding: 6px 11px;
      border-radius: var(--radius-sm);
      cursor: pointer;
      white-space: nowrap;
      transition: background-color 0.15s, border-color 0.15s;
    }

    .btn-preset:hover {
      background-color: #334155;
      border-color: #64748b;
    }

    .btn-preset.active-healthy {
      background-color: #059669;
      border-color: #10b981;
    }

    .btn-preset.active-hypo {
      background-color: #0284c7;
      border-color: #38bdf8;
    }

    .btn-preset.active-hyper {
      background-color: #d97706;
      border-color: #fbbf24;
    }

    /* メインコンテナ */
    .container {
      max-width: 1120px;
      margin: 18px auto 0;
      padding: 0 14px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    /* セクションカード */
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
      padding: 12px 18px;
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
      background-color: var(--primary);
      color: #ffffff;
      font-size: 12px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .card-title {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .card-body {
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* モデルバッジ & セレクト */
    .model-controls {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .model-badge {
      font-size: 12px;
      font-weight: 800;
      padding: 4px 11px;
      border-radius: 999px;
      background-color: var(--success-soft);
      color: #065f46;
      border: 1px solid #a7f3d0;
      white-space: nowrap;
    }

    .select-sm {
      font-size: 12px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-mid);
      background-color: #ffffff;
      color: var(--text-main);
    }

    /* 必須入力4列グリッド */
    .grid-4 {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    @media (max-width: 900px) {
      .grid-4 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
    }

    @media (max-width: 520px) {
      .grid-4 {
        grid-template-columns: 1fr;
      }
    }

    .input-box {
      background-color: var(--bg-sub);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 12px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 6px;
    }

    .input-box.goal-box {
      background-color: #f0f9ff;
      border-color: #bae6fd;
    }

    .field-label {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-sub);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
    }

    .req {
      color: var(--danger);
      margin-left: 2px;
    }

    .num-row {
      display: flex;
      align-items: baseline;
      gap: 6px;
    }

    .input-lg {
      width: 100%;
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 10px;
      padding: 6px 10px;
      outline: none;
    }

    .input-lg:focus,
    .input-md:focus,
    .select-md:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(2, 132, 199, 0.16);
    }

    .unit-text {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-muted);
      white-space: nowrap;
    }

    .hint-text {
      font-size: 11px;
      font-weight: 700;
      color: var(--primary-hover);
    }

    .delta-pill {
      font-size: 11px;
      font-weight: 800;
      background-color: #ffffff;
      color: var(--primary-hover);
      border: 1px solid #bae6fd;
      padding: 2px 7px;
      border-radius: 6px;
      white-space: nowrap;
    }

    input[type="range"].range-slider {
      width: 100%;
      accent-color: var(--primary);
      cursor: pointer;
      margin-top: 2px;
    }

    /* 脱水・目標収支バー */
    .dehyd-bar {
      background-color: #fffbeb;
      border: 1px solid #fde68a;
      border-radius: var(--radius-md);
      padding: 12px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .check-label {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      cursor: pointer;
      user-select: none;
    }

    .check-label input[type="checkbox"] {
      width: 17px;
      height: 17px;
      margin-top: 2px;
      accent-color: var(--warning);
      cursor: pointer;
      flex-shrink: 0;
    }

    .check-title {
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
    }

    .check-desc {
      font-size: 11px;
      color: var(--text-sub);
    }

    .balance-control {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-left: auto;
    }

    /* 任意入力アコーディオン */
    .accordion {
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      overflow: hidden;
    }

    .accordion-toggle {
      width: 100%;
      background-color: #f1f5f9;
      border: none;
      padding: 11px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      cursor: pointer;
      text-align: left;
    }

    .accordion-toggle:hover {
      background-color: #e2e8f0;
    }

    .accordion-title {
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .tag-info {
      font-size: 11px;
      font-weight: 700;
      background-color: var(--primary-soft);
      color: var(--primary-hover);
      padding: 2px 8px;
      border-radius: 6px;
    }

    .accordion-body {
      padding: 14px;
      background-color: #ffffff;
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    .accordion-body.hidden {
      display: none;
    }

    @media (max-width: 960px) {
      .accordion-body {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
    }

    @media (max-width: 560px) {
      .accordion-body {
        grid-template-columns: 1fr;
      }
    }

    .opt-group {
      background-color: var(--bg-sub);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 11px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .opt-group-title {
      font-size: 12px;
      font-weight: 800;
      color: var(--text-main);
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 6px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .opt-lv {
      font-size: 10px;
      font-weight: 700;
      color: var(--text-muted);
    }

    .grid-2 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }

    .mini-label {
      display: block;
      font-size: 11px;
      font-weight: 700;
      color: var(--text-sub);
      margin-bottom: 3px;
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

    /* 複数輸液シミュレーター */
    .lock-badge {
      font-size: 11px;
      font-weight: 800;
      padding: 3px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .lock-badge.auto {
      background-color: var(--primary-soft);
      color: var(--primary-hover);
      border: 1px solid #bae6fd;
    }

    .lock-badge.locked {
      background-color: var(--warning-soft);
      color: #92400e;
      border: 1px solid #fde68a;
    }

    .btn-primary {
      background-color: var(--primary);
      color: #ffffff;
      border: none;
      font-size: 12px;
      font-weight: 800;
      padding: 7px 14px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
      transition: background-color 0.15s;
    }

    .btn-primary:hover {
      background-color: var(--primary-hover);
    }

    .slots-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .slot-card {
      border: 1px solid var(--border-mid);
      border-radius: var(--radius-md);
      background-color: #ffffff;
      overflow: hidden;
    }

    /* 輸液スロット上段：絶対に崩れないフレックス配置 */
    .slot-top {
      padding: 11px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
    }

    .slot-id-group {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-shrink: 0;
    }

    .slot-num {
      width: 24px;
      height: 24px;
      border-radius: 7px;
      background-color: var(--bg-dark);
      color: #ffffff;
      font-size: 12px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      white-space: nowrap;
    }

    .slot-role {
      font-size: 11px;
      font-weight: 800;
      padding: 4px 9px;
      border-radius: 7px;
      white-space: nowrap;
      border: 1px solid transparent;
    }

    .role-0 {
      background-color: #e0f2fe;
      color: #075985;
      border-color: #bae6fd;
    }

    .role-1 {
      background-color: #e0e7ff;
      color: #3730a3;
      border-color: #c7d2fe;
    }

    .role-2 {
      background-color: #f1f5f9;
      color: #334155;
      border-color: #cbd5e1;
    }

    .slot-select-wrap {
      flex: 1 1 260px;
      min-width: 220px;
    }

    .slot-select {
      width: 100%;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      background-color: var(--bg-sub);
      border: 1px solid var(--border-mid);
      border-radius: 10px;
      padding: 8px 10px;
      outline: none;
    }

    .slot-select:focus {
      background-color: #ffffff;
      border-color: var(--primary);
    }

    .slot-vol-group {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-left: auto;
      flex-shrink: 0;
    }

    .vol-label {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-sub);
      white-space: nowrap;
    }

    /* 大きめ上下スピナー（△▽）付き数値入力 */
    input[type="number"].vol-spinner {
      width: 112px;
      font-size: 18px;
      font-weight: 800;
      text-align: right;
      color: var(--text-main);
      background-color: var(--bg-sub);
      border: 1px solid var(--border-mid);
      border-radius: 10px;
      padding: 6px 8px;
      outline: none;
    }

    input[type="number"].vol-spinner:focus {
      background-color: #ffffff;
      border-color: var(--primary);
    }

    input[type="number"].vol-spinner::-webkit-inner-spin-button,
    input[type="number"].vol-spinner::-webkit-outer-spin-button {
      opacity: 1 !important;
      height: 32px;
      width: 22px;
      cursor: pointer;
    }

    input[type="number"].bal-spinner {
      width: 112px;
      font-size: 15px;
      font-weight: 800;
      text-align: right;
      color: var(--text-main);
      background-color: #ffffff;
      border: 1px solid var(--border-mid);
      border-radius: 9px;
      padding: 5px 8px;
      outline: none;
    }

    input[type="number"].bal-spinner::-webkit-inner-spin-button,
    input[type="number"].bal-spinner::-webkit-outer-spin-button {
      opacity: 1 !important;
      height: 26px;
      width: 20px;
      cursor: pointer;
    }

    .hourly-pill {
      font-size: 12px;
      font-weight: 800;
      background-color: #f0f9ff;
      color: #0369a1;
      border: 1px solid #bae6fd;
      padding: 5px 9px;
      border-radius: 8px;
      white-space: nowrap;
    }

    .btn-remove {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      border: 1px solid var(--border-light);
      background-color: #ffffff;
      color: #94a3b8;
      font-size: 16px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .btn-remove:hover {
      background-color: var(--danger-soft);
      border-color: #fecdd3;
      color: var(--danger);
    }

    /* 輸液スロット下段サブバー */
    .slot-bottom {
      background-color: var(--bg-sub);
      border-top: 1px solid var(--border-light);
      padding: 7px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 11px;
      color: var(--text-sub);
    }

    .slot-bottom strong {
      color: var(--text-main);
    }

    .slot-actions-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .btn-add-slot {
      border: 2px dashed var(--border-mid);
      background-color: #ffffff;
      color: var(--text-sub);
      font-size: 12px;
      font-weight: 800;
      padding: 8px 14px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .btn-add-slot:hover {
      border-color: var(--primary);
      color: var(--primary-hover);
      background-color: #f0f9ff;
    }

    /* =========================================================================
       最優先要件1: 結果表示ダッシュボード 3列横並びKPIグリッド (絶対に縦積みしない)
       ========================================================================= */
    .kpi-grid-3col {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      width: 100%;
    }

    @media (max-width: 720px) {
      .kpi-grid-3col {
        overflow-x: auto;
        grid-template-columns: repeat(3, minmax(230px, 1fr));
      }
    }

    .kpi-card {
      background-color: var(--bg-dark);
      color: #ffffff;
      border-radius: var(--radius-md);
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
      min-width: 0;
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
      margin-top: 2px;
    }

    .kpi-val {
      font-size: 28px;
      font-weight: 800;
      line-height: 1.15;
      letter-spacing: -0.02em;
    }

    .kpi-val.sky { color: #38bdf8; }
    .kpi-val.emerald { color: #34d399; }
    .kpi-val.amber { color: #fbbf24; }
    .kpi-val.rose { color: #fb7185; }

    .kpi-unit {
      font-size: 13px;
      font-weight: 700;
      color: #cbd5e1;
    }

    .kpi-sub-inline {
      font-size: 11px;
      font-weight: 700;
      color: #94a3b8;
    }

    .kpi-footer {
      border-top: 1px solid #1e293b;
      padding-top: 9px;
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

    .kpi-line span:first-child {
      color: #94a3b8;
      white-space: nowrap;
    }

    .kpi-line strong {
      color: #ffffff;
      font-weight: 700;
      text-align: right;
    }

    .io-pill-box {
      background-color: #1e293b;
      border-radius: 7px;
      padding: 5px 8px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
      font-size: 10.5px;
      color: #e2e8f0;
    }

    .io-tag-in {
      font-weight: 800;
      color: #38bdf8;
    }

    .io-tag-out {
      font-weight: 800;
      color: #fbbf24;
    }

    /* 安全アラート */
    .alerts-stack {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .alert-box {
      border-radius: var(--radius-md);
      padding: 11px 14px;
      border: 1px solid transparent;
      font-size: 12px;
    }

    .alert-box.ok {
      background-color: #ecfdf5;
      border-color: #a7f3d0;
      color: #064e3b;
    }

    .alert-box.warn {
      background-color: #fffbeb;
      border-color: #fde68a;
      color: #78350f;
    }

    .alert-box.danger {
      background-color: #fff1f2;
      border-color: #fecdd3;
      color: #881337;
    }

    .alert-title {
      font-weight: 800;
      font-size: 12.5px;
      margin-bottom: 3px;
    }

    /* グラフコンテナ */
    .chart-panel {
      background-color: var(--bg-sub);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 14px;
    }

    .chart-header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }

    .chart-title {
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
    }

    .chart-sub {
      font-size: 11px;
      color: var(--text-muted);
    }

    .legend-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 14px;
      font-size: 11px;
      font-weight: 700;
      color: var(--text-sub);
    }

    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .dot-line {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background-color: var(--primary);
      display: inline-block;
    }

    .dash-line {
      width: 16px;
      height: 0;
      border-top: 2px dashed var(--warning);
      display: inline-block;
    }

    .zone-swatch {
      width: 14px;
      height: 11px;
      border-radius: 3px;
      background-color: rgba(16, 185, 129, 0.18);
      border: 1px solid #34d399;
      display: inline-block;
    }

    .svg-wrap {
      background-color: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: 10px;
      padding: 8px;
      width: 100%;
    }

    .svg-wrap svg {
      width: 100%;
      height: auto;
      display: block;
    }

    .btn-copy {
      background-color: var(--bg-dark);
      color: #ffffff;
      border: none;
      font-size: 12px;
      font-weight: 800;
      padding: 7px 14px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
    }

    .btn-copy:hover {
      background-color: #1e293b;
    }

    .toast {
      position: fixed;
      bottom: 20px;
      right: 20px;
      background-color: var(--bg-dark);
      color: #ffffff;
      border: 1px solid #334155;
      padding: 11px 16px;
      border-radius: 10px;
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
  <!-- ヘッダー＆3症例プリセット -->
  <header class="app-header">
    <div class="header-inner">
      <div class="brand">
        <div class="brand-icon">Na</div>
        <div>
          <div class="brand-title">血清Na異常 補液プランナー＆24時間推移シミュレーター</div>
          <div class="brand-sub">段階的予測エンジン (Lv.1 Adrogué–Madias 〜 Lv.4 Nguyen–Kurtz式) × 複数輸液100mL刻み設計</div>
        </div>
      </div>

      <div class="preset-bar">
        <span class="preset-label">症例テスト:</span>
        <button type="button" id="preset-btn-healthy" class="btn-preset active-healthy" onclick="applyCasePreset('healthy')">
          ① 健常（Lv.1 最小入力）
        </button>
        <button type="button" id="preset-btn-hypona" class="btn-preset" onclick="applyCasePreset('hypona')">
          ② 低Na血症（SIADHイメージ）
        </button>
        <button type="button" id="preset-btn-hyperna" class="btn-preset" onclick="applyCasePreset('hyperna')">
          ③ 高Na血症（脱水イメージ）
        </button>
      </div>
    </div>
  </header>

  <main class="container">
    <!-- 1. 患者データ・24時間後ゴール設定 -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">1</span>
          <h2 class="card-title">患者データ・24時間後ゴール設定</h2>
        </div>

        <div class="model-controls">
          <span id="model-level-badge" class="model-badge">Lv.1 Adrogué–Madias式（自動選択中）</span>
          <select id="model-override" class="select-sm" aria-label="予測モデル手動切替">
            <option value="auto">自動アップグレード (推奨)</option>
            <option value="1">Lv.1 Adrogué–Madias式 (閉鎖系)</option>
            <option value="2">Lv.2 Adrogué–Madias + Watson式TBW</option>
            <option value="3">Lv.3 Barsoum–Levine式 (開放系)</option>
            <option value="4">Lv.4 Nguyen–Kurtz式 (Edelman完全式)</option>
          </select>
        </div>
      </div>

      <div class="card-body">
        <!-- 必須4項目グリッド -->
        <div class="grid-4">
          <!-- 現在血清Na -->
          <div class="input-box">
            <label for="input-na" class="field-label">
              <span>現在の血清Na <span class="req">*</span></span>
            </label>
            <div class="num-row">
              <input type="number" id="input-na" class="input-lg" value="140.0" step="0.1" min="80" max="200" />
              <span class="unit-text">mEq/L</span>
            </div>
            <div id="na-status-tag" class="hint-text">正常Na域（維持・微調整モード）</div>
          </div>

          <!-- 体重 -->
          <div class="input-box">
            <label for="input-weight" class="field-label">
              <span>体重 <span class="req">*</span></span>
            </label>
            <div class="num-row">
              <input type="number" id="input-weight" class="input-lg" value="60" step="0.5" min="10" max="250" />
              <span class="unit-text">kg</span>
            </div>
            <div id="tbw-summary-tag" class="hint-text" style="color:#475569;">推算TBW: 36.0 L (係数 0.60)</div>
          </div>

          <!-- 体格区分・発症経過 -->
          <div class="input-box">
            <div>
              <label for="input-body-type" class="field-label" style="margin-bottom:4px;">
                <span>体格区分（TBW係数）<span class="req">*</span></span>
              </label>
              <select id="input-body-type" class="select-md">
                <option value="young_male" selected>若年男性 (0.60)</option>
                <option value="elderly_male">高齢男性 / 若年女性 (0.50)</option>
                <option value="elderly_female">高齢女性 (0.45)</option>
              </select>
            </div>
            <div>
              <label for="input-onset" class="field-label" style="margin-bottom:4px;">
                <span>発症経過</span>
              </label>
              <select id="input-onset" class="select-md">
                <option value="chronic" selected>慢性 / 不明</option>
                <option value="acute">急性 (48時間未満)</option>
              </select>
            </div>
          </div>

          <!-- 24時間後の目標血清Na -->
          <div class="input-box goal-box">
            <label for="input-target-na" class="field-label">
              <span style="color:#0c4a6e;">24時間後の目標Na</span>
              <span id="target-delta-badge" class="delta-pill">0.0 mEq/L</span>
            </label>
            <div class="num-row">
              <input type="number" id="input-target-na" class="input-lg" value="140.0" step="0.5" min="90" max="190" style="color:#0c4a6e; border-color:#7dd3fc;" />
              <span class="unit-text" style="color:#0369a1;">mEq/L</span>
            </div>
            <input type="range" id="slider-target-na" class="range-slider" min="100" max="180" step="0.5" value="140.0" />
          </div>
        </div>

        <!-- 脱水兆候・目標24時間水分収支バー -->
        <div class="dehyd-bar">
          <label class="check-label">
            <input type="checkbox" id="input-dehydrated" />
            <div>
              <div class="check-title">脱水兆候あり（水分収支プラスで補正）</div>
              <div class="check-desc">高Na血症（&gt;145 mEq/L）時は自動でONになり、体格に応じたプラス水分収支を目標設定します。</div>
            </div>
          </label>

          <div class="balance-control">
            <label for="input-target-balance" class="vol-label">目標24h水分収支:</label>
            <input type="number" id="input-target-balance" class="bal-spinner" value="0" step="100" min="-3000" max="5000" />
            <span class="unit-text">mL/日</span>
          </div>
        </div>

        <!-- 任意詳細データ入力（初期状態はすべて空欄 → Lv.1判定） -->
        <div class="accordion">
          <button type="button" class="accordion-toggle" onclick="toggleOptionalSection()">
            <span class="accordion-title">
              <span>詳細データ入力（任意：身長・実年齢・尿中電解質・食事・過去24h実績）</span>
              <span class="tag-info">入力が増えると Lv.1 → Lv.4 へ自動アップグレード</span>
            </span>
            <span id="optional-chevron" style="font-size:12px; font-weight:800; color:#475569;">▼ 開く / 閉じる</span>
          </button>

          <div id="optional-panel-body" class="accordion-body">
            <!-- ブロックA: 体格詳細 -->
            <div class="opt-group">
              <div class="opt-group-title">
                <span>体格詳細（Watson式TBW）</span>
                <span class="opt-lv">Lv.2〜</span>
              </div>
              <div class="grid-2">
                <div>
                  <label for="input-height" class="mini-label">身長 (cm)</label>
                  <input type="number" id="input-height" class="input-md" placeholder="未入力" min="80" max="230" step="0.5" />
                </div>
                <div>
                  <label for="input-age" class="mini-label">実年齢 (歳)</label>
                  <input type="number" id="input-age" class="input-md" placeholder="未入力" min="15" max="120" step="1" />
                </div>
              </div>
              <p style="font-size:11px; color:#64748b;">両方入力すると簡易係数ではなくWatson式で総体水分量(TBW)を精密推算します。</p>
            </div>

            <!-- ブロックB: 現在の尿データ -->
            <div class="opt-group">
              <div class="opt-group-title">
                <span>現在の尿データ</span>
                <span class="opt-lv">Lv.3〜</span>
              </div>
              <div class="grid-2">
                <div>
                  <label for="input-una" class="mini-label">尿中Na (mEq/L)</label>
                  <input type="number" id="input-una" class="input-md" placeholder="未入力" min="0" max="300" step="1" />
                </div>
                <div>
                  <label for="input-uk" class="mini-label">尿中K (mEq/L)</label>
                  <input type="number" id="input-uk" class="input-md" placeholder="未入力" min="0" max="200" step="1" />
                </div>
              </div>
              <div>
                <div style="display:flex; justify-content:space-between; align-items:center;">
                  <label for="input-urine-vol" class="mini-label">推定1日尿量 (mL/日)</label>
                  <span id="urine-hourly-hint" style="font-size:10.5px; font-weight:700; color:#0284c7;"></span>
                </div>
                <input type="number" id="input-urine-vol" class="input-md" placeholder="未入力" min="0" max="10000" step="50" />
              </div>
            </div>

            <!-- ブロックC: 食事・飲水・その他Out -->
            <div class="opt-group">
              <div class="opt-group-title">
                <span>食事・飲水・その他Out</span>
                <span class="opt-lv">Lv.3〜4</span>
              </div>
              <div>
                <label for="input-diet-preset" class="mini-label">食事・経管栄養プリセット</label>
                <select id="input-diet-preset" class="select-md">
                  <option value="npo" selected>絶食 (NPO)</option>
                  <option value="hosp_regular">病院常食 (水分1000mL / Na128 / K55)</option>
                  <option value="hosp_low_salt">減塩・腎臓病食 (水分1000mL / Na94 / K38)</option>
                  <option value="general_adult">一般成人日常食 (水分1000mL / Na171 / K60)</option>
                  <option value="enteral_1kcal">経管栄養 1.0kcal×1200mL (水分1020mL)</option>
                  <option value="enteral_1_5kcal">濃厚流動食 1.5kcal×800mL (水分620mL)</option>
                </select>
              </div>
              <div class="grid-2">
                <div>
                  <label for="input-diet-pct" class="mini-label">食事摂取割合 (%)</label>
                  <select id="input-diet-pct" class="select-md">
                    <option value="0" selected>0%</option>
                    <option value="20">20%</option>
                    <option value="30">30%</option>
                    <option value="50">50%</option>
                    <option value="80">80%</option>
                    <option value="100">100%</option>
                  </select>
                </div>
                <div>
                  <label for="input-drink-ml" class="mini-label">追加飲水 (mL/日)</label>
                  <input type="number" id="input-drink-ml" class="input-md" placeholder="0" min="0" max="5000" step="50" />
                </div>
              </div>
              <div class="grid-2">
                <div>
                  <label for="input-insensible" class="mini-label">不感蒸泄 (mL/日)</label>
                  <input type="number" id="input-insensible" class="input-md" placeholder="未入力(550)" min="0" max="3000" step="50" />
                </div>
                <div>
                  <label for="input-stool-ml" class="mini-label">排便喪失 (mL/日)</label>
                  <input type="number" id="input-stool-ml" class="input-md" placeholder="0" min="0" max="5000" step="50" />
                </div>
              </div>
            </div>

            <!-- ブロックD: 過去24h実績 & 臨床背景 -->
            <div class="opt-group">
              <div class="opt-group-title">
                <span>過去24h実績 &amp; 安全閾値</span>
                <span class="opt-lv">Lv.4</span>
              </div>
              <div class="grid-2">
                <div>
                  <label for="input-prev-na" class="mini-label">24h前血清Na</label>
                  <input type="number" id="input-prev-na" class="input-md" placeholder="未入力" min="80" max="200" step="0.1" />
                </div>
                <div>
                  <label for="input-serum-k" class="mini-label">現在血清K</label>
                  <input type="number" id="input-serum-k" class="input-md" placeholder="4.0" min="1.5" max="9.0" step="0.1" />
                </div>
              </div>
              <label class="check-label" style="margin-top:4px;">
                <input type="checkbox" id="input-high-risk" />
                <span style="font-size:11px; font-weight:700; color:#334155; line-height:1.35;">
                  ODS高リスク因子あり（低K・低栄養・アルコール多飲・肝硬変 → 上限 +6 mEq/L）
                </span>
              </label>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. 複数輸液処方シミュレーター（デフォルト3枠 + 任意追加） -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">2</span>
          <h2 class="card-title">24時間 複数輸液処方シミュレーター（100mL刻み）</h2>
          <span id="lock-status-badge" class="lock-badge auto">✨ 自動推奨プラン適用中</span>
        </div>

        <button type="button" class="btn-primary" onclick="resetToRecommended()">
          <span>↻</span>
          <span>推奨処方を再計算・適用</span>
        </button>
      </div>

      <div class="card-body">
        <div id="infusion-slots-list" class="slots-list"></div>

        <div class="slot-actions-row">
          <button type="button" class="btn-add-slot" onclick="addInfusionSlot()">
            <span>＋ 輸液を追加</span>
            <span style="font-weight:500; color:#64748b;">（4剤目以降・混注・別ルート用）</span>
          </button>
          <span style="font-size:11px; color:#64748b;">
            ※ 投与量欄の右端にある上下矢印（△▽）または直接入力で 100 mL ずつ調整できます。
          </span>
        </div>
      </div>
    </section>

    <!-- 3. 予測結果・24時間水分収支・大型推移グラフ -->
    <section class="card">
      <div class="card-header">
        <div class="card-title-group">
          <span class="step-badge">3</span>
          <h2 class="card-title">予測結果・24時間水分収支・推移シミュレーション</h2>
        </div>

        <button type="button" class="btn-copy" onclick="copyClinicalNote()">
          <span>📋</span>
          <span>カルテ記載用テキストをコピー</span>
        </button>
      </div>

      <div class="card-body">
        <!-- 臨床安全アラート -->
        <div id="safety-alerts-container" class="alerts-stack"></div>

        <!-- 3列横並びKPIカード（絶対に横一列に収める） -->
        <div id="kpi-cards-grid" class="kpi-grid-3col"></div>

        <!-- 大型 24時間推移シミュレーショングラフ -->
        <div class="chart-panel">
          <div class="chart-header">
            <div>
              <div class="chart-title">血清Na 24時間推移シミュレーション曲線</div>
              <div class="chart-sub">0時間〜24時間（4時間ごとプロット）の予測血清Na濃度と安全補正ゾーン</div>
            </div>
            <div class="legend-row">
              <span class="legend-item"><span class="dot-line"></span>予測推移</span>
              <span class="legend-item"><span class="dash-line"></span>24h目標値</span>
              <span class="legend-item"><span class="zone-swatch"></span>安全補正ゾーン</span>
            </div>
          </div>

          <div class="svg-wrap">
            <svg id="trajectory-svg" viewBox="0 0 880 310" role="img" aria-label="血清Na 24時間推移シミュレーション曲線"></svg>
          </div>
        </div>
      </div>
    </section>
  </main>

  <div id="toast-banner" class="toast">カルテ記載用テキストをクリップボードにコピーしました</div>

  <script>
    // =========================================================================
    // 1. 日本の主要輸液17製剤マスタ & 食事6種プリセットマスタ
    // =========================================================================
    const IV_FLUIDS = [
      { id: "physio140", name: "フィジオ140 (1%糖加酢酸リンゲル)", short: "フィジオ140", na: 140, k: 4, cl: 115, theoOsm: 354, tonicityOsm: 288, effCation: 144 },
      { id: "ns", name: "生理食塩液 (0.9% NaCl)", short: "生食", na: 154, k: 0, cl: 154, theoOsm: 308, tonicityOsm: 308, effCation: 154 },
      { id: "lr", name: "ラクテック / ソルラクト (乳酸リンゲル)", short: "ラクテック", na: 130, k: 4, cl: 109, theoOsm: 273, tonicityOsm: 273, effCation: 134 },
      { id: "ar", name: "ヴィーンF / ソルアセトF (酢酸リンゲル)", short: "ヴィーンF", na: 130, k: 4, cl: 109, theoOsm: 273, tonicityOsm: 273, effCation: 134 },
      { id: "br", name: "ビカーボン (重炭酸リンゲル)", short: "ビカーボン", na: 135, k: 4, cl: 113.5, theoOsm: 284, tonicityOsm: 284, effCation: 139 },
      { id: "ar_5g", name: "ヴィーンD (5%糖加酢酸リンゲル)", short: "ヴィーンD", na: 130, k: 4, cl: 109, theoOsm: 551, tonicityOsm: 273, effCation: 134 },
      { id: "solita_t3", name: "ソルデム3A / ソリタ-T3号 (3号液・維持液)", short: "ソルデム3A", na: 35, k: 20, cl: 35, theoOsm: 349, tonicityOsm: 110, effCation: 55 },
      { id: "solita_t1", name: "ソリタ-T1号 (1号液・開始液)", short: "1号液(T1)", na: 90, k: 0, cl: 70, theoOsm: 324, tonicityOsm: 180, effCation: 90 },
      { id: "kn1", name: "KN1号輸液 (1号液)", short: "KN1号", na: 77, k: 0, cl: 77, theoOsm: 293, tonicityOsm: 154, effCation: 77 },
      { id: "solita_t2", name: "ソリタ-T2号 (2号液・脱水補給液)", short: "2号液(T2)", na: 84, k: 20, cl: 66, theoOsm: 368, tonicityOsm: 208, effCation: 104 },
      { id: "physio35", name: "フィジオ35 (10%糖加維持液)", short: "フィジオ35", na: 35, k: 20, cl: 35, theoOsm: 666, tonicityOsm: 110, effCation: 55 },
      { id: "solita_t4", name: "ソリタ-T4号 / KN4号 (4号液・術後回復液)", short: "4号液(T4)", na: 30, k: 0, cl: 20, theoOsm: 299, tonicityOsm: 60, effCation: 30 },
      { id: "nacl_half", name: "0.45% NaCl (1/2生食)", short: "1/2生食", na: 77, k: 0, cl: 77, theoOsm: 293, tonicityOsm: 154, effCation: 77 },
      { id: "nacl_3pct_mix", name: "3% NaCl (院内調剤: 生食400mL+10%NaCl 100mL)", short: "3%NaCl(調剤)", na: 465, k: 0, cl: 465, theoOsm: 930, tonicityOsm: 930, effCation: 465 },
      { id: "nacl_3pct", name: "3% NaCl (理論基準値)", short: "3%NaCl(理論)", na: 513, k: 0, cl: 513, theoOsm: 1027, tonicityOsm: 1027, effCation: 513 },
      { id: "d5w", name: "5%ブドウ糖液 (大塚糖液5% / 5%Tz)", short: "5%ブドウ糖液", na: 0, k: 0, cl: 0, theoOsm: 278, tonicityOsm: 0, effCation: 0 },
      { id: "bfreed", name: "ビーフリード (アミノ酸・糖加維持液)", short: "ビーフリード", na: 35, k: 20, cl: 35, theoOsm: 830, tonicityOsm: 110, effCation: 55 }
    ];

    const DIET_PRESETS = {
      npo: { name: "絶食 (NPO)", water: 0, na: 0, k: 0 },
      hosp_regular: { name: "病院常食", water: 1000, na: 128, k: 55 },
      hosp_low_salt: { name: "減塩・腎臓病食", water: 1000, na: 94, k: 38 },
      general_adult: { name: "一般成人日常食", water: 1000, na: 171, k: 60 },
      enteral_1kcal: { name: "経管栄養 1.0kcal×1200mL", water: 1020, na: 42, k: 46 },
      enteral_1_5kcal: { name: "濃厚流動食 1.5kcal×800mL", water: 620, na: 41, k: 35 }
    };

    // =========================================================================
    // 2. アプリ状態管理
    // =========================================================================
    const state = {
      isLocked: false,
      slots: [
        { fluidId: "physio140", volMl: 1500, role: "ベース等張" },
        { fluidId: "nacl_3pct_mix", volMl: 0, role: "Na補正" },
        { fluidId: "d5w", volMl: 0, role: "予備・微調整" }
      ],
      lastEval: null
    };

    function getFluidById(id) {
      return IV_FLUIDS.find((f) => f.id === id) || IV_FLUIDS[0];
    }

    // =========================================================================
    // 3. 患者コンテキスト解析 & TBW / 予測モデル自動判定 (Lv.1 〜 Lv.4)
    // =========================================================================
    function getPatientContext() {
      const na = parseFloat(document.getElementById("input-na").value) || 140.0;
      const weight = Math.max(10, parseFloat(document.getElementById("input-weight").value) || 60.0);
      const bodyType = document.getElementById("input-body-type").value;
      const onset = document.getElementById("input-onset").value;
      const targetNa = parseFloat(document.getElementById("input-target-na").value) || na;
      const isDehydrated = document.getElementById("input-dehydrated").checked;
      const targetBalanceMl = parseFloat(document.getElementById("input-target-balance").value) || 0;

      // 身長・実年齢（両方入力されていればWatson式へアップグレード）
      const hRaw = document.getElementById("input-height").value.trim();
      const aRaw = document.getElementById("input-age").value.trim();
      const height = hRaw !== "" ? parseFloat(hRaw) : null;
      const age = aRaw !== "" ? parseFloat(aRaw) : null;
      const hasBodyDetails = height !== null && !isNaN(height) && age !== null && !isNaN(age);

      const isMale = bodyType === "young_male" || bodyType === "elderly_male";
      let tbw = 0;
      let tbwMethod = "";

      if (hasBodyDetails) {
        if (isMale) {
          tbw = 2.447 - 0.09156 * age + 0.1074 * height + 0.3362 * weight;
        } else {
          tbw = -2.097 + 0.1069 * height + 0.2466 * weight;
        }
        tbw = Math.max(5, tbw);
        tbwMethod = `Watson式 (${tbw.toFixed(1)} L)`;
      } else {
        const coefMap = {
          young_male: 0.60,
          elderly_male: 0.50,
          elderly_female: 0.45
        };
        const coef = coefMap[bodyType] || 0.50;
        tbw = weight * coef;
        tbwMethod = `係数 ${coef.toFixed(2)} (${tbw.toFixed(1)} L)`;
      }

      // 尿データ（U-Na, U-K, 日尿量が揃っていれば開放系 Lv.3〜Lv.4 へ昇格）
      const unaRaw = document.getElementById("input-una").value.trim();
      const ukRaw = document.getElementById("input-uk").value.trim();
      const uVolRaw = document.getElementById("input-urine-vol").value.trim();
      const hasUrine = unaRaw !== "" && ukRaw !== "" && uVolRaw !== "";
      const una = hasUrine ? Math.max(0, parseFloat(unaRaw) || 0) : 0;
      const uk = hasUrine ? Math.max(0, parseFloat(ukRaw) || 0) : 0;
      const uVolMl = hasUrine ? Math.max(0, parseFloat(uVolRaw) || 0) : 0;

      // 食事・飲水・不感蒸泄・排便
      const dietKey = document.getElementById("input-diet-preset").value;
      const dietPreset = DIET_PRESETS[dietKey] || DIET_PRESETS.npo;
      const dietPct = (parseFloat(document.getElementById("input-diet-pct").value) || 0) / 100;
      const drinkRaw = document.getElementById("input-drink-ml").value.trim();
      const drinkMl = drinkRaw !== "" ? Math.max(0, parseFloat(drinkRaw) || 0) : 0;

      const dietWaterMl = Math.round(dietPreset.water * dietPct);
      const oralWaterMl = dietWaterMl + drinkMl;
      const oralNaMeq = dietPreset.na * dietPct;
      const oralKMeq = dietPreset.k * dietPct;

      const insRaw = document.getElementById("input-insensible").value.trim();
      const stoolRaw = document.getElementById("input-stool-ml").value.trim();
      const prevNaRaw = document.getElementById("input-prev-na").value.trim();
      const serumKRaw = document.getElementById("input-serum-k").value.trim();
      const highRisk = document.getElementById("input-high-risk").checked;

      const serumK = serumKRaw !== "" ? parseFloat(serumKRaw) || 4.0 : 4.0;
      const prevNa = prevNaRaw !== "" ? parseFloat(prevNaRaw) : null;

      const hasOralOrHistory =
        oralWaterMl > 0 ||
        oralNaMeq > 0 ||
        oralKMeq > 0 ||
        prevNa !== null ||
        stoolRaw !== "";

      // 自動モデル判定 (Lv.1 〜 Lv.4)
      const override = document.getElementById("model-override").value;
      let autoLevel = 1;
      if (hasUrine) {
        if (hasBodyDetails || hasOralOrHistory || na < 125 || na > 150) {
          autoLevel = 4;
        } else {
          autoLevel = 3;
        }
      } else if (hasBodyDetails) {
        autoLevel = 2;
      }
      const activeLevel = override === "auto" ? autoLevel : parseInt(override, 10);

      // Lv.1〜Lv.2は閉鎖系（Out=0）、Lv.3〜Lv.4は開放系（尿量 + 不感蒸泄[既定550] + 排便[既定0]）
      let insensibleMl = 0;
      let stoolMl = 0;
      let effectiveUrineMl = 0;

      if (activeLevel >= 3) {
        effectiveUrineMl = uVolMl;
        insensibleMl = insRaw !== "" ? Math.max(0, parseFloat(insRaw) || 0) : 550;
        stoolMl = stoolRaw !== "" ? Math.max(0, parseFloat(stoolRaw) || 0) : 0;
      } else {
        effectiveUrineMl = 0;
        insensibleMl = insRaw !== "" ? Math.max(0, parseFloat(insRaw) || 0) : 0;
        stoolMl = stoolRaw !== "" ? Math.max(0, parseFloat(stoolRaw) || 0) : 0;
      }

      const totalOutMl = effectiveUrineMl + insensibleMl + stoolMl;

      return {
        na,
        weight,
        bodyType,
        onset,
        targetNa,
        isDehydrated,
        targetBalanceMl,
        tbw,
        tbwMethod,
        hasBodyDetails,
        hasUrine,
        una,
        uk,
        uVolMl: effectiveUrineMl,
        rawUVolMl: uVolMl,
        dietPreset,
        dietPct,
        dietWaterMl,
        drinkMl,
        oralWaterMl,
        oralNaMeq,
        oralKMeq,
        insensibleMl,
        stoolMl,
        totalOutMl,
        serumK,
        prevNa,
        highRisk,
        autoLevel,
        activeLevel,
        isOverride: override !== "auto"
      };
    }

    // =========================================================================
    // 4. 4段階予測式エンジン (Lv.1 Adrogue-Madias 〜 Lv.4 Nguyen-Kurtz)
    // =========================================================================
    function predictSerumNa(ctx, ivVolMl, ivNaMeq, ivKMeq, level, fractionOfDay = 1.0) {
      const vInfL = (ivVolMl / 1000) * fractionOfDay;
      const infCationMeq = (ivNaMeq + ivKMeq) * fractionOfDay;

      if (level === 1 || level === 2) {
        // Adrogue-Madias 閉鎖系モデル（尿排泄・不感蒸泄をゼロとみなす）
        if (vInfL <= 0) return ctx.na;
        const delta = (infCationMeq - ctx.na * vInfL) / (ctx.tbw + vInfL);
        return ctx.na + delta;
      }

      // Lv.3 (Barsoum-Levine) & Lv.4 (Nguyen-Kurtz) 開放系質量保存モデル
      const vOralL = (ctx.oralWaterMl / 1000) * fractionOfDay;
      const oralCationMeq = (ctx.oralNaMeq + ctx.oralKMeq) * fractionOfDay;

      const vUrineL = (ctx.uVolMl / 1000) * fractionOfDay;
      const urineCationMeq = vUrineL * (ctx.una + ctx.uk);

      const vInsensibleL = (ctx.insensibleMl / 1000) * fractionOfDay;
      const vStoolL = (ctx.stoolMl / 1000) * fractionOfDay;

      const deltaV = vInfL + vOralL - (vUrineL + vInsensibleL + vStoolL);
      const deltaCation = infCationMeq + oralCationMeq - urineCationMeq;
      const denom = Math.max(5.0, ctx.tbw + deltaV);

      if (level === 3) {
        // Barsoum-Levine 式
        return (ctx.na * ctx.tbw + deltaCation) / denom;
      } else {
        // Nguyen-Kurtz 式 (Edelman係数 1.11, 切片 -25.6)
        return ((ctx.na + 25.6) * ctx.tbw + 1.11 * deltaCation) / denom - 25.6;
      }
    }

    // =========================================================================
    // 5. 病態別デフォルト3枠セットアップ & 自動逆算ロジック
    // =========================================================================
    function generateRecommendedSlots(ctx) {
      // 健常・正常Na維持（135〜145かつ目標変化0.5未満かつLv.1最小入力時）はフィジオ140 1500mLを基本表示
      if (
        ctx.na >= 135 &&
        ctx.na <= 145 &&
        Math.abs(ctx.targetNa - ctx.na) < 0.5 &&
        ctx.activeLevel === 1 &&
        !ctx.isDehydrated &&
        ctx.targetBalanceMl === 0
      ) {
        return [
          { fluidId: "physio140", volMl: 1500, role: "ベース等張" },
          { fluidId: "nacl_3pct_mix", volMl: 0, role: "Na補正" },
          { fluidId: "d5w", volMl: 0, role: "予備・微調整" }
        ];
      }

      const isHypo = ctx.na < 135;

      // 目標総水分Inの決定
      let desiredTotalInMl = 0;
      if (ctx.activeLevel >= 3) {
        desiredTotalInMl = Math.max(0, ctx.totalOutMl + ctx.targetBalanceMl);
      } else {
        // Lv.1〜Lv.2閉鎖系では目標Na達成に最適な投与量を探索するため、標準維持量目安を基準にする
        desiredTotalInMl = Math.max(0, Math.round((ctx.weight * 25 + ctx.targetBalanceMl) / 100) * 100);
      }

      const neededIvTotalMl = Math.max(0, Math.round((desiredTotalInMl - ctx.oralWaterMl) / 100) * 100);

      let slot1Fluid = "physio140";
      let slot2Fluid = "nacl_3pct_mix";
      let slot3Fluid = "d5w";
      let role1 = "ベース等張";
      let role2 = "Na補正";
      let role3 = "予備・微調整";

      if (!isHypo) {
        // 高Na血症・正常Na低下方向: ソルデム3A + 5%ブドウ糖液 + フィジオ140(予備)
        slot1Fluid = "solita_t3";
        slot2Fluid = "d5w";
        slot3Fluid = "physio140";
        role1 = "ベース維持";
        role2 = "自由水補正";
        role3 = "予備・循環維持";

        // もし全量ソルデム3Aにしても目標Naより下がりすぎる場合（高U-Na等）はフィジオ140ベースへ自動切替
        const fT3 = getFluidById("solita_t3");
        const predAllT3 = predictSerumNa(
          ctx,
          neededIvTotalMl,
          (neededIvTotalMl / 1000) * fT3.na,
          (neededIvTotalMl / 1000) * fT3.k,
          ctx.activeLevel,
          1.0
        );
        if (predAllT3 < ctx.targetNa - 0.4) {
          slot1Fluid = "physio140";
          role1 = "ベース等張";
        }
      }

      const f1 = getFluidById(slot1Fluid);
      const f2 = getFluidById(slot2Fluid);

      let bestV1 = neededIvTotalMl;
      let bestV2 = 0;
      let bestErr = Infinity;

      if (ctx.activeLevel >= 3) {
        // 開放系: 目標水分収支（総In = neededIvTotalMl + oralWaterMl）を守りながら100mL刻みで最適配合を探索
        const maxSteps = Math.max(0, Math.round(neededIvTotalMl / 100));
        for (let s2 = 0; s2 <= maxSteps; s2++) {
          const v2 = s2 * 100;
          const v1 = (maxSteps - s2) * 100;
          const naMeq = (v1 / 1000) * f1.na + (v2 / 1000) * f2.na;
          const kMeq = (v1 / 1000) * f1.k + (v2 / 1000) * f2.k;
          const pred = predictSerumNa(ctx, v1 + v2, naMeq, kMeq, ctx.activeLevel, 1.0);
          const err = Math.abs(pred - ctx.targetNa);
          if (err < bestErr - 1e-6) {
            bestErr = err;
            bestV1 = v1;
            bestV2 = v2;
          }
        }
      } else {
        // 閉鎖系 (Lv.1〜Lv.2): ベース輸液(最大1000mL) + 補正輸液(0〜3000mL)の100mL刻み組合せから目標Naに最も近い解を探索
        const baseCandidates = [1000, 500, 0];
        for (const v1 of baseCandidates) {
          for (let v2 = 0; v2 <= 3000; v2 += 100) {
            const naMeq = (v1 / 1000) * f1.na + (v2 / 1000) * f2.na;
            const kMeq = (v1 / 1000) * f1.k + (v2 / 1000) * f2.k;
            const pred = predictSerumNa(ctx, v1 + v2, naMeq, kMeq, ctx.activeLevel, 1.0);
            const err = Math.abs(pred - ctx.targetNa);
            if (err < bestErr - 1e-6) {
              bestErr = err;
              bestV1 = v1;
              bestV2 = v2;
            }
          }
        }
      }

      return [
        { fluidId: slot1Fluid, volMl: bestV1, role: role1 },
        { fluidId: slot2Fluid, volMl: bestV2, role: role2 },
        { fluidId: slot3Fluid, volMl: 0, role: role3 }
      ];
    }

    // =========================================================================
    // 6. UI操作イベント & 3症例プリセット定義
    // =========================================================================
    function toggleOptionalSection() {
      const body = document.getElementById("optional-panel-body");
      body.classList.toggle("hidden");
    }

    function updateLockBadge() {
      const badge = document.getElementById("lock-status-badge");
      if (state.isLocked) {
        badge.className = "lock-badge locked";
        badge.textContent = "🔒 手動調整ロック中（処方維持）";
      } else {
        badge.className = "lock-badge auto";
        badge.textContent = "✨ 自動推奨プラン適用中";
      }
    }

    function resetToRecommended() {
      state.isLocked = false;
      updateLockBadge();
      recalculateAll(true);
    }

    function onSlotFluidChange(index, newFluidId) {
      state.slots[index].fluidId = newFluidId;
      state.isLocked = true;
      updateLockBadge();
      recalculateAll(false);
    }

    function onSlotVolumeChange(index, rawVal) {
      const val = Math.max(0, Math.round(parseFloat(rawVal) || 0));
      state.slots[index].volMl = val;
      state.isLocked = true;
      updateLockBadge();
      recalculateAll(false);
    }

    function addInfusionSlot() {
      state.slots.push({
        fluidId: "physio140",
        volMl: 0,
        role: "追加輸液"
      });
      state.isLocked = true;
      updateLockBadge();
      recalculateAll(false);
    }

    function removeInfusionSlot(index) {
      if (state.slots.length <= 1) return;
      state.slots.splice(index, 1);
      state.isLocked = true;
      updateLockBadge();
      recalculateAll(false);
    }

    function syncDefaultsOnNaChange() {
      const na = parseFloat(document.getElementById("input-na").value) || 140.0;
      const weight = Math.max(10, parseFloat(document.getElementById("input-weight").value) || 60.0);
      const targetInput = document.getElementById("input-target-na");
      const targetSlider = document.getElementById("slider-target-na");
      const dehydCheck = document.getElementById("input-dehydrated");
      const balInput = document.getElementById("input-target-balance");

      let newTarget = 140.0;
      if (na < 135) {
        newTarget = Math.min(140.0, Math.round((na + 5.0) * 10) / 10);
        dehydCheck.checked = false;
        balInput.value = "0";
      } else if (na > 145) {
        newTarget = Math.max(140.0, Math.round((na - 6.0) * 10) / 10);
        dehydCheck.checked = true;
        const defaultPlusMl = Math.max(600, Math.round((weight * 20) / 100) * 100);
        balInput.value = String(defaultPlusMl);
      } else {
        newTarget = 140.0;
        dehydCheck.checked = false;
        balInput.value = "0";
      }

      targetInput.value = newTarget.toFixed(1);
      targetSlider.value = String(newTarget);
    }

    function updatePresetButtonStyles(activeKey) {
      const btnH = document.getElementById("preset-btn-healthy");
      const btnLo = document.getElementById("preset-btn-hypona");
      const btnHi = document.getElementById("preset-btn-hyperna");
      btnH.className = "btn-preset" + (activeKey === "healthy" ? " active-healthy" : "");
      btnLo.className = "btn-preset" + (activeKey === "hypona" ? " active-hypo" : "");
      btnHi.className = "btn-preset" + (activeKey === "hyperna" ? " active-hyper" : "");
    }

    function applyCasePreset(presetName) {
      state.isLocked = false;
      updateLockBadge();
      updatePresetButtonStyles(presetName);
      document.getElementById("model-override").value = "auto";

      if (presetName === "healthy") {
        // ① 健常（Lv.1 最小入力）：任意項目はすべて空欄・絶食0%
        document.getElementById("input-na").value = "140.0";
        document.getElementById("input-weight").value = "60";
        document.getElementById("input-body-type").value = "young_male";
        document.getElementById("input-onset").value = "chronic";
        document.getElementById("input-target-na").value = "140.0";
        document.getElementById("slider-target-na").value = "140.0";
        document.getElementById("input-dehydrated").checked = false;
        document.getElementById("input-target-balance").value = "0";

        document.getElementById("input-height").value = "";
        document.getElementById("input-age").value = "";
        document.getElementById("input-una").value = "";
        document.getElementById("input-uk").value = "";
        document.getElementById("input-urine-vol").value = "";
        document.getElementById("input-diet-preset").value = "npo";
        document.getElementById("input-diet-pct").value = "0";
        document.getElementById("input-drink-ml").value = "";
        document.getElementById("input-insensible").value = "";
        document.getElementById("input-stool-ml").value = "";
        document.getElementById("input-prev-na").value = "";
        document.getElementById("input-serum-k").value = "";
        document.getElementById("input-high-risk").checked = false;
      } else if (presetName === "hypona") {
        // ② 低Na血症（SIADHイメージ）
        document.getElementById("input-na").value = "122.0";
        document.getElementById("input-weight").value = "52";
        document.getElementById("input-body-type").value = "elderly_female";
        document.getElementById("input-onset").value = "chronic";
        document.getElementById("input-target-na").value = "127.0";
        document.getElementById("slider-target-na").value = "127.0";
        document.getElementById("input-dehydrated").checked = false;
        document.getElementById("input-target-balance").value = "-200";

        document.getElementById("input-height").value = "154";
        document.getElementById("input-age").value = "74";
        document.getElementById("input-una").value = "95";
        document.getElementById("input-uk").value = "35";
        document.getElementById("input-urine-vol").value = "700";
        document.getElementById("input-diet-preset").value = "hosp_regular";
        document.getElementById("input-diet-pct").value = "30";
        document.getElementById("input-drink-ml").value = "200";
        document.getElementById("input-insensible").value = "550";
        document.getElementById("input-stool-ml").value = "0";
        document.getElementById("input-prev-na").value = "";
        document.getElementById("input-serum-k").value = "4.1";
        document.getElementById("input-high-risk").checked = false;
      } else if (presetName === "hyperna") {
        // ③ 高Na血症（脱水イメージ）
        document.getElementById("input-na").value = "158.0";
        document.getElementById("input-weight").value = "50";
        document.getElementById("input-body-type").value = "elderly_female";
        document.getElementById("input-onset").value = "chronic";
        document.getElementById("input-target-na").value = "151.0";
        document.getElementById("slider-target-na").value = "151.0";
        document.getElementById("input-dehydrated").checked = true;
        document.getElementById("input-target-balance").value = "1100";

        document.getElementById("input-height").value = "152";
        document.getElementById("input-age").value = "82";
        document.getElementById("input-una").value = "18";
        document.getElementById("input-uk").value = "25";
        document.getElementById("input-urine-vol").value = "450";
        document.getElementById("input-diet-preset").value = "hosp_regular";
        document.getElementById("input-diet-pct").value = "20";
        document.getElementById("input-drink-ml").value = "100";
        document.getElementById("input-insensible").value = "600";
        document.getElementById("input-stool-ml").value = "0";
        document.getElementById("input-prev-na").value = "";
        document.getElementById("input-serum-k").value = "4.2";
        document.getElementById("input-high-risk").checked = false;
      }

      recalculateAll(true);
    }

    // =========================================================================
    // 7. レンダリング関数群 (輸液スロット・安全アラート・3列KPIカード・大型SVG)
    // =========================================================================
    function renderInfusionSlots() {
      const container = document.getElementById("infusion-slots-list");
      container.innerHTML = state.slots
        .map((slot, idx) => {
          const f = getFluidById(slot.fluidId);
          const hourly = (slot.volMl / 24).toFixed(1);
          const loadNa = ((slot.volMl / 1000) * f.na).toFixed(0);
          const loadK = ((slot.volMl / 1000) * f.k).toFixed(0);
          const loadTotal = ((slot.volMl / 1000) * f.effCation).toFixed(0);

          const optionsHtml = IV_FLUIDS.map(
            (item) =>
              `<option value="${item.id}" ${item.id === slot.fluidId ? "selected" : ""}>${item.name} [Na:${item.na} / K:${item.k}]</option>`
          ).join("");

          const roleClass = idx === 0 ? "role-0" : idx === 1 ? "role-1" : "role-2";

          return `
            <div class="slot-card">
              <div class="slot-top">
                <div class="slot-id-group">
                  <span class="slot-num">#${idx + 1}</span>
                  <span class="slot-role ${roleClass}">${slot.role}</span>
                </div>

                <div class="slot-select-wrap">
                  <select class="slot-select" aria-label="輸液製剤 #${idx + 1}" onchange="onSlotFluidChange(${idx}, this.value)">
                    ${optionsHtml}
                  </select>
                </div>

                <div class="slot-vol-group">
                  <label class="vol-label">1日投与量:</label>
                  <input type="number" class="vol-spinner" value="${slot.volMl}" step="100" min="0" max="10000"
                    aria-label="1日投与量 #${idx + 1}"
                    onchange="onSlotVolumeChange(${idx}, this.value)"
                    oninput="onSlotVolumeChange(${idx}, this.value)" />
                  <span class="unit-text">mL/日</span>
                  <span class="hourly-pill">= ${hourly} mL/hr</span>
                  ${
                    state.slots.length > 1
                      ? `<button type="button" class="btn-remove" onclick="removeInfusionSlot(${idx})" title="削除">×</button>`
                      : ""
                  }
                </div>
              </div>

              <div class="slot-bottom">
                <div>
                  有効陽イオン: <strong>${f.effCation} mEq/L</strong> ｜ 負荷電解質: <strong>Na ${loadNa} / K ${loadK} mEq</strong>（計 ${loadTotal} mEq/日）
                </div>
                <div>
                  理論浸透圧: <strong>${f.theoOsm} mOsm/L</strong>（有効張度 ${f.tonicityOsm} mOsm/L）
                </div>
              </div>
            </div>
          `;
        })
        .join("");
    }

    function renderSafetyAlerts(ctx, predNa24, netWaterBalMl, ivSum) {
      const container = document.getElementById("safety-alerts-container");
      const alerts = [];
      const delta24 = predNa24 - ctx.na;

      // 1. 低Na血症時の過補正 (ODS) アラート
      const odsLimit = ctx.highRisk ? 6.0 : 8.0;
      if (ctx.na < 135 && delta24 > odsLimit) {
        alerts.push({
          type: "danger",
          title: `🚨 ODS（浸透圧性脱髄症候群）過補正アラート：予測上昇幅 +${delta24.toFixed(1)} mEq/L/24h（上限目安 +${odsLimit.toFixed(0)}）`,
          body: "24時間あたりの血清Na上昇が安全上限を超えています。3%NaClの減量または5%ブドウ糖液の併用を検討してください。"
        });
      }

      // 2. 高Na血症時の急速低下 (脳浮腫) アラート
      if (ctx.na > 145 && delta24 < -10.0) {
        alerts.push({
          type: "danger",
          title: `🚨 脳浮腫リスクアラート：予測低下幅 ${delta24.toFixed(1)} mEq/L/24h（安全目安 -10 mEq/L以内）`,
          body: "血清Naの低下速度が速すぎます。5%ブドウ糖液の一部をフィジオ140や維持液へ置き換えて低下速度を緩めてください。"
        });
      }

      // 3. SIADH Desalination警告
      if (ctx.na < 135 && ctx.hasUrine && ctx.una + ctx.uk > ctx.na && delta24 <= 0 && ivSum.totalVolMl > 0) {
        alerts.push({
          type: "danger",
          title: `🚨 SIADH Desalination（塩類喪失による悪化）警告：U-Na+K (${ctx.una + ctx.uk} mEq/L) > 血清Na (${ctx.na.toFixed(1)})`,
          body: `尿中陽イオン濃度が血清Naを上回っているため、等張液や低張液の投与では自由水が体内に残り血清Naがさらに低下（予測 ${delta24.toFixed(1)} mEq/L）します。水分制限または3%NaClへの切替が必要です。`
        });
      }

      // 4. ADHオフ（水利尿オーバーシュート）警戒アラート
      if (ctx.na < 135 && ctx.hasUrine && ctx.una + ctx.uk < 50) {
        alerts.push({
          type: "warn",
          title: `⚠️ 水利尿（ADH抑制）オーバーシュート警戒：U-Na+K = ${ctx.una + ctx.uk} mEq/L（希釈尿）`,
          body: "循環回復に伴いADH分泌が急停止して大量の希釈尿が出ている可能性があります。予測以上に血清Naが急上昇しやすいため、2〜4時間ごとの採血と時間尿量（>100 mL/hr）の厳重監視を推奨します。"
        });
      }

      // 5. 脱水進行・濃縮マスク警告（※低Na血症 ctx.na < 135 では水制限管理のため絶対に出さない）
      if (ctx.na >= 135 && netWaterBalMl < -500) {
        alerts.push({
          type: "danger",
          title: `🚨 脱水進行・濃縮マスク警告：24時間水分収支が ${netWaterBalMl.toLocaleString()} mL/日 のマイナスです`,
          body: "水分マイナス（体液濃縮）によって血清Naの低下が抑え込まれています。この状態で飲水したり脱水補正の輸液を追加すると、濃縮によるブレーキが外れて血清Naが急降下（脳浮腫リスク）する危険があります。"
        });
      } else if (ctx.isDehydrated && netWaterBalMl <= 0) {
        alerts.push({
          type: "warn",
          title: `⚠️ 脱水補正不足：脱水兆候ONですが、現在の水分収支は ${netWaterBalMl >= 0 ? "+" : ""}${netWaterBalMl.toLocaleString()} mL/日 です`,
          body: "体液欠乏を是正するには「総In > 総Out（水分収支プラス）」となるよう輸液量を増やす必要があります。"
        });
      }

      // 6. 高K血症時のK含有輸液アラート
      if (ctx.serumK >= 5.2 && ivSum.ivKMeq > 0) {
        alerts.push({
          type: "danger",
          title: `🚨 高K血症警告（血清K ${ctx.serumK.toFixed(1)} mEq/L）：K含有輸液が選択されています（IV K ${ivSum.ivKMeq.toFixed(0)} mEq/日）`,
          body: "高K血症がある場合は、Kを含まない生理食塩液・1号液(T1)・5%ブドウ糖液等への変更を検討してください。"
        });
      }

      if (alerts.length === 0) {
        const note =
          ctx.activeLevel <= 2
            ? "Lv.1〜Lv.2 閉鎖系モデル（尿排泄・不感蒸泄未入力）で評価中です。尿データ入力で開放系精密評価へ昇格します。"
            : "現在の処方シミュレーションに重大な安全閾値逸脱アラートはありません（4時間後の採血・尿量フォローを推奨）。";
        container.innerHTML = `<div class="alert-box ok">✅ ${note}</div>`;
        return;
      }

      container.innerHTML = alerts
        .map(
          (a) => `
            <div class="alert-box ${a.type}">
              <div class="alert-title">${a.title}</div>
              <div>${a.body}</div>
            </div>
          `
        )
        .join("");
    }

    function renderKpiCards(ctx, predNa24, ivSum) {
      const container = document.getElementById("kpi-cards-grid");
      const delta24 = predNa24 - ctx.na;
      const deltaStr = `${delta24 >= 0 ? "+" : ""}${delta24.toFixed(1)} mEq/L`;

      const modelNames = {
        1: "Lv.1 Adrogué–Madias式",
        2: "Lv.2 Watson式TBW",
        3: "Lv.3 Barsoum–Levine式",
        4: "Lv.4 Nguyen–Kurtz式"
      };

      const totalInMl = Math.round(ivSum.totalVolMl + ctx.oralWaterMl);
      const totalOutMl = Math.round(ctx.totalOutMl);
      const netWaterBalMl = totalInMl - totalOutMl;
      const netBalStr = `${netWaterBalMl >= 0 ? "+" : ""}${netWaterBalMl.toLocaleString()}`;
      const netBalClass = netWaterBalMl > 0 ? "sky" : netWaterBalMl < 0 ? "amber" : "emerald";

      const outSubNote =
        ctx.activeLevel <= 2
          ? "閉鎖系(Out未算入)"
          : `総In ${totalInMl.toLocaleString()} − 総Out ${totalOutMl.toLocaleString()}`;

      container.innerHTML = `
        <!-- カード1（左）：24時間後の予測血清Na -->
        <div class="kpi-card">
          <div>
            <div class="kpi-header">
              <span>24時間後の予測血清Na</span>
            </div>
            <div class="kpi-main-row">
              <span class="kpi-val sky">${predNa24.toFixed(1)}</span>
              <span class="kpi-unit">mEq/L</span>
            </div>
          </div>
          <div class="kpi-footer">
            <div class="kpi-line">
              <span>24h変化幅 (ΔNa)</span>
              <strong>${deltaStr}（目標 ${ctx.targetNa.toFixed(1)}）</strong>
            </div>
            <div class="kpi-line">
              <span>採用予測モデル</span>
              <strong style="color:#34d399;">${modelNames[ctx.activeLevel]}</strong>
            </div>
          </div>
        </div>

        <!-- カード2（中央）：24時間水分収支 (In − Out) 5項目併記 -->
        <div class="kpi-card">
          <div>
            <div class="kpi-header">
              <span>24時間水分収支 (In − Out)</span>
              <span style="font-size:10.5px;">${outSubNote}</span>
            </div>
            <div class="kpi-main-row">
              <span class="kpi-val ${netBalClass}">${netBalStr}</span>
              <span class="kpi-unit">mL/日</span>
            </div>
          </div>
          <div class="kpi-footer">
            <div class="io-pill-box">
              <span class="io-tag-in">IN内訳</span>
              <span>輸液量 <strong>${Math.round(ivSum.totalVolMl).toLocaleString()}</strong> mL / 経口摂取量 <strong>${Math.round(ctx.oralWaterMl).toLocaleString()}</strong> mL</span>
            </div>
            <div class="io-pill-box">
              <span class="io-tag-out">OUT内訳</span>
              <span>尿量 <strong>${Math.round(ctx.uVolMl).toLocaleString()}</strong> / 不感蒸泄 <strong>${Math.round(ctx.insensibleMl).toLocaleString()}</strong> / 排便 <strong>${Math.round(ctx.stoolMl).toLocaleString()}</strong> mL</span>
            </div>
          </div>
        </div>

        <!-- カード3（右）：輸液合計 & 電解質負荷 -->
        <div class="kpi-card">
          <div>
            <div class="kpi-header">
              <span>輸液合計 / 総電解質負荷</span>
            </div>
            <div class="kpi-main-row">
              <span class="kpi-val amber">${Math.round(ivSum.totalVolMl).toLocaleString()}</span>
              <span class="kpi-unit">mL/日</span>
              <span class="kpi-sub-inline">（${(ivSum.totalVolMl / 24).toFixed(1)} mL/hr）</span>
            </div>
          </div>
          <div class="kpi-footer">
            <div class="kpi-line">
              <span>投与電解質 (IV)</span>
              <strong>Na ${Math.round(ivSum.ivNaMeq)} mEq / K ${Math.round(ivSum.ivKMeq)} mEq</strong>
            </div>
            <div class="kpi-line">
              <span>食事由来電解質</span>
              <strong style="color:#fde68a;">Na ${Math.round(ctx.oralNaMeq)} mEq / K ${Math.round(ctx.oralKMeq)} mEq</strong>
            </div>
          </div>
        </div>
      `;
    }

    function renderTrajectorySvg(ctx, ivSum) {
      const svg = document.getElementById("trajectory-svg");
      const hours = [0, 4, 8, 12, 16, 20, 24];
      const points = hours.map((h) => ({
        h,
        na: predictSerumNa(ctx, ivSum.totalVolMl, ivSum.ivNaMeq, ivSum.ivKMeq, ctx.activeLevel, h / 24)
      }));

      const odsLimit = ctx.highRisk ? 6.0 : 8.0;
      let safeUpper24 = ctx.na + odsLimit;
      let safeLower24 = ctx.na - 10.0;
      if (ctx.na < 135) {
        safeLower24 = ctx.na;
        safeUpper24 = ctx.na + odsLimit;
      } else if (ctx.na > 145) {
        safeUpper24 = ctx.na;
        safeLower24 = ctx.na - 10.0;
      }

      const allVals = [...points.map((p) => p.na), ctx.targetNa, safeUpper24, safeLower24];
      const rawMin = Math.min(...allVals);
      const rawMax = Math.max(...allVals);
      const pad = Math.max(2.0, (rawMax - rawMin) * 0.22);
      const yMin = Math.floor(rawMin - pad);
      const yMax = Math.ceil(rawMax + pad);

      const W = 880;
      const H = 310;
      const margin = { top: 28, right: 44, bottom: 42, left: 58 };
      const plotW = W - margin.left - margin.right;
      const plotH = H - margin.top - margin.bottom;

      const xScale = (h) => margin.left + (h / 24) * plotW;
      const yScale = (val) => margin.top + ((yMax - val) / Math.max(1, yMax - yMin)) * plotH;

      const tickCount = 5;
      let gridHtml = "";
      for (let i = 0; i <= tickCount; i++) {
        const val = yMin + ((yMax - yMin) * i) / tickCount;
        const y = yScale(val);
        gridHtml += `
          <line x1="${margin.left}" y1="${y}" x2="${W - margin.right}" y2="${y}" stroke="#e2e8f0" stroke-width="1" />
          <text x="${margin.left - 10}" y="${y + 4}" text-anchor="end" fill="#64748b" font-size="11" font-weight="600">
            ${val.toFixed(1)}
          </text>
        `;
      }

      let xAxisHtml = "";
      points.forEach((p) => {
        const x = xScale(p.h);
        xAxisHtml += `
          <line x1="${x}" y1="${margin.top}" x2="${x}" y2="${H - margin.bottom}" stroke="#f1f5f9" stroke-width="1" />
          <text x="${x}" y="${H - margin.bottom + 20}" text-anchor="middle" fill="#475569" font-size="12" font-weight="700">
            ${p.h}h
          </text>
        `;
      });

      const x0 = xScale(0);
      const y0 = yScale(ctx.na);
      const x24 = xScale(24);
      const ySafeTop24 = yScale(safeUpper24);
      const ySafeBot24 = yScale(safeLower24);
      const safePoly = `${x0},${y0} ${x24},${ySafeTop24} ${x24},${ySafeBot24}`;

      const yTarget = yScale(ctx.targetNa);

      const linePath = points
        .map((p, i) => `${i === 0 ? "M" : "L"} ${xScale(p.h).toFixed(1)} ${yScale(p.na).toFixed(1)}`)
        .join(" ");

      const dotsHtml = points
        .map((p, idx) => {
          const cx = xScale(p.h);
          const cy = yScale(p.na);
          const labelY = cy - 13 < margin.top + 8 ? cy + 20 : cy - 11;
          const isLast = idx === points.length - 1;
          return `
            <circle cx="${cx}" cy="${cy}" r="${isLast ? 6.5 : 5}" fill="${isLast ? "#0369a1" : "#0284c7"}" stroke="#ffffff" stroke-width="2.5" />
            <rect x="${cx - 22}" y="${labelY - 12}" width="44" height="16" rx="4" fill="#ffffff" fill-opacity="0.92" />
            <text x="${cx}" y="${labelY}" text-anchor="middle" fill="#0f172a" font-size="11.5" font-weight="800">
              ${p.na.toFixed(1)}
            </text>
          `;
        })
        .join("");

      svg.innerHTML = `
        ${gridHtml}
        ${xAxisHtml}
        <polygon points="${safePoly}" fill="#10b981" fill-opacity="0.15" stroke="#34d399" stroke-width="1" stroke-dasharray="3,3" />
        <line x1="${margin.left}" y1="${yTarget}" x2="${W - margin.right}" y2="${yTarget}" stroke="#d97706" stroke-width="2" stroke-dasharray="6,4" />
        <text x="${W - margin.right - 4}" y="${yTarget - 6}" text-anchor="end" fill="#b45309" font-size="11" font-weight="700">
          目標 ${ctx.targetNa.toFixed(1)} mEq/L
        </text>
        <path d="${linePath}" fill="none" stroke="#0284c7" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" />
        ${dotsHtml}
        <text x="16" y="${H / 2}" text-anchor="middle" fill="#64748b" font-size="11" font-weight="700" transform="rotate(-90, 16, ${H / 2})">
          血清Na (mEq/L)
        </text>
      `;
    }

    // =========================================================================
    // 8. 全体再計算 & カルテコピー機能
    // =========================================================================
    function recalculateAll(forceRegenerateSlots = false) {
      const ctx = getPatientContext();

      const naTag = document.getElementById("na-status-tag");
      if (ctx.na < 135) {
        naTag.style.color = "#0369a1";
        naTag.textContent = `低Na血症（安全上限: +${ctx.highRisk ? 6 : 8} mEq/L/24h）`;
      } else if (ctx.na > 145) {
        naTag.style.color = "#b45309";
        naTag.textContent = "高Na血症（安全目安: -10 mEq/L以内/24h）";
      } else {
        naTag.style.color = "#047857";
        naTag.textContent = "正常Na域（維持・微調整モード）";
      }

      document.getElementById("tbw-summary-tag").textContent = `推算TBW: ${ctx.tbwMethod}`;

      const deltaTarget = ctx.targetNa - ctx.na;
      document.getElementById("target-delta-badge").textContent =
        `${deltaTarget >= 0 ? "+" : ""}${deltaTarget.toFixed(1)} mEq/L`;

      const uHint = document.getElementById("urine-hourly-hint");
      uHint.textContent = ctx.rawUVolMl > 0 ? `(= ${(ctx.rawUVolMl / 24).toFixed(1)} mL/hr)` : "";

      const levelLabels = {
        1: "Lv.1 Adrogué–Madias式",
        2: "Lv.2 Adrogué–Madias + Watson式",
        3: "Lv.3 Barsoum–Levine式",
        4: "Lv.4 Nguyen–Kurtz式"
      };
      document.getElementById("model-level-badge").textContent =
        `${levelLabels[ctx.activeLevel]}${ctx.isOverride ? "（手動固定中）" : "（自動選択中）"}`;

      if (forceRegenerateSlots || !state.isLocked) {
        state.slots = generateRecommendedSlots(ctx);
      }

      renderInfusionSlots();

      const ivSum = state.slots.reduce(
        (acc, s) => {
          const f = getFluidById(s.fluidId);
          acc.totalVolMl += s.volMl;
          acc.ivNaMeq += (s.volMl / 1000) * f.na;
          acc.ivKMeq += (s.volMl / 1000) * f.k;
          return acc;
        },
        { totalVolMl: 0, ivNaMeq: 0, ivKMeq: 0 }
      );

      const predNa24 = predictSerumNa(ctx, ivSum.totalVolMl, ivSum.ivNaMeq, ivSum.ivKMeq, ctx.activeLevel, 1.0);
      const totalInMl = Math.round(ivSum.totalVolMl + ctx.oralWaterMl);
      const totalOutMl = Math.round(ctx.totalOutMl);
      const netWaterBalMl = totalInMl - totalOutMl;

      state.lastEval = { ctx, ivSum, predNa24, totalInMl, totalOutMl, netWaterBalMl };

      renderSafetyAlerts(ctx, predNa24, netWaterBalMl, ivSum);
      renderKpiCards(ctx, predNa24, ivSum);
      renderTrajectorySvg(ctx, ivSum);
    }

    function copyClinicalNote() {
      if (!state.lastEval) return;
      const { ctx, ivSum, predNa24, totalInMl, totalOutMl, netWaterBalMl } = state.lastEval;
      const delta24 = predNa24 - ctx.na;

      const modelNames = {
        1: "Lv.1 Adrogue-Madias式",
        2: "Lv.2 Adrogue-Madias + Watson式",
        3: "Lv.3 Barsoum-Levine式",
        4: "Lv.4 Nguyen-Kurtz式(Edelman完全質量保存モデル)"
      };

      const activeSlotsLines = state.slots
        .filter((s) => s.volMl > 0)
        .map((s, idx) => {
          const f = getFluidById(s.fluidId);
          return `  ${idx + 1}) ${f.name}: ${s.volMl} mL/日 (${(s.volMl / 24).toFixed(1)} mL/hr)`;
        });
      if (activeSlotsLines.length === 0) {
        activeSlotsLines.push("  1) 輸液投与なし (0 mL/日)");
      }

      const urineLine = ctx.hasUrine
        ? `・尿データ: U-Na ${ctx.una} / U-K ${ctx.uk} mEq/L, 推定尿量 ${Math.round(ctx.uVolMl)} mL/日`
        : "・尿データ: 未入力（閉鎖系評価）";

      const text = [
        "【血清Na異常 補液プラン評価（複数輸液シミュレーション）】",
        `・現在血清Na: ${ctx.na.toFixed(1)} mEq/L → 24h後目標Na: ${ctx.targetNa.toFixed(1)} mEq/L`,
        `・体格・TBW: 体重 ${ctx.weight.toFixed(1)} kg / 推算TBW ${ctx.tbwMethod}`,
        `・採用予測モデル: ${modelNames[ctx.activeLevel]}`,
        urineLine,
        "・24時間補液レジメン:",
        ...activeSlotsLines,
        `・輸液合計: ${Math.round(ivSum.totalVolMl)} mL/日 (計 ${(ivSum.totalVolMl / 24).toFixed(1)} mL/hr)｜IV Na ${Math.round(ivSum.ivNaMeq)} / K ${Math.round(ivSum.ivKMeq)} mEq`,
        `・24時間水分収支: ${netWaterBalMl >= 0 ? "+" : ""}${netWaterBalMl} mL/日 (総In ${totalInMl} − 総Out ${totalOutMl} mL)`,
        `  [IN内訳] 輸液量 ${Math.round(ivSum.totalVolMl)} mL / 経口摂取量 ${Math.round(ctx.oralWaterMl)} mL`,
        `  [OUT内訳] 尿量 ${Math.round(ctx.uVolMl)} mL / 不感蒸泄 ${Math.round(ctx.insensibleMl)} mL / 排便 ${Math.round(ctx.stoolMl)} mL`,
        `・24h後予測血清Na: ${predNa24.toFixed(1)} mEq/L (${delta24 >= 0 ? "+" : ""}${delta24.toFixed(1)} mEq/L/24h)`,
        "・モニタリング: 4時間後に血清Na・K・尿量を再検し、過補正(ODS/脳浮腫)兆候時は投与量を調整。"
      ].join("\n");

      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand("copy");
        const toast = document.getElementById("toast-banner");
        toast.classList.add("show");
        setTimeout(() => toast.classList.remove("show"), 2600);
      } finally {
        document.body.removeChild(textarea);
      }
    }

    // =========================================================================
    // 9. 初期化イベント登録
    // =========================================================================
    window.addEventListener("DOMContentLoaded", () => {
      document.getElementById("input-na").addEventListener("input", () => {
        syncDefaultsOnNaChange();
        recalculateAll(false);
      });

      document.getElementById("input-target-na").addEventListener("input", (e) => {
        document.getElementById("slider-target-na").value = e.target.value;
        recalculateAll(false);
      });
      document.getElementById("slider-target-na").addEventListener("input", (e) => {
        document.getElementById("input-target-na").value = parseFloat(e.target.value).toFixed(1);
        recalculateAll(false);
      });

      document.getElementById("input-dehydrated").addEventListener("change", (e) => {
        const weight = Math.max(10, parseFloat(document.getElementById("input-weight").value) || 60.0);
        const balInput = document.getElementById("input-target-balance");
        if (e.target.checked && parseFloat(balInput.value) <= 0) {
          balInput.value = String(Math.max(600, Math.round((weight * 20) / 100) * 100));
        } else if (!e.target.checked) {
          balInput.value = "0";
        }
        recalculateAll(false);
      });

      document.getElementById("input-diet-preset").addEventListener("change", (e) => {
        const pctSelect = document.getElementById("input-diet-pct");
        if (e.target.value === "npo") {
          pctSelect.value = "0";
        } else if (pctSelect.value === "0") {
          pctSelect.value = "100";
        }
        recalculateAll(false);
      });

      const watchIds = [
        "input-weight",
        "input-body-type",
        "input-onset",
        "input-target-balance",
        "input-height",
        "input-age",
        "input-una",
        "input-uk",
        "input-urine-vol",
        "input-diet-pct",
        "input-drink-ml",
        "input-insensible",
        "input-stool-ml",
        "input-prev-na",
        "input-serum-k",
        "input-high-risk",
        "model-override"
      ];
      watchIds.forEach((id) => {
        const el = document.getElementById(id);
        el.addEventListener("input", () => recalculateAll(false));
        el.addEventListener("change", () => recalculateAll(false));
      });

      // 初期状態は「① 健常（Lv.1 最小入力）」で起動
      applyCasePreset("healthy");
    });
  </script>
</body>
</html>
"""

components.html(html_code, height=1650, scrolling=True)