import streamlit as st
import time
from state import init_state, reset_game, start_game
from game_logic import handle_card_click

def main():
    # 페이지 기본 설정
    st.set_page_config(page_title="카드 맞추기 게임", page_icon="🃏", layout="centered")
    st.title("🃏 카드 뒤집기 기억력 게임")
    
    # 1. 상태 초기화 (session_state 설정)
    init_state()

    # 2. 게임 종료 처리
    if st.session_state.game_over:
        st.success("🎉 축하합니다! 모든 카드를 맞추셨습니다!")
        if st.button("다시 하기"):
            reset_game()
            st.rerun()
        # 게임이 종료되었으면 카드를 더 렌더링하지 않고 종료
        st.stop()

    # 안내 메시지 및 상단 버튼들
    col1, col2 = st.columns([3, 1])
    with col1:
        if not st.session_state.game_started:
            # 시작 전에는 시작 버튼 표시
            if st.button("▶️ 게임 시작", use_container_width=True, type="primary"):
                start_game()
                st.rerun()
        elif st.session_state.get('is_memorizing', False):
            st.info("👀 3초 동안 카드의 위치를 기억해 보세요!")
        else:
            st.write("같은 그림의 카드를 두 장씩 짝맞춰 보세요!")
    with col2:
        if st.button("🔄 게임 초기화", use_container_width=True):
            reset_game()
            st.rerun()

    # 3. 4x4 그리드 카드 렌더링
    cards = st.session_state.cards
    
    # 4개씩 4줄을 그립니다.
    for row in range(4):
        # 4개의 컬럼 생성
        cols = st.columns(4)
        for col in range(4):
            # 1차원 인덱스 계산 (0 ~ 15)
            index = row * 4 + col
            
            # 카드가 뒤집혀 있거나 맞춰진 상태면 앞면(이모지)을 보여줌
            if st.session_state.flipped[index] or index in st.session_state.matched:
                # disabled=True로 설정하여 더 이상 클릭할 수 없도록 방지
                cols[col].button(cards[index], key=f"card_{index}", disabled=True, use_container_width=True)
            else:
                # 게임 시작 전이거나 암기 중일 때는 클릭을 무효화(disabled)
                is_disabled = not st.session_state.game_started or st.session_state.get('is_memorizing', False)
                if cols[col].button("❓", key=f"card_{index}", disabled=is_disabled, use_container_width=True):
                    handle_card_click(index)
                    st.rerun()

    # 4. 두 장을 뒤집었는데 서로 다른 경우 처리 (화면에 두 장이 렌더링된 직후)
    if len(st.session_state.selected) == 2:
        idx1, idx2 = st.session_state.selected
        if cards[idx1] != cards[idx2]:
            # 안내 메시지 표시 (옵션)
            st.warning("앗, 다릅니다! 깜빡한 카드를 잘 기억해두세요.")
            # 1초 대기 후 다시 뒤집기 (뒷면으로)
            time.sleep(1)
            st.session_state.flipped[idx1] = False
            st.session_state.flipped[idx2] = False
            st.session_state.selected.clear()
            # 화면 갱신
            st.rerun()

    # 5. 암기 시간 처리 (화면 렌더링 후 대기)
    if st.session_state.get('is_memorizing', False):
        time.sleep(3)
        st.session_state.is_memorizing = False
        st.session_state.flipped = [False] * 16
        st.rerun()

if __name__ == "__main__":
    main()
