import streamlit as st

# 페이지 기본 설정
st.set_page_config(page_title="영화 티켓 요금 안내기", page_icon="🎬", layout="centered")

# 1. 프로젝트 제목
st.title("🎬 영화 티켓 요금 안내기")

# 2. 제목 아래 앱 설명 추가 (강의안 미션 필수 조건)
with st.expander("📌 프로그램 설명서 보기 (클릭해 보세요)"):
    st.markdown("""
    - **프로그램 소개**: 상영관 종류, 상영 시간대, 관객 연령대별 인원수를 선택하면 영화 관람 요금을 자동으로 계산해 주는 웹 앱입니다.
    - **요금 기준 안내**:
        - **상영관**: 일반(2D), 3D, IMAX
        - **시간대 할인**: 조조(-3,000원), 일반(기본가), 심야(-2,000원)
        - **연령 구분**: 성인(15,000원), 청소년(12,000원), 경로/우대(7,000원)
    """)

st.divider()

# 3. 사용자 입력 영역 (상영관 및 시간대)
st.subheader("1️⃣ 상영관 및 시간대 선택")
col1, col2 = st.columns(2)

with col1:
    theater_type = st.selectbox(
        "상영관 종류",
        ["일반 (2D)", "3D", "IMAX"]
    )

with col2:
    time_slot = st.radio(
        "상영 시간대",
        ["조조 (10시 이전)", "일반", "심야 (23시 이후)"]
    )

# 4. 인원수 선택
st.subheader("2️⃣ 관람 인원 선택")
c1, c2, c3 = st.columns(3)

with c1:
    adult_cnt = st.number_input("성인 (명)", min_value=0, max_value=20, value=1, step=1)
with c2:
    teen_cnt = st.number_input("청소년 (명)", min_value=0, max_value=20, value=0, step=1)
with c3:
    senior_cnt = st.number_input("경로/우대 (명)", min_value=0, max_value=20, value=0, step=1)

# 5. 요금 계산 로직
base_prices = {"성인": 15000, "청소년": 12000, "경로/우대": 7000}
theater_extra = {"일반 (2D)": 0, "3D": 3000, "IMAX": 5000}
time_discount = {"조조 (10시 이전)": -3000, "일반": 0, "심야 (23시 이후)": -2000}

total_people = adult_cnt + teen_cnt + senior_cnt

st.divider()

# 6. 결과 출력
st.subheader("3️⃣ 결제 예정 금액 안내")

if total_people == 0:
    st.warning("관람 인원을 1명 이상 선택해 주세요.")
else:
    extra = theater_extra[theater_type]
    discount = time_discount[time_slot]

    adult_unit = max(0, base_prices["성인"] + extra + discount)
    teen_unit = max(0, base_prices["청소년"] + extra + discount)
    senior_unit = max(0, base_prices["경로/우대"] + extra + discount)

    total_price = (
        adult_unit * adult_cnt
        + teen_unit * teen_cnt
        + senior_unit * senior_cnt
    )

    st.success(f"총 관람 인원: **{total_people}명** / 최종 결제 금액: **{total_price:,}원**")

    with st.container(border=True):
        st.write("**상세 요금 내역**")
        if adult_cnt > 0:
            st.write(f"- 성인 {adult_cnt}명: {adult_unit:,}원 × {adult_cnt} = **{adult_unit * adult_cnt:,}원**")
        if teen_cnt > 0:
            st.write(f"- 청소년 {teen_cnt}명: {teen_unit:,}원 × {teen_cnt} = **{teen_unit * teen_cnt:,}원**")
        if senior_cnt > 0:
            st.write(f"- 경로/우대 {senior_cnt}명: {senior_unit:,}원 × {senior_cnt} = **{senior_unit * senior_cnt:,}원**")
        st.caption(f"적용 옵션: {theater_type} (+{extra:,}원) / {time_slot} ({discount:+,}원)")