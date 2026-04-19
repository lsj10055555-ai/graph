import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# Matplotlib 한글 폰트 설정 함수
def set_korean_font():
    plt.rcParams['font.family'] = 'Malgun Gothic'
    plt.rcParams['axes.unicode_minus'] = False


# 1. 파일 업로드 함수
def upload_csv():
    file = st.file_uploader("CSV 파일을 업로드하세요", type=['csv'])
    return file


# 2. 데이터 미리보기 함수
def display_preview(df):
    st.subheader("데이터 확인")
    st.write(df.head())


# 3. 항목 및 옵션 선택 함수
def select_options(columns):
    st.subheader("비교 항목 선택")
    col1, col2 = st.columns(2)

    with col1:
        x_axis = st.selectbox("x축 (설명변수) 선택", columns)
    with col2:
        y_axis = st.selectbox("y축 (반웅변수) 선택", columns)

    color_cat = st.selectbox("색상으로 구분할 범주 컬럼 (선택사항)", ["없음"] + list(columns))
    show_trend = st.checkbox("추세선(회귀선) 표시")

    return x_axis, y_axis, color_cat, show_trend


# 4. 산점도 시각화 함수
def draw_scatter_plot(df, x, y, hue_col, trend):
    st.subheader("그래프 시각화")
    set_korean_font()

    fig, ax = plt.subplots(figsize=(10, 6))

    # 범주 선택 여부에 따른 산점도 그리기
    hue_param = None if hue_col == "없음" else hue_col
    sns.scatterplot(data=df, x=x, y=y, hue=hue_param, ax=ax, s=100)

    # 추세선 표시 기능 (체크박스 활성화 시)
    if trend:
        # 결측치 제거 후 선형 회귀 계수 계산
        valid_data = df[[x, y]].dropna()
        z = np.polyfit(valid_data[x], valid_data[y], 1)
        p = np.poly1d(z)
        ax.plot(valid_data[x], p(valid_data[x]), "r--", alpha=0.8, label="추세선")
        ax.legend()

    ax.set_title(f"{x}와 {y}의 관계 분석")
    st.pyplot(fig)


# 메인 실행 로직
def main():
    st.title("산점도 활용하기 프로그램")

    # 파일 업로드
    uploaded_file = upload_csv()

    if uploaded_file is not None:
        # 데이터 로드
        df = pd.read_csv(uploaded_file)

        # 데이터 미리보기
        display_preview(df)

        # 항목 선택
        x_val, y_val, color_val, trend_val = select_options(df.columns)

        # 그래프 생성 버튼
        if st.button("그래프 생성"):
            # 수치형 데이터인지 확인 후 시각화
            if pd.api.types.is_numeric_dtype(df[x_val]) and pd.api.types.is_numeric_dtype(df[y_val]):
                draw_scatter_plot(df, x_val, y_val, color_val, trend_val)
            else:
                st.error("x축과 y축은 수치형 데이터여야 합니다.")


if __name__ == "__main__":
    main()