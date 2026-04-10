# 🎯 Streamlit Projects Repository

이 저장소(Repository)는 파이썬(Python)과 **Streamlit**을 사용하여 만든 두 개의 웹 어플리케이션 프로젝트를 포함하고 있습니다.

---

## 📁 프로젝트 구조

### 1. 🎯 직관적인 할 일 관리 앱 (ToDoApp) 
*위치: 현재 폴더 (루트 디렉토리)*

파이썬과 Streamlit만으로 구현된 빠르고 깔끔한 할 일 관리 애플리케이션 데모입니다. 
Streamlit의 세션 상태(Session State)를 활용하여 메인 메모리에 데이터를 저장하며, 직관적이고 시원한 UI를 제공합니다.

**✨ 주요 기능:**
- 새로운 할 일 추가
- 할 일 완료/미완료 상태 변경 (체크박스)
- 필터링 기능 (전체 항목 보기, 완료된 항목만, 미완료 항목만)

**🚀 실행 방법:**
```powershell
# 1. 라이브러리 설치
pip install -r requirements.txt

# 2. 실행
streamlit run app.py
```

---

### 2. 🃏 카드 게임 (Card Game)
*위치: `card_game` 폴더*

Streamlit 기반으로 구현된 초보자 친화적인 카드 게임 프로젝트입니다. 웹 브라우저에서 바로 플레이하며 게임 로직과 상태 관리를 경험해 볼 수 있습니다.

**🚀 실행 방법:**
```powershell
# 1. 카드 게임 폴더로 이동
cd card_game

# 2. 라이브러리 설치
pip install -r requirements.txt

# 3. 실행
streamlit run app.py
```

---

## 🛠 사용된 주요 기술
- **Language:** Python 3.x
- **Framework:** Streamlit
