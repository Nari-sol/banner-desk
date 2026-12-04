import streamlit as st
import streamlit.components.v1 as components

GUIDELINE_HTML = """<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>バナー制作ガイドライン</title>

  <style>
    :root {
      --navy: #172b4d;
      --blue: #2864a5;
      --light-blue: #edf4fb;
      --pale-blue: #f5f8fc;
      --text: #263445;
      --muted: #68788b;
      --border: #dce4ed;
      --white: #ffffff;
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      background: #f4f6f9;
      color: var(--text);
      font-family: "Noto Sans JP", "Yu Gothic", Meiryo, sans-serif;
      line-height: 1.7;
    }

    header {
      background: var(--navy);
      color: var(--white);
      padding: 34px 24px 30px;
    }

    .header-inner,
    main,
    footer {
      width: min(100% - 40px, 1040px);
      margin: 0 auto;
    }

    header h1 {
      margin: 0 0 5px;
      font-size: 27px;
      letter-spacing: 0.04em;
    }

    header p {
      margin: 0;
      color: #d5e0ed;
      font-size: 14px;
    }

    .updated {
      margin-top: 16px;
      color: #c2d2e4;
      font-size: 12px;
    }

    main {
      padding: 28px 0 44px;
    }

    .section {
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 26px 28px;
      margin-bottom: 20px;
      box-shadow: 0 3px 12px rgba(25, 45, 70, 0.035);
    }

    .section-title {
      display: flex;
      align-items: center;
      gap: 12px;
      margin: 0 0 20px;
      color: var(--navy);
      font-size: 20px;
    }

    .section-number {
      color: var(--blue);
      font-size: 14px;
      font-weight: 800;
      letter-spacing: 0.08em;
    }

    h3 {
      margin: 22px 0 10px;
      color: var(--navy);
      font-size: 16px;
    }

    /* 全体共通ルール */
    .common-rule {
      margin-bottom: 22px;
      padding: 17px 20px;
      background: #eef4fb;
      border: 1px solid #cbd9e8;
      border-left: 5px solid var(--blue);
      border-radius: 8px;
    }

    .common-rule h2 {
      margin: 0 0 8px;
      color: var(--navy);
      font-size: 16px;
    }

    .common-rule p {
      margin: 0;
      font-size: 13px;
    }

    .common-rule strong {
      color: var(--navy);
    }

    /* 制作フロー */
    .flow {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
    }

    .flow-item {
      padding: 16px 10px;
      border-radius: 8px;
      background: var(--pale-blue);
      text-align: center;
      font-weight: 700;
      color: var(--navy);
      font-size: 14px;
    }

    .flow-item span {
      display: block;
      color: var(--blue);
      font-size: 11px;
      margin-bottom: 4px;
    }

    .notice {
      margin-top: 16px;
      padding: 13px 16px;
      background: #f0f5fa;
      border-left: 4px solid var(--blue);
      border-radius: 5px;
      font-size: 13px;
    }

    /* 納期基準 */
    .deadline-intro {
      margin: 0 0 16px;
      padding: 15px 16px;
      background: #f0f5fa;
      border-left: 4px solid var(--blue);
      border-radius: 5px;
      font-size: 18px;
      font-weight: 800;
      line-height: 1.5;
    }

    .deadline-detail {
      margin: 0 0 22px;
      font-size: 14px;
      font-weight: 700;
      line-height: 1.8;
    }

    .material-box {
      margin: 0 0 22px;
      padding: 17px 20px;
      border: 1px solid #cbd9e8;
      border-radius: 9px;
      background: #f8fbff;
    }

    .material-box h3 {
      margin: 0 0 8px;
      color: var(--navy);
      font-size: 15px;
    }

    .material-box ul {
      margin: 0;
      padding-left: 20px;
      font-size: 13px;
    }

    .material-box li {
      margin: 4px 0;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
    }

    th,
    td {
      padding: 11px 13px;
      border: 1px solid var(--border);
      text-align: left;
      vertical-align: middle;
    }

    th {
      background: #f0f4f8;
      color: var(--navy);
      font-weight: 700;
    }

    td:last-child,
    th:last-child {
      white-space: nowrap;
      text-align: center;
    }

    .table-note {
      margin: 9px 0 0;
      color: var(--muted);
      font-size: 12px;
    }

    /* 修正対応時の納期ルール */
    .revision-rule {
      margin: 0 0 16px;
      padding: 14px 17px;
      border: 1px solid #cbd9e8;
      border-radius: 8px;
      background: #f8fbff;
      font-size: 13px;
    }

    .revision-rule p {
      margin: 4px 0;
    }

    .revision-rule strong {
      color: var(--navy);
    }

    .communication {
      margin-top: 20px;
      padding: 15px 17px;
      background: #f7f9fc;
      border-radius: 8px;
    }

    .communication h3 {
      margin: 0 0 8px;
      font-size: 15px;
    }

    .communication ul {
      margin: 0;
      padding-left: 20px;
      font-size: 13px;
    }

    .communication li {
      margin: 4px 0;
    }

    /* 納品後の修正対応 */
    .delivery-intro {
      margin: 0 0 18px;
      font-size: 14px;
      line-height: 1.8;
    }

    .post-delivery-table th:first-child {
      width: 38%;
    }

    .post-delivery-table td:last-child,
    .post-delivery-table th:last-child {
      white-space: normal;
      text-align: left;
    }

    .post-delivery-table td {
      font-size: 13px;
      line-height: 1.8;
    }

    .post-delivery-table strong {
      color: var(--navy);
    }

    /* 評価アンケート */
    .rule-card {
      padding: 17px 18px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #fff;
    }

    .rule-card h3 {
      margin: 0 0 10px;
    }

    .rule-card ul {
      margin: 0;
      padding-left: 19px;
      font-size: 13px;
    }

    .rule-card li {
      margin: 5px 0;
    }

    .review-notice {
      margin-top: 14px;
      padding: 13px 16px;
      border-radius: 6px;
      background: var(--light-blue);
      color: var(--navy);
      font-weight: 700;
      font-size: 14px;
    }

    footer {
      padding: 0 0 28px;
      color: var(--muted);
      text-align: center;
      font-size: 11px;
    }

    @media (max-width: 700px) {
      .header-inner,
      main,
      footer {
        width: min(100% - 24px, 1040px);
      }

      header {
        padding: 26px 0;
      }

      header h1 {
        font-size: 22px;
      }

      .section {
        padding: 20px 16px;
      }

      .section-title {
        font-size: 18px;
      }

      .flow {
        grid-template-columns: 1fr 1fr;
        gap: 7px;
      }

      .flow-item {
        padding: 12px 8px;
      }

      .deadline-intro {
        font-size: 16px;
      }

      table {
        font-size: 12px;
      }

      th,
      td {
        padding: 9px 7px;
      }

      .common-rule {
        padding: 15px;
      }

      .post-delivery-table th:first-child {
        width: 40%;
      }
    }
  </style>
</head>

<body>

  <header>
    <div class="header-inner">
      <h1>バナー制作ガイドライン</h1>
      <p>制作依頼から納品までの社内共通ルール</p>
      <div class="updated">
        最終更新日：<span id="lastUpdated"></span>
      </div>
    </div>
  </header>

  <main>

    <!-- 営業日・対応時間の共通ルール -->
    <div class="common-rule">
      <h2>営業日・対応時間の共通ルール</h2>
      <p>
        制作依頼・連絡・返信などについて
        <br>
        <strong>12時までに受けた場合：</strong>当日の16時まで
        <br>
        <strong>12時以降に受けた場合：</strong>翌営業日の16時まで
        <br>
        に確認状況や対応状況をお伝えする最初の返信（一次返信）をいたします。
        <br>
        ※土日祝日・休業日・デザイナーの休暇日は営業日に含みません。
      </p>
    </div>

    <!-- 01 制作フロー -->
    <section class="section">
      <h2 class="section-title">
        <span class="section-number">01</span>
        制作フロー
      </h2>

      <div class="flow">
        <div class="flow-item">
          <span>STEP 01</span>
          アプリの制作依頼
        </div>

        <div class="flow-item">
          <span>STEP 02</span>
          デザイナーが日程を提示し、依頼者の承認で確定
        </div>

        <div class="flow-item">
          <span>STEP 03</span>
          初稿制作
        </div>

        <div class="flow-item">
          <span>STEP 04</span>
          修正対応
        </div>

        <div class="flow-item">
          <span>STEP 05</span>
          校了～最終データの納品
        </div>

        <div class="flow-item">
          <span>STEP 06</span>
          アプリの「納品物・評価」で回答
        </div>
      </div>

      <div class="notice">
        <strong>納期確定のタイミング：</strong>
        デザイナーが日程を提示し、依頼者の承認をもって正式な納期を確定します。
      </div>
    </section>

    <!-- 02 制作・修正の納期基準 -->
    <section class="section">
      <h2 class="section-title">
        <span class="section-number">02</span>
        制作・修正の納期基準
      </h2>

      <p class="deadline-intro">
        納期は原則、アプリの制作依頼に記載された最終納品希望日を元に概算し、初稿予定日をデザイナーから提案します。
      </p>

      <p class="deadline-detail">
        下記は枚数・制作内容に応じた納期目安です。
        繁忙期や他案件が重なる場合は、
        デザイナーから代替納期を提案し、依頼者と相談のうえ、正式な納期を確定します。
      </p>

      <div class="material-box">
        <h3>素材の提出について</h3>
        <ul>
          <li>必要な素材は、原則として制作依頼時に添付してください。</li>
          <li>素材が未提出の場合でも、相談のうえ先行して着手できる工程から進めることが可能です。</li>
          <li>未提出の素材がある場合は、素材の内容と提出予定日を依頼時に明記してください。</li>
          <li>後日提出となる素材がある場合は、仮納期を設定し、素材が全て出そろった時点からの営業日カウントで正式な納期を確定します。</li>
        </ul>
      </div>

      <h3>初稿制作期日の参考目安</h3>

      <table>
        <thead>
          <tr>
            <th>案件区分</th>
            <th>制作内容の目安</th>
            <th>納期目安</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>軽微</td>
            <td>1～2点のバナー／既存デザイン流用・文字変更中心</td>
            <td>2営業日</td>
          </tr>
          <tr>
            <td>通常</td>
            <td>1～3点のバナー／一般的な新規制作</td>
            <td>3営業日</td>
          </tr>
          <tr>
            <td>中規模</td>
            <td>4～6点のバナー／一般的な新規制作</td>
            <td>5営業日</td>
          </tr>
          <tr>
            <td>大規模</td>
            <td>
              LP1点（必要バナー枚数：7～10枚）
              <br>
              印刷物1点（チラシ・POP・ハガキなど）
            </td>
            <td>7営業日</td>
          </tr>
          <tr>
            <td>特大規模</td>
            <td>
              LP1点以上（必要バナー枚数：11枚以上～）
              <br>
              複雑な構成やシリーズ展開など特殊バナー
              <br>
              印刷物1点（複数ページにわたるもの・大型印刷・特殊印刷など）
              <br>
              その他大型案件
            </td>
            <td>個別調整</td>
          </tr>
        </tbody>
      </table>

      <h3>修正対応期日の参考目安</h3>

      <div class="revision-rule">
        <p>
          <strong>デザイナー側のミス・反映漏れ：</strong>
          納期変更なし（最優先で即時修正）
        </p>
        <p>
          <strong>依頼者様側の変更・追加要望：</strong>
          内容に応じて納期を再調整（1営業日～）
        </p>
      </div>

      <table>
        <thead>
          <tr>
            <th>修正区分</th>
            <th>修正内容の目安</th>
            <th>納期目安</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>軽微</td>
            <td>誤字・文字・色・位置の変更</td>
            <td>1営業日</td>
          </tr>
          <tr>
            <td>通常</td>
            <td>画像差し替え・複数箇所の修正・レイアウト調整</td>
            <td>2営業日</td>
          </tr>
          <tr>
            <td>大幅</td>
            <td>方向性・構成変更・大幅な作り直し</td>
            <td>3～5営業日</td>
          </tr>
          <tr>
            <td>再構成</td>
            <td>コンセプト変更など、全体の再設計が必要な場合</td>
            <td>個別調整</td>
          </tr>
        </tbody>
      </table>

      <p class="table-note">
        ※複数回に分けて修正をご指示いただいた場合は、別途、納品スケジュールを再調整する旨をご連絡することがございます。
      </p>

      <p class="table-note">
        ※納期目安は営業日換算です。案件の難易度・業務状況により調整します。
      </p>

      <div class="communication">
        <h3>制作中の報告・連絡について</h3>
        <ul>
          <li>進捗や納期に変更がある場合は、1営業日以内に共有します。</li>
          <li>確認・相談事項には、1営業日以内を目安に返信します。</li>
          <li>重要な遅延や問題は、判明した時点で速やかにご連絡します。</li>
        </ul>
      </div>
    </section>

    <!-- 03 校了～最終データの納品 -->
    <section class="section">
      <h2 class="section-title">
        <span class="section-number">03</span>
        校了～最終データの納品
      </h2>

      <p class="delivery-intro">
        依頼者から修正不要・制作内容の承認連絡があった時点で
        校了とし、最終データ一式を納品いたします。
      </p>

      <h3>データ納品後の修正について</h3>

      <p class="delivery-intro">
        最終納品完了後に修正や追加が発生した場合は、
        「修正の要因（依頼者都合か、デザイナーのミスか）」および
        「変更の規模」に応じて、以下の通り対応いたします。
      </p>

      <table class="post-delivery-table">
        <thead>
          <tr>
            <th>修正の要因・内容</th>
            <th>対応方法</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>
              <strong>1. 依頼者都合による追加・修正</strong>
              <br>
              ① 軽微な修正
              <br>
              （文言の微調整など、すぐに対応可能な場合）
            </td>
            <td>
              稼働状況を確認のうえ、通常営業日を再計算して引き続き対応いたします。
            </td>
          </tr>

          <tr>
            <td>
              <strong>1. 依頼者都合による追加・修正</strong>
              <br>
              ② 大幅な変更・枚数が多い場合の修正
            </td>
            <td>
              初稿の段階を超える大幅なデザイン変更や多数の修正となる場合は、
              「再依頼（新規の追加案件扱い）」として改めて承ります。
            </td>
          </tr>

          <tr>
            <td>
              <strong>2. デザイナーのミスによる修正</strong>
              <br>
              ① デザイナーの入力漏れ・反映ミス・誤字など
            </td>
            <td>
              責任の所在は制作側にあるため、速やかに修正を行い、最優先で再納品いたします。
            </td>
          </tr>
        </tbody>
      </table>
    </section>

    <!-- 04 評価アンケート -->
    <section class="section">
      <h2 class="section-title">
        <span class="section-number">04</span>
        評価アンケート
      </h2>

      <div class="rule-card">
        <h3>評価アンケート</h3>
        <div class="review-notice">
          最終納品完了後、アプリの「納品物・評価」への回答をお願いいたします。
        </div>
        <ul>
          <li>品質・連絡のスムーズさ・ケアレスミスなどについて回答をお願いします。</li>
        </ul>
      </div>
    </section>

  </main>

  <footer>
    バナー制作ガイドライン
  </footer>

  <script>
    const LAST_UPDATED = "2026.11.18";
    document.getElementById("lastUpdated").textContent = LAST_UPDATED;
  </script>

</body>
</html>
"""

def _go_back():
    if st.session_state.get("current_user"):
        prev = st.session_state.get("prev_page", "projects_list")
        if prev == "guideline" or not prev:
            prev = "projects_list"
        st.session_state.page = prev
    else:
        st.session_state.page = "login"
    st.rerun()

def render_guideline_view():
    if st.button("← 戻る", key="guideline_back_top", type="secondary"):
        _go_back()

    components.html(GUIDELINE_HTML, height=2350, scrolling=True)

    if st.button("← 戻る", key="guideline_back_bottom", type="secondary"):
        _go_back()
