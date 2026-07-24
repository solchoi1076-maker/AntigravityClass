import random
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="🎯 숫자 맞추기 웹 게임",
    page_icon="🎯",
    layout="centered"
)

# Custom CSS for modern design aesthetics
st.markdown("""
<style>
    .main-title {
        text-align: center;
        background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.6rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #A0AEC0;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    .welcome-card {
        background-color: rgba(78, 205, 196, 0.08);
        border: 1px solid rgba(78, 205, 196, 0.25);
        border-radius: 12px;
        padding: 1.2rem;
        margin-bottom: 1.5rem;
        line-height: 1.6;
    }
    .history-card {
        background-color: rgba(255, 255, 255, 0.03);
        border-radius: 8px;
        padding: 0.6rem 1rem;
        margin-bottom: 0.4rem;
        border-left: 4px solid #4ECDC4;
    }
</style>
""", unsafe_allow_html=True)

# State initialization
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []
    st.session_state.last_result = None

if "best_score" not in st.session_state:
    st.session_state.best_score = None


def reset_game():
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []
    st.session_state.last_result = None


def main():
    st.markdown('<h1 class="main-title">🎯 숫자 맞추기 웹 게임</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">1부터 100 사이의 숫자를 가장 적은 시도 횟수로 맞춰보세요!</p>', unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.header("⚙️ 게임 정보")
        st.markdown("""
        **💡 게임 규칙**
        - 1부터 100 사이의 임의의 정수가 지정됩니다.
        - 숫자를 입력하면 **UP** / **DOWN** 힌트가 제공됩니다.
        - **시도 횟수가 적을수록** 높은 점수입니다.
        """)
        
        st.divider()
        if st.session_state.best_score is not None:
            st.metric(label="🏆 최고 기록 (최소 시도)", value=f"{st.session_state.best_score}회")
        else:
            st.info("아직 성공 기록이 없습니다.")
            
        st.write("")
        if st.button("🔄 새 게임 시작", use_container_width=True):
            reset_game()
            st.rerun()

    # Welcome Card
    st.markdown("""
    <div class="welcome-card">
        👋 <b>환영합니다!</b> 컴퓨터가 생각한 1~100 사이의 숫자를 맞춰보세요.<br>
        낮은 시도 횟수로 정답을 맞히는 것이 목표입니다. 아래 입력창에 숫자를 입력해 보세요!
    </div>
    """, unsafe_allow_html=True)

    # Metrics layout
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="🔢 현재 시도 횟수", value=f"{st.session_state.attempts}회")
    with col2:
        best_display = f"{st.session_state.best_score}회" if st.session_state.best_score is not None else "-"
        st.metric(label="🏆 최고 기록", value=best_display)

    st.write("")

    if not st.session_state.game_over:
        # Input Form
        with st.form(key="guess_form", clear_on_submit=True):
            guess_input = st.number_input(
                "숫자를 입력하세요 (1 ~ 100)",
                min_value=1,
                max_value=100,
                step=1,
                value=50,
                key="input_val"
            )
            submit_button = st.form_submit_button("제출하기 🚀", use_container_width=True)

        if submit_button:
            st.session_state.attempts += 1
            guess = int(guess_input)
            
            if guess < st.session_state.secret_number:
                st.session_state.last_result = ("UP", f"📈 UP! {guess}보다 큰 숫자입니다.")
                st.session_state.history.insert(0, {"guess": guess, "result": "UP 📈", "attempt": st.session_state.attempts})
            elif guess > st.session_state.secret_number:
                st.session_state.last_result = ("DOWN", f"📉 DOWN! {guess}보다 작은 숫자입니다.")
                st.session_state.history.insert(0, {"guess": guess, "result": "DOWN 📉", "attempt": st.session_state.attempts})
            else:
                st.session_state.game_over = True
                st.session_state.last_result = ("CORRECT", f"🎉 정답입니다! 정답은 {st.session_state.secret_number}입니다.")
                st.session_state.history.insert(0, {"guess": guess, "result": "CORRECT 🎉", "attempt": st.session_state.attempts})
                
                # Update best score
                if st.session_state.best_score is None or st.session_state.attempts < st.session_state.best_score:
                    st.session_state.best_score = st.session_state.attempts
                
                st.balloons()
            st.rerun()

        # Display last result message
        if st.session_state.last_result:
            res_type, res_msg = st.session_state.last_result
            if res_type == "UP":
                st.warning(res_msg)
            elif res_type == "DOWN":
                st.info(res_msg)

    else:
        # Game Over View
        st.success(f"🎉 축하합니다! 정답({st.session_state.secret_number})을 맞히셨습니다!")
        st.subheader(f"🏆 기록: 총 {st.session_state.attempts}회 시도")
        
        st.write("---")
        st.subheader("🔄 게임이 종료되었습니다. 다시 시도하시겠습니까?")
        col_restart, col_exit = st.columns(2)
        with col_restart:
            if st.button("✨ 다시 도전하기", use_container_width=True, type="primary"):
                reset_game()
                st.rerun()
        with col_exit:
            if st.button("🚪 종료 안내", use_container_width=True):
                st.info("플레이해 주셔서 감사합니다! 게임을 끝내려면 웹 브라우저 탭을 닫으시면 됩니다. 👋")

    # History Section
    if st.session_state.history:
        st.write("---")
        st.subheader("📜 이번 판 시도 기록")
        for item in st.session_state.history:
            st.markdown(
                f'<div class="history-card"><b>#{item["attempt"]}차 시도</b>: 입력값 <b>{item["guess"]}</b>  ➡️  {item["result"]}</div>',
                unsafe_allow_html=True
            )


if __name__ == "__main__":
    main()
