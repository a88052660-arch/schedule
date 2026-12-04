import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="호기별 공정 스케줄러", layout="wide")

# 같은 폴더에 있는 첫 번째 .html 파일을 자동으로 찾아서 보여줍니다.
folder = Path(__file__).parent
files = sorted(folder.glob("*.html"))

if not files:
    st.error("같은 폴더에 .html 파일이 없습니다. GitHub에 HTML 파일을 올려주세요.")
else:
    html = files[0].read_text(encoding="utf-8")
    components.html(html, height=1400, scrolling=True)
