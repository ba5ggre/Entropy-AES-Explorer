import streamlit as st
import math
from collections import Counter
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os
import pandas as pd
import altair as alt

st.set_page_config(page_title="Crypto Entropy Pro", layout="wide")

# --- HÀM XỬ LÝ TOÁN HỌC ---
def calculate_entropy(data):
    """Tính Shannon Entropy"""
    if not data: return 0
    counter = Counter(data)
    length = len(data)
    return -sum((count/length) * math.log2(count/length) for count in counter.values())

def get_frequency_df(data, label):
    """Tạo bảng tần suất"""
    if isinstance(data, str): data = [ord(c) for c in data]
    counter = Counter(data)
    df = pd.DataFrame.from_dict(counter, orient='index', columns=['Count']).reset_index()
    df.columns = ['Byte_Value', 'Count']
    df['Type'] = label
    return df

def aes_encrypt(plaintext, key):
    """Hàm mã hóa AES-CBC"""
    # Tạo IV cố định (chỉ để demo so sánh, thực tế nên random)
    iv = b'\x00' * 16 
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    # Padding
    pad_len = 16 - (len(plaintext) % 16)
    padded_input = plaintext.encode() + bytes([pad_len] * pad_len)
    return encryptor.update(padded_input) + encryptor.finalize()

def calculate_hamming_distance(bytes1, bytes2):
    """Tính khoảng cách Hamming (số bit khác nhau)"""
    # Chuyển bytes thành số nguyên lớn
    int1 = int.from_bytes(bytes1, 'big')
    int2 = int.from_bytes(bytes2, 'big')
    # XOR để tìm các bit khác nhau
    xor_result = int1 ^ int2
    # Đếm số bit 1
    return bin(xor_result).count('1')

def bytes_to_bits(data):
    """Chuyển bytes thành chuỗi 0101..."""
    return ''.join(f'{byte:08b}' for byte in data)

# --- GIAO DIỆN CHÍNH ---
st.title("🛡️ Advanced Crypto & Information Theory")
st.markdown("Công cụ phân tích Mật mã học dựa trên các chỉ số Lý thuyết thông tin.")

# Tạo Tab để phân chia chức năng
tab1, tab2 = st.tabs(["1. Phân tích Entropy (Cơ bản)", "2. Hiệu ứng Tuyết lở (Nâng cao)"])

# --- TAB 1: ENTROPY ---
with tab1:
    col_input, col_key = st.columns([3, 1])
    with col_input:
        user_input = st.text_input("Nhập văn bản gốc:", "Hello World! Bao dep trai.")
    with col_key:
        key_text = st.text_input("Khóa (16 ký tự):", "thisis16byteskey", type="password")
        key = key_text.encode().ljust(16)[:16]

    if user_input:
        ciphertext = aes_encrypt(user_input, key)
        ent_orig = calculate_entropy(user_input)
        ent_cipher = calculate_entropy(ciphertext)

        col1, col2 = st.columns(2)
        with col1:
            st.info("Văn bản gốc")
            st.code(user_input)
            st.metric("Shannon Entropy", f"{ent_orig:.4f} bits")
            st.altair_chart(alt.Chart(get_frequency_df(user_input, "Plain")).mark_bar().encode(x='Byte_Value', y='Count').properties(height=200), use_container_width=True)
        
        with col2:
            st.success("Bản mã (AES)")
            st.code(ciphertext.hex())
            st.metric("Shannon Entropy", f"{ent_cipher:.4f} bits")
            st.altair_chart(alt.Chart(get_frequency_df(ciphertext, "Cipher")).mark_bar(color='orange').encode(x='Byte_Value', y='Count').properties(height=200), use_container_width=True)

# --- TAB 2: AVALANCHE EFFECT (TÍNH NĂNG MỚI) ---
with tab2:
    st.header("🌨️ Hiệu ứng Tuyết lở & Khoảng cách Hamming")
    st.markdown("""
    **Lý thuyết:** Thay đổi nhỏ ở đầu vào (1 bit) phải dẫn đến thay đổi lớn ở đầu ra (~50% số bit).
    Chỉ số đo lường: **Hamming Distance**.
    """)
    
    c_in1, c_in2 = st.columns(2)
    with c_in1:
        txt1 = st.text_input("Chuỗi A:", "Hello World")
    with c_in2:
        txt2 = st.text_input("Chuỗi B (Thay đổi 1 chút):", "Hello World!") # Thêm dấu !
    
    if txt1 and txt2:
        # Mã hóa cả 2 chuỗi
        cipher1 = aes_encrypt(txt1, key)
        cipher2 = aes_encrypt(txt2, key)
        
        # Tính toán
        bits_total = len(cipher1) * 8
        hamming_dist = calculate_hamming_distance(cipher1, cipher2)
        percent_change = (hamming_dist / bits_total) * 100
        
        st.divider()
        
        # Hiển thị Bitstream (dạng 0101) để thấy sự khác biệt
        st.write("So sánh Bitstream (Chuỗi nhị phân):")
        
        # Tạo DataFrame so sánh bit
        bits1_str = bytes_to_bits(cipher1)
        bits2_str = bytes_to_bits(cipher2)
        
        # Chỉ hiển thị 64 bit đầu để không bị rối mắt
        st.text(f"Bits A: {bits1_str[:64]}...")
        st.text(f"Bits B: {bits2_str[:64]}...")
        
        # Kết quả phân tích
        m1, m2, m3 = st.columns(3)
        m1.metric("Tổng số bit", f"{bits_total} bits")
        m2.metric("Khoảng cách Hamming", f"{hamming_dist} bits", help="Số lượng bit khác nhau giữa 2 bản mã")
        m3.metric("Tỷ lệ thay đổi", f"{percent_change:.2f}%", help="Lý tưởng là xấp xỉ 50%")
        
        # Thanh tiến trình
        st.write("Độ thay đổi cấu trúc tin:")
        st.progress(int(percent_change))
        
        if 40 <= percent_change <= 60:
            st.success(f"✅ ĐẠT CHUẨN! Tỷ lệ {percent_change:.2f}% nằm trong vùng lý tưởng (Avalanche Effect).")
        else:
            st.warning(f"⚠️ CẢNH BÁO: Tỷ lệ thay đổi chưa đạt mức tối ưu.")