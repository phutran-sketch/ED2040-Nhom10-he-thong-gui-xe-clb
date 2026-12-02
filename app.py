import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path
import hashlib

DB_PATH = Path(__file__).with_name("parking.db")
FEE = 5000

st.set_page_config(page_title="Quản lý gửi xe CLB", page_icon="🅿️", layout="wide")

def connect():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            card_uid TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            balance INTEGER NOT NULL DEFAULT 0 CHECK(balance >= 0),
            active INTEGER NOT NULL DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS parking (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            card_uid TEXT NOT NULL,
            plate TEXT NOT NULL,
            checkin_time TEXT NOT NULL,
            checkout_time TEXT,
            fee INTEGER,
            status TEXT NOT NULL DEFAULT 'Đang gửi'
        );
        CREATE INDEX IF NOT EXISTS idx_parking_plate ON parking(plate);
        CREATE INDEX IF NOT EXISTS idx_parking_card ON parking(card_uid);
        """)
        conn.execute(
            "INSERT OR IGNORE INTO members(card_uid, full_name, balance, active) VALUES (?, ?, ?, 1)",
            ("CLB001", "Thành viên mẫu", 50000)
        )

def pw_hash(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def login_screen():
    st.markdown("<h1 style='text-align:center'>🅿️ QUẢN LÝ GỬI XE CLB</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:gray'>Hệ thống quản lý thẻ từ và lượt gửi xe</p>", unsafe_allow_html=True)
    _, center, _ = st.columns([1, 1.2, 1])
    with center:
        with st.container(border=True):
            st.subheader("Đăng nhập")
            username = st.text_input("Tên đăng nhập", placeholder="Nhập tên đăng nhập")
            password = st.text_input("Mật khẩu", type="password", placeholder="Nhập mật khẩu")
            if st.button("Đăng nhập", type="primary", use_container_width=True):
                if username == "admin" and pw_hash(password) == pw_hash("admin123"):
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Tên đăng nhập hoặc mật khẩu không đúng.")

def get_member(card_uid):
    with connect() as conn:
        return conn.execute(
            "SELECT * FROM members WHERE card_uid = ? AND active = 1",
            (card_uid.strip(),)
        ).fetchone()

def receive_vehicle():
    st.subheader("🚗 Nhận xe")
    st.caption("Quẹt thẻ từ vào đầu đọc (đầu đọc USB thường nhập UID như bàn phím), sau đó nhập biển số.")
    with st.form("receive_form", clear_on_submit=True):
        card_uid = st.text_input("Mã thẻ từ (UID)", placeholder="Ví dụ: CLB001")
        plate = st.text_input("Biển số xe", placeholder="Ví dụ: 29A-123.45").upper().strip()
        submitted = st.form_submit_button("Xác nhận nhận xe", type="primary")
    if submitted:
        uid = card_uid.strip()
        plate = plate.strip().upper()
        if not uid or not plate:
            st.error("Vui lòng nhập đầy đủ mã thẻ và biển số.")
            return
        member = get_member(uid)
        if not member:
            st.error("Thẻ không tồn tại hoặc đã bị khóa. Hãy kiểm tra UID hoặc liên hệ quản trị viên.")
            return
        with connect() as conn:
            active_plate = conn.execute(
                "SELECT id FROM parking WHERE plate = ? AND status = 'Đang gửi'", (plate,)
            ).fetchone()
            active_card = conn.execute(
                "SELECT id FROM parking WHERE card_uid = ? AND status = 'Đang gửi'", (uid,)
            ).fetchone()
            if active_plate:
                st.error("Biển số này đang có lượt gửi chưa kết thúc.")
                return
            if active_card:
                st.error("Thẻ này đang được gắn với một xe chưa lấy.")
                return
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.execute(
                "INSERT INTO parking(card_uid, plate, checkin_time, status) VALUES (?, ?, ?, 'Đang gửi')",
                (uid, plate, now)
            )
        st.success(f"Đã ghi nhận xe {plate} lúc {now}. Chủ thẻ: {member['full_name']}.")

def checkout_vehicle():
    st.subheader("🔑 Lấy xe và đối chiếu")
    st.caption("Nhập/quẹt đúng thẻ đã dùng lúc nhận xe và nhập lại biển số để hệ thống đối chiếu.")
    with st.form("checkout_form", clear_on_submit=True):
        card_uid = st.text_input("Mã thẻ từ (UID)", placeholder="Quẹt thẻ để đọc UID")
        plate = st.text_input("Biển số xe", placeholder="Nhập biển số trên xe").upper().strip()
        submitted = st.form_submit_button("Kiểm tra và lấy xe", type="primary")
    if submitted:
        uid, plate = card_uid.strip(), plate.strip().upper()
        if not uid or not plate:
            st.error("Thiếu mã thẻ hoặc biển số. Vui lòng nhập lại.")
            return
        member = get_member(uid)
        if not member:
            st.error("Thẻ không hợp lệ hoặc đã bị khóa. Chưa thực hiện trừ tiền.")
            return
        with connect() as conn:
            record = conn.execute("""
                SELECT * FROM parking
                WHERE card_uid = ? AND plate = ? AND status = 'Đang gửi'
                ORDER BY id DESC LIMIT 1
            """, (uid, plate)).fetchone()
            if not record:
                by_card = conn.execute("""
                    SELECT plate FROM parking
                    WHERE card_uid = ? AND status = 'Đang gửi'
                    ORDER BY id DESC LIMIT 1
                """, (uid,)).fetchone()
                by_plate = conn.execute("""
                    SELECT card_uid FROM parking
                    WHERE plate = ? AND status = 'Đang gửi'
                    ORDER BY id DESC LIMIT 1
                """, (plate,)).fetchone()
                if by_card:
                    st.error(f"Biển số không khớp. Thẻ này đang gắn với biển số {by_card['plate']}. Chưa trừ tiền.")
                elif by_plate:
                    st.error("Mã thẻ không khớp với dữ liệu nhận xe. Chưa trừ tiền.")
                else:
                    st.error("Không tìm thấy lượt gửi đang hoạt động. Vui lòng kiểm tra lại thông tin.")
                return
            if member["balance"] < FEE:
                st.error(f"Số dư không đủ. Số dư hiện tại: {member['balance']:,} VND; phí cần trả: {FEE:,} VND. Chưa hoàn tất lấy xe.")
                return
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.execute("UPDATE members SET balance = balance - ? WHERE card_uid = ?", (FEE, uid))
            conn.execute("""
                UPDATE parking SET checkout_time = ?, fee = ?, status = 'Đã lấy'
                WHERE id = ? AND status = 'Đang gửi'
            """, (now, FEE, record["id"]))
            remaining = conn.execute("SELECT balance FROM members WHERE card_uid = ?", (uid,)).fetchone()["balance"]
        st.success(f"Đối chiếu thành công. Xe {plate} đã được lấy lúc {now}. Đã trừ {FEE:,} VND.")
        st.info(f"Số dư còn lại: {remaining:,} VND.")

def member_management():
    st.subheader("💳 Quản lý thẻ thành viên")
    st.caption("Tạo thẻ mới hoặc nạp tiền vào tài khoản thành viên.")
    with st.form("member_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        uid = c1.text_input("UID thẻ")
        name = c2.text_input("Họ và tên")
        balance = st.number_input("Số dư ban đầu / số tiền nạp (VND)", min_value=0, step=5000, value=0)
        action = st.radio("Thao tác", ["Thêm thẻ mới", "Nạp tiền"], horizontal=True)
        submitted = st.form_submit_button("Lưu thông tin", type="primary")
    if submitted:
        uid, name = uid.strip(), name.strip()
        if not uid:
            st.error("UID thẻ không được để trống.")
        elif action == "Thêm thẻ mới" and not name:
            st.error("Vui lòng nhập họ tên thành viên.")
        else:
            try:
                with connect() as conn:
                    if action == "Thêm thẻ mới":
                        conn.execute("INSERT INTO members(card_uid, full_name, balance, active) VALUES (?, ?, ?, 1)", (uid, name, int(balance)))
                    else:
                        cur = conn.execute("UPDATE members SET balance = balance + ? WHERE card_uid = ? AND active = 1", (int(balance), uid))
                        if cur.rowcount == 0:
                            st.error("Không tìm thấy thẻ đang hoạt động.")
                            return
                st.success("Đã lưu thông tin thẻ.")
            except sqlite3.IntegrityError:
                st.error("UID này đã tồn tại. Hãy kiểm tra lại.")

    with connect() as conn:
        members = pd.read_sql_query("SELECT card_uid AS 'UID thẻ', full_name AS 'Họ tên', balance AS 'Số dư (VND)', CASE active WHEN 1 THEN 'Hoạt động' ELSE 'Đã khóa' END AS 'Trạng thái' FROM members ORDER BY full_name", conn)
    st.dataframe(members, use_container_width=True, hide_index=True)

def search_and_history():
    st.subheader("🔎 Tìm kiếm và lịch sử")
    keyword = st.text_input("Tìm theo biển số hoặc UID thẻ", placeholder="Nhập từ khóa...")
    with connect() as conn:
        df = pd.read_sql_query("""
            SELECT plate AS 'Biển số', card_uid AS 'UID thẻ',
                   checkin_time AS 'Thời gian nhận xe',
                   COALESCE(checkout_time, '') AS 'Thời gian lấy xe',
                   COALESCE(fee, 0) AS 'Phí (VND)', status AS 'Trạng thái'
            FROM parking ORDER BY id DESC
        """, conn)
    if keyword.strip():
        k = keyword.strip().lower()
        df = df[df["Biển số"].str.lower().str.contains(k, na=False) |
                df["UID thẻ"].str.lower().str.contains(k, na=False)]
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("⬇️ Tải lịch sử CSV", df.to_csv(index=False).encode("utf-8-sig"),
                       "lich_su_gui_xe.csv", "text/csv")

def statistics():
    st.subheader("📊 Thống kê")
    with connect() as conn:
        total = conn.execute("SELECT COUNT(*) FROM parking").fetchone()[0]
        active = conn.execute("SELECT COUNT(*) FROM parking WHERE status = 'Đang gửi'").fetchone()[0]
        completed = conn.execute("SELECT COUNT(*) FROM parking WHERE status = 'Đã lấy'").fetchone()[0]
        revenue = conn.execute("SELECT COALESCE(SUM(fee), 0) FROM parking WHERE status = 'Đã lấy'").fetchone()[0]
        daily = pd.read_sql_query("""
            SELECT substr(checkout_time, 1, 10) AS 'Ngày',
                   COUNT(*) AS 'Số lượt lấy xe',
                   SUM(fee) AS 'Doanh thu (VND)'
            FROM parking WHERE status = 'Đã lấy'
            GROUP BY substr(checkout_time, 1, 10) ORDER BY 'Ngày' DESC
        """, conn)
    a, b, c, d = st.columns(4)
    a.metric("Tổng lượt gửi", f"{total:,}")
    b.metric("Xe đang gửi", f"{active:,}")
    c.metric("Đã lấy xe", f"{completed:,}")
    d.metric("Tổng thu", f"{revenue:,} VND")
    st.markdown("**Thống kê theo ngày**")
    st.dataframe(daily, use_container_width=True, hide_index=True)

def main():
    init_db()
    if not st.session_state.get("authenticated", False):
        login_screen()
        return

    with st.sidebar:
        st.title("🅿️ Bãi xe CLB")
        st.caption("Xin chào, Quản trị viên")
        page = st.radio("Chức năng", ["Tổng quan", "Nhận xe", "Lấy xe", "Tìm kiếm & lịch sử", "Thống kê", "Quản lý thẻ"])
        st.divider()
        st.caption(f"Phí cố định: {FEE:,} VND/lượt")
        if st.button("Đăng xuất", use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()

    st.title("Hệ thống quản lý gửi xe")
    st.caption("Quản lý lượt gửi bằng thẻ từ • Dữ liệu lưu trong SQLite")
    if page == "Tổng quan":
        with connect() as conn:
            active = pd.read_sql_query("""
                SELECT plate AS 'Biển số', card_uid AS 'UID thẻ', checkin_time AS 'Thời gian nhận'
                FROM parking WHERE status = 'Đang gửi' ORDER BY id DESC
            """, conn)
            total = conn.execute("SELECT COUNT(*) FROM parking").fetchone()[0]
            count_active = len(active)
        x, y = st.columns(2)
        x.metric("Tổng lượt đã ghi nhận", total)
        y.metric("Xe hiện đang trong bãi", count_active)
        st.subheader("Danh sách xe đang gửi")
        st.dataframe(active, use_container_width=True, hide_index=True)
        st.info("Quẹt thẻ RFID/NFC tại ô UID. Với đầu đọc USB giả lập bàn phím, con trỏ đặt trong ô nhập sẽ nhận mã thẻ tự động.")
    elif page == "Nhận xe":
        receive_vehicle()
    elif page == "Lấy xe":
        checkout_vehicle()
    elif page == "Tìm kiếm & lịch sử":
        search_and_history()
    elif page == "Thống kê":
        statistics()
    elif page == "Quản lý thẻ":
        member_management()

if __name__ == "__main__":
    main()
