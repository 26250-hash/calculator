import streamlit as st
import math

# 페이지 설정
st.set_page_config(
    page_title="Advanced Calculator",
    page_icon="🧮",
    layout="centered"
)

# 제목
st.title("🧮 Advanced Calculator Web App")
st.write("사칙연산, 모듈러, 지수, 로그 연산을 수행할 수 있습니다.")

# 연산 선택
operation = st.selectbox(
    "연산을 선택하세요:",
    (
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Modulus (%)",
        "Exponentiation (x^y)",
        "Logarithm (logₐx)"
    )
)

# 입력값 받기
num1 = st.number_input("첫 번째 숫자를 입력하세요:", value=0.0)

# 로그 연산의 경우 밑(base)을 따로 입력
if operation == "Logarithm (logₐx)":
    base = st.number_input("로그의 밑(base)을 입력하세요:", value=10.0, min_value=0.0001)
    num2 = None
else:
    num2 = st.number_input("두 번째 숫자를 입력하세요:", value=0.0)

# 계산 함수
def calculate(op, a, b=None, base=None):
    try:
        if op == "Addition (+)":
            return a + b
        elif op == "Subtraction (-)":
            return a - b
        elif op == "Multiplication (×)":
            return a * b
        elif op == "Division (÷)":
            if b == 0:
                return "Error: 0으로 나눌 수 없습니다."
            return a / b
        elif op == "Modulus (%)":
            if b == 0:
                return "Error: 0으로 나눌 수 없습니다."
            return a % b
        elif op == "Exponentiation (x^y)":
            return a ** b
        elif op == "Logarithm (logₐx)":
            if a <= 0:
                return "Error: 로그의 진수는 0보다 커야 합니다."
            if base <= 0 or base == 1:
                return "Error: 밑은 0보다 크고 1이 아니어야 합니다."
            return math.log(a, base)
    except Exception as e:
        return f"Error: {e}"

# 계산 버튼
if st.button("계산하기"):
    if operation == "Logarithm (logₐx)":
        result = calculate(operation, num1, base=base)
    else:
        result = calculate(operation, num1, num2)

    st.subheader("결과")
    st.success(result)
