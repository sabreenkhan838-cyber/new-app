import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator")
st.title("🔢 Scientific Calculator")

expression = st.text_input("Enter expression (e.g., sin(30), log(10), sqrt(16), 2**3 + 5)")

# Allowed functions & constants
allowed = {
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "asin": lambda x: math.degrees(math.asin(x)),
    "acos": lambda x: math.degrees(math.acos(x)),
    "atan": lambda x: math.degrees(math.atan(x)),
    "log": math.log10,
    "ln": math.log,
    "sqrt": math.sqrt,
    "pi": math.pi,
    "e": math.e,
    "abs": abs,
    "pow": pow
}

if st.button("Calculate"):
    try:
        result = eval(expression, {"__builtins__": None}, allowed)
        st.success(f"Result: {result}")
    except Exception as e:
        st.error(f"Error: {e}")

st.write("### Supported Functions:")
st.code("""
sin(x), cos(x), tan(x)
asin(x), acos(x), atan(x)
log(x), ln(x), sqrt(x)
pi, e, abs(), pow(a,b)
2**3, (5+2)/3, etc.
""")
