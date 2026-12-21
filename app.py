import pandas as pd
import streamlit as st

# Tao du lieu 10 sinh vien
data = {
    "Ho va ten": [
        "Nguyen Ha Anh",
        "Tran Hai My",
        "Le Minh Chau",
        "Pham Hoang Ngoc Dung",
        "Pham Cong Bang",
        "Nguyen Thi Thu Ha",
        "Tran Minh Khoa",
        "Le Ngoc Lan",
        "Pham Tran Quoc Minh",
        "Phan Thi Bang Bang"
    ],
    "Chuyen can": [8, 9, 7, 10, 8, 9, 6, 8, 7, 10],
    "Giua ky": [7, 8, 8, 9, 7, 8, 6, 9, 8, 9],
    "Cuoi ky": [8, 9, 9, 8, 8, 9, 7, 8, 9, 10]
}

# Tao DataFrame
df = pd.DataFrame(data)

# Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen can"]
    + 0.3 * df["Giua ky"]
    + 0.5 * df["Cuoi ky"]
)

# Tao giao dien Web App
st.title("QUAN LY DIEM SINH VIEN")

st.subheader("Bang diem 10 sinh vien")

# Hien thi bang du lieu
st.dataframe(df, use_container_width=True)

# Thong ke diem
st.subheader("Thong ke diem tong ket")

st.write("Diem trung binh:", round(df["Tong_ket"].mean(), 2))
st.write("Diem cao nhat:", df["Tong_ket"].max())
st.write("Diem thap nhat:", df["Tong_ket"].min())
