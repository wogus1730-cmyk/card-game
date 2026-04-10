import streamlit as st
from game_logic import initialize_game

def init_state():
    """게임 초기 상태를 설정합니다."""
    if 'game_started' not in st.session_state:
        # 사용자가 명시적으로 시작 버튼을 누르기 전 상태
        st.session_state.game_started = False

    if 'cards' not in st.session_state:
        # 카드를 섞어서 세션 상태에 저장합니다.
        st.session_state.cards = initialize_game()
        
    if 'is_memorizing' not in st.session_state:
        st.session_state.is_memorizing = False
        
    if 'flipped' not in st.session_state:
        # 시작 전에는 카드가 뒤집히지 않은 채로 생성
        st.session_state.flipped = [False] * 16
        
    if 'matched' not in st.session_state:
        # 이미 맞춰서 계속 보여줄 카드 인덱스를 저장합니다.
        st.session_state.matched = []
        
    if 'selected' not in st.session_state:
        # 현재 이번 턴에 선택된 카드의 인덱스를 저장합니다 (최대 2장).
        st.session_state.selected = []
        
    if 'game_over' not in st.session_state:
        # 모든 카드를 맞췄는지 여부를 저장합니다.
        st.session_state.game_over = False

def reset_game():
    """게임을 초기화하고 다시 시작 대기 상태로 만듭니다."""
    st.session_state.cards = initialize_game()
    st.session_state.game_started = False
    st.session_state.is_memorizing = False
    st.session_state.flipped = [False] * 16
    st.session_state.matched = []
    st.session_state.selected = []
    st.session_state.game_over = False

def start_game():
    """시작 버튼을 눌렀을 때 3초간 암기 모드를 설정합니다."""
    st.session_state.game_started = True
    st.session_state.is_memorizing = True
    st.session_state.flipped = [True] * 16
