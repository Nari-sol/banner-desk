import streamlit as st
from database import get_db_cursor
from services.action_runner import is_busy

STATUS_LABELS = {
    'waiting_acceptance': ('受付待ち', '#fd7e14'),
    'reviewing': ('日程承認待ち', '#0dcaf0'),
    'in_progress': ('制作中', '#0d6efd'),
    'waiting_client_review': ('依頼者確認待ち', '#6f42c1'),
    'revising': ('修正対応待ち', '#d63384'),
    'waiting_delivery': ('校了（納品待ち）', '#20c997'),
    'delivered': ('納品完了', '#198754'),
    'cancelled': ('取消済み', '#6c757d')
}

def render_projects_list(current_user: dict):
    col_t, col_a = st.columns([7, 3])
    with col_t:
        st.markdown("### 📋 案件一覧")
        if current_user["role"] == "admin":
            st.caption("全依頼部署の案件が表示されています。")
        else:
            st.caption(f"{current_user['display_name']} の依頼案件が表示されています。")
            
    with col_a:
        if current_user["role"] != "admin":
            if st.button("➕ 新規制作依頼", type="primary", use_container_width=True, disabled=is_busy()):
                st.session_state.pop("copy_from_project_id", None)
                st.session_state.pop("_applied_copy_from_id", None)
                st.session_state.page = "project_create"
                st.rerun()
        else:
            if st.button("⚙️ 業務ルール設定", use_container_width=True, disabled=is_busy()):
                st.session_state.page = "settings"
                st.rerun()

    try:
        with get_db_cursor(commit=False) as cur:
            if current_user["role"] == "admin":
                cur.execute("""
                    SELECT p.*, u.display_name as requester_name
                    FROM projects p
                    JOIN users u ON p.requester_id = u.id
                    ORDER BY p.id DESC
                """)
            else:
                cur.execute("""
                    SELECT p.*, u.display_name as requester_name
                    FROM projects p
                    JOIN users u ON p.requester_id = u.id
                    WHERE p.requester_id = %s
                    ORDER BY p.id DESC
                """, (current_user["id"],))
            projects = cur.fetchall()

            # 制作物アイテムを取得（検索対象に含めるため）
            media_text_map = {}
            if projects:
                project_ids = [p["id"] for p in projects]
                cur.execute("""
                    SELECT project_id, media_category, custom_media_name, item_name, custom_item_name
                    FROM project_media_items
                    WHERE project_id = ANY(%s)
                """, (project_ids,))
                for m in cur.fetchall():
                    parts = [
                        m.get("media_category") or "",
                        m.get("custom_media_name") or "",
                        m.get("item_name") or "",
                        m.get("custom_item_name") or "",
                    ]
                    media_text_map.setdefault(m["project_id"], []).append(" ".join(parts))
    except Exception as e:
        st.error(f"案件の取得に失敗しました: {e}")
        return

    # 検索・フィルターエリア
    with st.container(border=True):
        if current_user["role"] == "admin":
            f_col1, f_col2, f_col3, f_col4 = st.columns([4, 2.5, 2.5, 2])
        else:
            f_col1, f_col2, f_col4 = st.columns([5, 3, 2])
            f_col3 = None

        with f_col1:
            search_query = st.text_input(
                "🔍 キーワード検索（スペース区切りで複数語可）",
                placeholder="案件番号(#12)、案件名、担当者、原稿、制作物などで検索...",
                key="projects_search_query"
            ).strip()

        with f_col2:
            status_options = ["all"] + list(STATUS_LABELS.keys())
            selected_status = st.selectbox(
                "ステータス",
                options=status_options,
                format_func=lambda k: "すべて表示" if k == "all" else STATUS_LABELS[k][0],
                key="projects_status_filter"
            )

        selected_requester = "all"
        if f_col3 is not None:
            with f_col3:
                requester_names = sorted({p["requester_name"] for p in projects if p.get("requester_name")})
                selected_requester = st.selectbox(
                    "依頼部署",
                    options=["all"] + requester_names,
                    format_func=lambda k: "すべての部署" if k == "all" else k,
                    key="projects_requester_filter"
                )

        with f_col4:
            sort_option = st.selectbox(
                "並び順",
                options=["id_desc", "delivery_asc", "id_asc"],
                format_func=lambda k: {
                    "id_desc": "新しい順",
                    "delivery_asc": "希望納品日が近い順",
                    "id_asc": "古い順"
                }[k],
                key="projects_sort_option"
            )

    # 取り消し済み案件のカウント（検索前の全体数ではなく参考表示用）
    cancelled_count = sum(1 for p in projects if p["status"] == "cancelled")

    # フィルタリング実行
    filtered_projects = []
    keywords = [kw.lower() for kw in search_query.replace("　", " ").split(" ") if kw] if search_query else []

    for p in projects:
        # ステータスフィルター
        if selected_status != "all" and p["status"] != selected_status:
            continue

        # 依頼部署フィルター
        if selected_requester != "all" and p.get("requester_name") != selected_requester:
            continue

        # キーワード検索（AND検索）
        if keywords:
            searchable_fields = [
                f"#{p['id']}",
                str(p["id"]),
                p.get("title") or "",
                p.get("item_name") or "",
                p.get("requester_name") or "",
                p.get("requester_person_name") or "",
                p.get("purpose") or "",
                p.get("product_description") or "",
                p.get("appeal_point") or "",
                p.get("selling_point") or "",
                p.get("customer_benefit") or "",
                p.get("content_text") or "",
                p.get("required_elements") or "",
                p.get("purpose_and_problem") or "",
                p.get("design_taste") or "",
                p.get("placement") or "",
                " ".join(media_text_map.get(p["id"], [])),
            ]
            haystack = " ".join(searchable_fields).lower()
            if not all(kw in haystack for kw in keywords):
                continue

        filtered_projects.append(p)

    # 取り消し済み案件の表示切り替え（ステータスで「取消済み」を明示選択している場合はそのまま表示）
    col_filter1, col_filter2 = st.columns([7, 3])
    if selected_status == "cancelled":
        display_projects = list(filtered_projects)
    else:
        active_projects = [p for p in filtered_projects if p["status"] != "cancelled"]
        cancelled_projects = [p for p in filtered_projects if p["status"] == "cancelled"]
        with col_filter2:
            show_cancelled = st.checkbox(
                f"取り消し済みを表示 ({len(cancelled_projects)}件)",
                value=False,
                key="show_cancelled_projects_checkbox"
            )
        display_projects = list(active_projects)
        if show_cancelled:
            display_projects.extend(cancelled_projects)

    # 並び替え
    if sort_option == "delivery_asc":
        display_projects.sort(key=lambda x: (0 if x.get("desired_delivery_date") else 1, str(x.get("desired_delivery_date") or "9999-12-31"), -x["id"]))
    elif sort_option == "id_asc":
        display_projects.sort(key=lambda x: x["id"])
    else:
        display_projects.sort(key=lambda x: -x["id"])

    with col_filter1:
        st.caption(f"表示件数: **{len(display_projects)}** 件（全 {len(projects)} 件中）")

    if not display_projects:
        if search_query or selected_status != "all" or selected_requester != "all":
            st.info("検索・絞り込み条件に一致する案件は見つかりませんでした。")
        elif cancelled_count > 0:
            st.info(f"進行中の案件はありません（取り消し済み案件が {cancelled_count} 件あります。「取り消し済みを表示」をオンにすると確認できます）。")
        else:
            st.info("現在、表示できる案件はありません（0件）。")
        return

    for p in display_projects:
        status_text, status_color = STATUS_LABELS.get(p["status"], (p["status"], "#6c757d"))
        is_cancelled = (p["status"] == "cancelled")
        
        with st.container(border=True):
            c1, c2, c3, c4 = st.columns([5, 2, 3, 2])
            with c1:
                st.markdown(f"**#{p['id']} {p['title']}**")
                st.caption(f"依頼部署: {p['requester_name']} | 担当者: {p['requester_person_name'] or '未指定'}")
                if is_cancelled and p.get("cancel_reason"):
                    st.caption(f"取り消し理由: {p['cancel_reason']}")
            with c2:
                st.markdown(f"<span style='background-color: {status_color}; color: white; padding: 3px 8px; border-radius: 4px; font-size: 12px;'>{status_text}</span>", unsafe_allow_html=True)
            with c3:
                if is_cancelled:
                    st.caption("※ 進行停止")
                else:
                    deliv = p["desired_delivery_date"] or "未定"
                    st.caption(f"希望納品日: **{deliv}**")
                    if p["first_draft_deadline"]:
                        st.caption(f"初稿目安: {p['first_draft_deadline']}")
            with c4:
                if st.button("詳細を見る", key=f"view_p_{p['id']}", use_container_width=True, disabled=is_busy()):
                    st.session_state.current_project_id = p["id"]
                    st.session_state.page = "project_detail"
                    st.rerun()
                if current_user["role"] != "admin":
                    if st.button("📋 複製", key=f"dup_p_{p['id']}", use_container_width=True, disabled=is_busy(), help="この案件の内容をコピーして新規制作依頼を作成"):
                        st.session_state.copy_from_project_id = p["id"]
                        st.session_state.pop("_applied_copy_from_id", None)
                        st.session_state.page = "project_create"
                        st.rerun()
