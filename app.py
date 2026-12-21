import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# ==================== DỮ LIỆU ====================
data = {
    "Họ và tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Hoàng Cường", "Phạm Thị Dung",
        "Hoàng Văn Em", "Nguyễn Thị Phương", "Trần Văn Giang", "Lê Thị Hồng",
        "Phạm Văn Khánh", "Nguyễn Thị Lan"
    ],
    "Chuyên cần": [8.5, 9.0, 7.5, 8.0, 9.0, 7.0, 8.0, 9.0, 6.5, 8.5],
    "Giữa kỳ": [7.0, 8.5, 6.5, 7.5, 8.0, 6.0, 7.0, 8.5, 5.5, 7.5],
    "Cuối kỳ": [8.0, 9.0, 7.0, 8.5, 9.0, 6.5, 7.5, 8.0, 6.0, 8.0]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] +
    0.3 * df["Giữa kỳ"] +
    0.5 * df["Cuối kỳ"]
).round(1)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
# Đặt số thứ tự từ 1 đến 10
df.index = range(1, len(df) + 1)
df.index.name = 'STT'
# ==================== GIAO DIỆN WEB APP ====================
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.markdown("---")

# 1. Bảng điểm
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)
st.markdown("---")

# 2. Thống kê
st.subheader("📈 Thống kê")
tb_lop = df["Tổng kết"].mean()
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
dat_diem = df[df["Tổng kết"] >= 5.0].shape[0]

st.info(f"""
- **Điểm trung bình của lớp:** {tb_lop:.1f}
- **Sinh viên cao nhất:** {cao_nhat['Họ và tên']} — {cao_nhat['Tổng kết']} điểm
- **Sinh viên thấp nhất:** {thap_nhat['Họ và tên']} — {thap_nhat['Tổng kết']} điểm
- **Số sinh viên đạt (≥5.0):** {dat_diem}/10 sinh viên
""")
st.markdown("---")

# 3. Chọn sinh viên xem chi tiết
st.subheader("🔍 Xem chi tiết sinh viên")
chon_sv = st.selectbox("Chọn một sinh viên:", df["Họ và tên"].tolist())
sv = df[df["Họ và tên"] == chon_sv].iloc[0]

st.success(f"""
✅ **{sv['Họ và tên']}**
- Điểm chuyên cần: {sv['Chuyên cần']}
- Điểm giữa kỳ: {sv['Giữa kỳ']}
- Điểm cuối kỳ: {sv['Cuối kỳ']}
- Điểm tổng kết: {sv['Tổng kết']}
- Xếp loại: {sv['Xếp loại']}
""")
st.markdown("---")

# 4. Biểu đồ
st.subheader("📊 Biểu đồ điểm tổng kết 10 sinh viên")

fig, ax = plt.subplots(figsize=(10, 6))
ten = [ten.split()[-1] for ten in df["Họ và tên"]]
ax.barh(ten, df["Tổng kết"], color='skyblue')
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.6)

# Thêm giá trị
for i, diem in enumerate(df["Tổng kết"]):
    ax.text(diem + 0.1, i, str(diem), va='center')

st.pyplot(fig)
st.markdown("---")

# 5. Thông tin người tạo
st.markdown("<small><b>Người tạo:</b> Phan Thị Băng Băng &nbsp;&nbsp;|&nbsp;&nbsp;<b>MSSV:</b> 082308010664</small>", unsafe_allow_html=True)
