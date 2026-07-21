import streamlit as st

# 1. Title and Text
st.title("My First Streamlit App")
st.write("Welcome! This is a simple interactive calculator.")

# 2. Input Widgets
num1 = st.number_input("Enter the first number:", value=0)
num2 = st.number_input("Enter the second number:", value=0)

# 3. Interactive Component (Selectbox)
operation = st.selectbox("Choose an operation:", ["Add", "Subtract", "Multiply", "Divide"])

# 4. Action Button & Logic
if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Subtract":
        result = num1 - num2
    elif operation == "Multiply":
        result = num1 * num2
    elif operation == "Divide":
        result = num1 / num2 if num2 != 0 else "Cannot divide by zero"
    
    # 5. Output Result
    st.success(f"The result is: {result}")
