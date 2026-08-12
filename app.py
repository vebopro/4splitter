import streamlit as st
from PIL import Image
import io

st.title("画像を縦に4分割するアプリ")

# 1. 画像アップロード機能
uploaded_file = st.file_uploader("画像をアップロードしてください", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="元の画像", use_container_width=True)

    width, height = image.size
    
    # 2. 画像の幅を4等分する
    split_width = width // 4

    st.subheader("分割結果")
    cols = st.columns(4)

    # 3. 4つの画像に切り抜いて表示＆ダウンロード
    for i in range(4):
        left = i * split_width
        upper = 0
        # 最後の4枚目は画像の右端までを確実に含める
        right = (i + 1) * split_width if i < 3 else width
        lower = height

        # 画像のクロップ（切り抜き）
        cropped = image.crop((left, upper, right, lower))

        # ダウンロード用のバイトデータに変換
        buf = io.BytesIO()
        cropped.save(buf, format="PNG")
        byte_im = buf.getvalue()

        # Streamlitの列ごとに表示
        with cols[i]:
            st.image(cropped, use_container_width=True)
            st.download_button(
                label=f"DL {i+1}",
                data=byte_im,
                file_name=f"split_{i+1}.png",
                mime="image/png"
            )