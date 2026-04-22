import streamlit as st
import random

st.set_page_config(page_title="阅读障碍模拟器", layout="centered")
st.title("📝 阅读障碍模拟器")
st.write("输入一段文字，体验阅读障碍者的阅读感受")

def dyslexia_effect(text):
    words = text.split()
    result = []
    for word in words:
        if len(word) > 3:
            middle = list(word[1:-1])
            random.shuffle(middle)
            word = word[0] + "".join(middle) + word[-1]
        result.append(word)
    return " ".join(result)

user_text = st.text_area("请输入文字", height=200)

if st.button("生成效果"):
    if user_text.strip():
        result = dyslexia_effect(user_text)
        st.subheader("模拟效果：")
        st.success(result)
    else:
        st.warning("请先输入文字")
