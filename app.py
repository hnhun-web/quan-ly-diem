import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

du_lieu = {
    "Ho_ten": ["Nguyễn Minh Anh", "Nguyễn Gia Bảo", "Lê Minh Thư", "Phạm Quốc Dũng",
               "Phan Thị Ngọc Hương", "Vũ Ngọc Linh", "Đặng Minh Quan", "Bùi Thảo Nhi",
               "Đỗ Văn Nam", "Ngô Phương Uyên"],
    "Chuyen_can": [10.0, 9.0, 10.0, 8.0, 9.5, 10.0, 7.5, 9.0, 8.5, 10.0],
    "Giua_ky":    [8.5, 7.0, 9.0, 6.5, 8.0, 7.5, 5.5, 8.5, 6.0, 9.5],
    "Cuoi_ky":    [9.0, 7.5, 8.5, 7.0, 8.0, 8.5, 6.0, 9.5, 6.5, 9.0],}
df = pd.DataFrame(du_lieu)
df.index = range(1, len(df) + 1)
HO_TEN_NGUOI_TAO = "Nguyễn Lê Hồng Nhung"
MSSV = "082308012259"
df["Tong_ket"] = (0.2 * df["Chuyen_can"]
                  + 0.3 * df["Giua_ky"]
                  + 0.5 * df["Cuoi_ky"]).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
           "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}

st.subheader("Bảng điểm")
dinh_dang = {"Chuyên cần": "{:.1f}", "Giữa kỳ": "{:.1f}",
             "Cuối kỳ": "{:.1f}", "Tổng kết": "{:.2f}"}
st.table(df.rename(columns=ten_cot).style.format(dinh_dang))

st.subheader("Thống kê")
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
cot1, cot2 = st.columns(2)
cot1.metric("Điểm trung bình của lớp", f"{df['Tong_ket'].mean():.2f}")
cot2.metric("Số sinh viên đạt", f"{(df['Tong_ket'] >= 5).sum()}/{len(df)}")
st.success(f"Cao nhất: {cao_nhat['Ho_ten']} ({cao_nhat['Tong_ket']:.2f})")
st.warning(f"Thấp nhất: {thap_nhat['Ho_ten']} ({thap_nhat['Tong_ket']:.2f})")

st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"**Chuyên cần:** {sv['Chuyen_can']:.1f}")
st.write(f"**Giữa kỳ:** {sv['Giua_ky']:.1f}")
st.write(f"**Cuối kỳ:** {sv['Cuoi_ky']:.1f}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 5))
cot = ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.bar_label(cot, fmt="%.2f", padding=3)
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
fig.tight_layout()
st.pyplot(fig)

st.divider()
st.caption(f"Người tạo: NGUYEN_LE_HONG_NHUNG - MSSV: 082308012259")
