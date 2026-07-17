import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Advanced Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Advanced Calculator")
st.write("Perform different mathematical operations easily.")

st.divider()

operation = st.selectbox(
    "Choose Operation",
    [
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Modulus (%)",
        "Power (xʸ)",
        "Floor Division (//)",
        "Square Root (√)",
        "Percentage",
        "Absolute Value"
    ]
)

# Operations requiring two numbers
if operation not in ["Square Root (√)", "Absolute Value"]:

    col1, col2 = st.columns(2)

    with col1:
        num1 = st.number_input("Enter First Number", value=0.0)

    with col2:
        num2 = st.number_input("Enter Second Number", value=0.0)

else:
    num1 = st.number_input("Enter Number", value=0.0)

if st.button("Calculate", use_container_width=True):

    try:

        if operation == "Addition (+)":
            result = num1 + num2

        elif operation == "Subtraction (-)":
            result = num1 - num2

        elif operation == "Multiplication (×)":
            result = num1 * num2

        elif operation == "Division (÷)":
            if num2 == 0:
                st.error("Cannot divide by zero.")
                st.stop()
            result = num1 / num2

        elif operation == "Modulus (%)":
            if num2 == 0:
                st.error("Cannot perform modulus with zero.")
                st.stop()
            result = num1 % num2

        elif operation == "Power (xʸ)":
            result = num1 ** num2

        elif operation == "Floor Division (//)":
            if num2 == 0:
                st.error("Cannot divide by zero.")
                st.stop()
            result = num1 // num2

        elif operation == "Square Root (√)":
            if num1 < 0:
                st.error("Square root of a negative number is not possible.")
                st.stop()
            result = math.sqrt(num1)

        elif operation == "Percentage":
            if num2 == 0:
                st.error("Total value cannot be zero.")
                st.stop()
            result = (num1 / num2) * 100

        elif operation == "Absolute Value":
            result = abs(num1)

        st.success("Calculation Successful ✅")
        st.metric("Result", result)

    except Exception as e:
        st.error(f"Error: {e}")

st.divider()
st.info("💡 Tip: Try different operations from the dropdown menu.")
st.caption("Made with ❤️ using Streamlit")