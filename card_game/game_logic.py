import random
import streamlit as st

def initialize_game():
    """8쌍의 카드(총 16장)를 생성하고 무작위로 섞어 반환합니다."""
    # 초보자가 이해하기 쉬운 이모지 카드로 구성합니다.
    card_types = ['🍎', '🍌', '🍇', '🍉', '🍓', '🍒', '🍑', '🍍']
    # 8종류를 각각 2장씩 만듭니다.
    deck = card_types * 2
    # 카드를 섞습니다.
    random.shuffle(deck)
    return deck

def handle_card_click(index):
    """
    카드를 클릭했을 때 호출되는 함수입니다.
    """
    # 이미 맞췄거나 이미 선택된(뒤집힌) 카드면 무시합니다.
    if index in st.session_state.matched or index in st.session_state.selected:
        return

    # 카드 두 장이 이미 선택되었다면 추가 클릭을 무시합니다. (대기 중 클릭 방지)
    if len(st.session_state.selected) >= 2:
        return

    # 카드를 선택 목록에 넣고 뒤집습니다.
    st.session_state.selected.append(index)
    st.session_state.flipped[index] = True

    # 두 장이 선택되었을 때 같으면 matched 처리합니다.
    # 다를 때의 처리는 화면에 한 번 보여주기 위해 app.py(UI)에서 time.sleep()과 함께 담당합니다.
    if len(st.session_state.selected) == 2:
        idx1, idx2 = st.session_state.selected
        if st.session_state.cards[idx1] == st.session_state.cards[idx2]:
            st.session_state.matched.extend([idx1, idx2])
            st.session_state.selected.clear()
            
            # 모든 카드를 다 맞췄으면 게임 종료 상태로 변경합니다. (총 16장)
            if len(st.session_state.matched) == 16:
                st.session_state.game_over = True
