import random
from fractions import Fraction

import streamlit as st

st.set_page_config(page_title="음식으로 이해하는 분수", page_icon="🍕")

EMOJI_OPTIONS = ["🍎", "🍕", "🍓", "🍌", "🍰", "🍇", "🍪", "🌽"]
EMPTY_ICON = "⬜"


def init_state():
    if "current_a" not in st.session_state:
        st.session_state.current_a = 4
        st.session_state.current_b = 2
        st.session_state.selected_emoji = EMOJI_OPTIONS[0]
        st.session_state.choices = []
        st.session_state.feedback = ""
        st.session_state.correct = False
        st.session_state.selected_option = None
        st.session_state.problem_number = 1
        build_choices()


def build_choices():
    a = st.session_state.current_a
    b = st.session_state.current_b
    choices = [n for n in range(1, a + 1) if n != b]
    random.shuffle(choices)
    st.session_state.choices = choices[:3] + [b]
    random.shuffle(st.session_state.choices)


def reset_state():
    st.session_state.clear()
    init_state()


def set_problem(a, b, emoji):
    st.session_state.current_a = a
    st.session_state.current_b = b
    st.session_state.selected_emoji = emoji
    st.session_state.feedback = ""
    st.session_state.correct = False
    st.session_state.selected_option = None
    build_choices()


def next_problem():
    a = random.randint(2, 10)
    b = random.randint(1, a)
    set_problem(a, b, st.session_state.selected_emoji)
    st.session_state.problem_number += 1


def make_food_row(count, total, emoji):
    filled = emoji * count
    empty = EMPTY_ICON * max(total - count, 0)
    return filled + empty


init_state()

st.title("음식으로 이해하는 분수")
st.write("초등학생도 쉽게 풀 수 있도록 그림으로 분수를 배워보아요.")
st.write("1) 분모와 분자를 고르고, 2) 음식 그림을 선택하고, 3) 알맞은 그림을 선택해 보세요.")

col1, col2 = st.columns([2, 1])
with col1:
    a = st.number_input("분모 A (1~10)", min_value=1, max_value=10, value=st.session_state.current_a, step=1)
    b = st.number_input(
        "분자 B (1~A)",
        min_value=1,
        max_value=a,
        value=min(st.session_state.current_b, a),
        step=1,
    )
    emoji = st.selectbox("사용할 그림을 선택하세요", EMOJI_OPTIONS, index=EMOJI_OPTIONS.index(st.session_state.selected_emoji))
    if st.button("문제 설정"):
        set_problem(a, b, emoji)

with col2:
    if st.button("초기화"):
        reset_state()

st.markdown("---")

st.header(f"문제 {st.session_state.problem_number}")
st.markdown("#### 그림으로 보는 분수")
st.write(make_food_row(st.session_state.current_b, st.session_state.current_a, st.session_state.selected_emoji))

fraction_text = f"{st.session_state.current_b}/{st.session_state.current_a}"
st.markdown(f"**{fraction_text} = ?**")

option_labels = []
for n in st.session_state.choices:
    label = make_food_row(n, st.session_state.current_a, st.session_state.selected_emoji)
    option_labels.append((label, n))

selected = st.radio(
    "정답이라고 생각하는 그림을 골라주세요.",
    [label for label, _ in option_labels],
    index=0,
)
selected_value = next(value for label, value in option_labels if label == selected)

if st.button("정답 확인"):
    st.session_state.selected_option = selected_value
    if selected_value == st.session_state.current_b:
        st.session_state.feedback = "정답입니다! 잘했어요. 다음 문제로 넘어가요."
        st.session_state.correct = True
    else:
        st.session_state.feedback = "틀렸어요. 다시 살펴보고 다시 시도해보세요."
        st.session_state.correct = False

if st.session_state.feedback:
    if st.session_state.correct:
        st.success(st.session_state.feedback)
        if st.button("다음 문제"):
            next_problem()
    else:
        st.error(st.session_state.feedback)

st.markdown("---")
st.write("**사용 방법**")
st.write("- 분모 A와 분자 B를 1~10 사이에서 고릅니다.")
st.write("- 원하는 음식을 선택하면 그 그림으로 분수를 보여줍니다.")
st.write("- 아래에 나오는 여러 그림 중에서 B/A와 같은 그림을 골라보세요.")
