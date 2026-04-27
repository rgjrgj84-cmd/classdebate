import streamlit as st
import pandas as pd

# 1. 앱 페이지 설정
st.set_page_config(page_title="6학년 우리반 토론 주제 선정", layout="centered")

# 2. 토론 주제 리스트
topics = [
    "돈은 투자해야 한다.", "남과 북은 통일해야 할까?", "피시방은 학생들이 사용하기 좋을까?",
    "인공지능은 계속 개발해야 한다.", "한국에서도 총기소지를 해야한다", "불량 식품은 금지해야한다.",
    "노인연령 나이는 늘려야할까?", "사형제를 다시 시작해야 한다.", "어린이 보호구역 사고시 강력 처벌해야한다.",
    "야자를 해야할까?", "청소년 담배 처벌 강화를 해야한다.", "키오스크는 있어야한다.",
    "펫샵을 없에야 한다.", "도박인 인형뽑기는 없어야 한다.", "주식은 지금부터 시작하는 것이 좋다.",
    "무단횡단 처벌 강화해야할까?", "학교에서 매년 현장 체험학습을 해야한다.", "학교에 자전거를 타고와도 될까?",
    "노키즈존이 있어야 할까?", "인공지는은 필요하다.", "외계인은 있는가?", "동물원은 있어야한다.",
    "초,중은 픽시 자전거를 타야할까?", "학교에서 휴대폰을 사용해도 될까?", "미국이 더 나쁜가 이란이 더 나쁜가?",
    "이 나이때 욕을 안하면 순수하다는 말이 맞을까?", "교실내 cctv를 설치해야 한다", 
    "학교 폭력 기록을 영구 보존해야 한다", "촉법소년 연령을 하향해야 한다", 
    "미성년자 성형 수술을 제한해야 한다", "사형제를 폐지해야 한다"
]

# 3. 전체 학생 투표 결과 저장 (서버가 켜져 있는 동안 유지)
if 'vote_data' not in st.session_state:
    st.session_state.vote_data = {topic: 0 for topic in topics}

st.title("📝 우리반 토론 주제 정하기")
st.write("가장 토론하고 싶은 주제를 **최대 5개**까지 골라주세요!")

# 4. 투표 로직
with st.form("vote_form"):
    selected = st.multiselect(
        "주제를 선택하세요", 
        topics, 
        max_selections=5,
        help="최대 5개까지 선택 가능합니다."
    )
    submit = st.form_submit_button("투표 제출하기")

    if submit:
        if not selected:
            st.warning("최소 한 개의 주제는 선택해야 합니다.")
        else:
            # 실시간 집계 반영
            for t in selected:
                st.session_state.vote_data[t] += 1
            st.success(f"{len(selected)}개의 주제에 투표를 완료했습니다!")

st.divider()

# 5. 실시간 Top 10 결과 보기
st.header("📊 실시간 인기 주제 Top 10")

# 데이터를 데이터프레임으로 변환 후 정렬
df = pd.DataFrame(
    list(st.session_state.vote_data.items()), 
    columns=['주제', '득표수']
).sort_values(by='득표수', ascending=False)

# 득표가 있는 것만 Top 10 추출
top_10 = df[df['득표수'] > 0].head(10)

if not top_10.empty:
    # 차트 시각화
    st.bar_chart(top_10.set_index('주제'))
    
    # 순위 표 출력
    for i, (idx, row) in enumerate(top_10.iterrows()):
        st.write(f"**{i+1}위**: {row['주제']} ({int(row['득표수'])}표)")
else:
    st.info("아직 투표 결과가 없습니다. 첫 투표를 기다리고 있어요!")

# 관리자용 리셋 버튼 (선택 사항)
if st.sidebar.button("결과 초기화"):
    st.session_state.vote_data = {topic: 0 for topic in topics}
    st.rerun()