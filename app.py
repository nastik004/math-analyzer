import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x = sp.Symbol('x')

st.title("📊 Аналізатор математичних функцій")

st.write("Введіть функцію, наприклад: x**2 - 4*x + 3")

formula = st.text_input("Функція y =")

if st.button("Аналізувати"):

    try:
        expr = sp.sympify(formula)

        st.subheader("📌 Результати аналізу")

        derivative = sp.diff(expr, x)
        second_derivative = sp.diff(derivative, x)

        roots = sp.solve(expr, x)
        critical_points = sp.solve(derivative, x)
        inflection_points = sp.solve(second_derivative, x)

        st.write("**Функція:**", expr)
        st.write("**Корені:**", roots)
        st.write("**Похідна:**", derivative)
        st.write("**Критичні точки:**", critical_points)
        st.write("**Точки перегину:**", inflection_points)

        # ГРАФІК
        f = sp.lambdify(x, expr, "numpy")

        x_vals = np.linspace(-10, 10, 400)
        y_vals = f(x_vals)

        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals)
        ax.axhline(0)
        ax.axvline(0)
        ax.grid(True)

        st.pyplot(fig)

    except Exception as e:
        st.error(f"Помилка: {e}")