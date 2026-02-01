import streamlit as st
import yfinance as yf
import google.generativeai as genai
from datetime import datetime

# 1. API 설정 (Codespace Secrets에 저장된 API 키를 사용하세요)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. 데이터 수집 함수
def get_market_data():
    tickers = {
        "나스닥(기술주)": "^IXIC",
        "S&P 500(우량주)": "^GSPC",
        "10년물 국채(나라빚)": "^TNX"
    }
    data = {}
    for name, ticker in tickers.items():
        t = yf.Ticker(ticker)
        hist = t.history(period="2d")
        current_price = hist['Close'].iloc[-1]
        prev_price = hist['Close'].iloc[-2]
        change_pct = ((current_price - prev_price) / prev_price) * 100
        data[name] = {"price": current_price, "change": change_pct}
    return data

# 3. UI 구성
st.set_page_config(page_title="초간단 경제 칠판", layout="wide")
st.title("🎒 초등학생도 이해하는 오늘의 경제 칠판")

market_info = get_market_data()

# 지표 카드 배치
col1, col2, col3 = st.columns(3)
cols = [col1, col2, col3]

for i, (name, info) in enumerate(market_info.items()):
    with cols[i]:
        emoji = "📈" if info['change'] > 0 else "📉"
        st.metric(label=f"{emoji} {name}", 
                  value=f"{info['price']:,.2f}", 
                  delta=f"{info['change']:.2f}%")

# 4. AI 도슨트 섹션
st.divider()
st.subheader("🤖 AI 해설사의 한 줄 정리")

if st.button("AI 해설사에게 물어보기"):
    prompt = f"""
    현재 시장 지표는 다음과 같습니다:
    - 나스닥: {market_info['나스닥(기술주)']['change']:.2f}%
    - S&P 500: {market_info['S&P 500(우량주)']['change']:.2f}%
    - 국채 금리: {market_info['10년물 국채(나라빚)']['price']:.2f}%
    
    이 데이터를 바탕으로 초등학생이 이해할 수 있게 '오늘의 경제 날씨'와 '주의할 점'을 
    친근한 말투로 딱 3문장으로 요약해줘.
    """
    response = model.generate_content(prompt)
    st.info(response.text)
