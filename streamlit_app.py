"""古文文法テスト（Streamlit 版）。2026-12-15 に公開を終え、終了のお知らせだけを出す。
前の版は、この変更の1つ前のコミットにある。公開を戻すときは、この変更を git revert する。"""
import streamlit as st

st.set_page_config(page_title="古文文法テスト", page_icon="📜")
st.markdown(
    '<h1 style="color:#1F3A5F;background:#FFFFFF;font-size:26px;">古文文法テスト</h1>'
    '<p style="border-left:4px solid #1F3A5F;background:#F7F9FB;color:#333333;padding:12px 16px;">'
    "古文文法テストの公開は、いったん終えました。<br>ご利用ありがとうございました。</p>",
    unsafe_allow_html=True,
)
