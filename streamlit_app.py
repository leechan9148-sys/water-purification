import streamlit as st
import pandas as pd
import numpy as np

# 웹페이지 제목
st.title("🧪 폐소화약제 활용 스마트 수처리 시스템")
st.markdown("### 폐 ABC 분말소화약제 전환 소재를 이용한 오염물질 제거 효율 예측")

# 사이드바: 실험 변수 설정 [cite: 34]
st.sidebar.header("공정 변수 설정 (Input Parameters)")
ph_level = st.sidebar.slider("수중 pH 상태", 5.0, 11.0, 9.0)
mg_p_ratio = st.sidebar.slider("마그네슘 대 인 몰비 (Mg:P)", 0.5, 2.5, 1.2)
adsorbent_mass = st.sidebar.number_input("흡착제(바이오차/제올라이트) 투입량 (g/L)", 0.0, 10.0, 1.0)

# 계산 로직 (여기에 머신러닝 모델을 연결하거나 수식을 넣습니다) [cite: 34]
# 예시를 위한 단순 수식입니다.
removal_efficiency = (ph_level * 5) + (mg_p_ratio * 15) - (abs(9.0 - ph_level) * 10)
removal_efficiency = min(max(removal_efficiency, 0), 99.9)

# 결과 출력
st.subheader("📊 실시간 정화 효율 예측 결과")
col1, col2 = st.columns(2)
col1.metric("예상 인(P) 제거율", f"{removal_efficiency:.1f} %")
col2.metric("예상 질소(N) 제거율", f"{removal_efficiency * 0.85:.1f} %")

# 시각화 그래프
chart_data = pd.DataFrame({
    '오염원': ['인(P)', '질소(N)', '중금속(Cu/Ni)'],
    '제거 효율(%)': [removal_efficiency, removal_efficiency * 0.85, 75.0]
})
st.bar_chart(data=chart_data, x='오염원', y='제거 효율(%)')
