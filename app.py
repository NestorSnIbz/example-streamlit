import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Título
st.title("Simple Sales Dashboard")

# Datos
data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Sales": [100, 150, 200, 250]
})

# Mostrar tabla
st.subheader("Sales Data")
st.write(data)

# Selección de meses
st.subheader("Filter Data")
selected_months = st.multiselect(
    "Select months",
    options=data["Month"],
    default=data["Month"]
)

# Filtrar datos
filtered_data = data[data["Month"].isin(selected_months)]

# Mostrar datos filtrados
st.write(filtered_data)

# Gráfico
st.subheader("Sales Trend")
fig, ax = plt.subplots()
ax.plot(filtered_data["Month"], filtered_data["Sales"], marker='o')
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.set_title("Sales Over Time")

st.pyplot(fig)