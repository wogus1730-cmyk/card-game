import streamlit as st

# ---------------------------------------------
# 페이지 기본 설정 (깔끔하고 시원한 UI)
# ---------------------------------------------
st.set_page_config(page_title="직관적인 할 일 관리", page_icon="🎯", layout="centered")

# 데이터 저장소 (세션 상태 초기화)
if 'todos' not in st.session_state:
    st.session_state.todos = [
        {"task": "Streamlit 화면 구성 원리 이해하기", "completed": True},
        {"task": "나만의 첫 번째 웹 어플리케이션 완성하기", "completed": False}
    ]

# ---------------------------------------------
# 메인 헤더 (발표용 데모로 깔끔하게 정리)
# ---------------------------------------------
st.title("🎯 직관적인 할 일 관리 앱")
st.markdown("오직 **파이썬**과 **Streamlit**만으로 구현된 빠르고 깔끔한 핵심 기능 데모입니다.")
st.divider()

# ---------------------------------------------
# 1. 할 일 추가 영역 (박스로 시각적 분리)
# ---------------------------------------------
st.subheader("📌 새로운 할 일 추가")
# 입력 영역을 박스로 감싸서 명확히 분리합니다 (border=True)
with st.container(border=True):
    with st.form("add_todo_form", clear_on_submit=True):
        new_task = st.text_input("어떤 일을 완료해야 하나요?", placeholder="예: 오늘 배운 파이썬 복습하기")
        
        # 버튼이 박스의 너비를 꽉 채우게 하여 모던한 느낌을 줍니다.
        submit_btn = st.form_submit_button("➕ 목록에 새롭게 추가하기", use_container_width=True)
        
        if submit_btn and new_task:
            st.session_state.todos.append({"task": new_task, "completed": False})
            st.success(f"성공적으로 메모장에 추가되었습니다: **{new_task}**")
            st.rerun()

st.write("") # 부드러운 여백

# ---------------------------------------------
# 2. 목록 필터링 옵션 지정
# ---------------------------------------------
st.subheader("📋 내 할 일 목록")
# 필터 옵션도 별도의 박스 안에 배치하여 단정한 느낌을 유지합니다.
with st.container(border=True):
    filter_option = st.radio(
        "필터를 선택해 원하는 항목만 확인하세요:", 
        ("전체 항목 보기", "✅ 완료된 항목만", "🏃 미완료 항목만"), 
        horizontal=True
    )

st.write("") # 부드러운 여백

# ---------------------------------------------
# 3. 데이터 표시 및 완료 상태 변경 영역
# ---------------------------------------------
if not st.session_state.todos:
    st.info("현재 저장된 할 일이 하나도 없습니다. 윗쪽에서 첫 할 일을 추가해 보세요!")
else:
    # 아이템들을 시각적으로 묶어주기 위해 박스 사용
    with st.container(border=True):
        for index, todo in enumerate(st.session_state.todos):
            
            # 필터 조건에 따른 건너뛰기
            if filter_option == "✅ 완료된 항목만" and not todo["completed"]:
                continue
            if filter_option == "🏃 미완료 항목만" and todo["completed"]:
                continue
                
            # 완료된 항목의 라벨을 시각적으로 분명하게 변경 (취소선과 흐린 글씨 적용)
            # 체크박스의 글씨에 Markdown 문법을 적용할 수 있습니다!
            if todo["completed"]:
                label = f"~~{todo['task']}~~ ✅"
            else:
                label = f"**{todo['task']}**"
                
            # 체크박스 표시 및 사용자의 클릭 받기
            is_checked = st.checkbox(label, value=todo["completed"], key=f"todo_checkbox_{index}")
            
            # 사용자가 체크박스를 눌러서 완료/미완료 상태가 바뀐 경우
            if is_checked != todo["completed"]:
                st.session_state.todos[index]["completed"] = is_checked
                st.rerun()

st.divider()
st.caption("💡 Streamlit의 `st.container(border=True)` 기능과 마크다운(Markdown)을 쓰면 초보자도 단정하고 전문적인 느낌의 UI를 만들 수 있습니다.")
