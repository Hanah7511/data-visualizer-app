import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# --- Page setup ---
st.set_page_config(page_title="Smart Data Visualizer", layout="wide")
st.title("📊 Smart Data Visualization Software (Advanced)")
st.markdown("Upload a dataset and explore powerful dynamic charts in one click!")

# --- Sidebar Header ---
st.sidebar.header("⚙️ Settings")
st.sidebar.write("Made for Business Intelligence, Market Analysis & 🔬 Data Science")

# --- File upload ---
file = st.file_uploader("Upload your file (CSV, Excel, JSON, TXT)", type=['csv', 'xlsx', 'json', 'txt'])

# --- Load data ---
if file:
    try:
        # File info in sidebar
        file_details = {
            "📄 Filename": file.name,
            "📂 Type": file.type,
            "📏 Size (KB)": round(file.size / 1024, 2)
        }
        st.sidebar.subheader("📑 File Information")
        st.sidebar.json(file_details)

        # Read data based on extension
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith('.xlsx'):
            df = pd.read_excel(file)
        elif file.name.endswith('.json'):
            df = pd.read_json(file)
        elif file.name.endswith('.txt'):
            text = file.read().decode()
            df = pd.DataFrame({'text': text.splitlines()})
        else:
            st.error("Unsupported file format.")
            st.stop()

        # Data summary in sidebar
        st.sidebar.subheader("📊 Data Summary")
        st.sidebar.write(f"**Rows:** {df.shape[0]}")
        st.sidebar.write(f"**Columns:** {df.shape[1]}")
        st.sidebar.write("**Column Types:**")
        st.sidebar.write(df.dtypes.astype(str))

        # Preview
        st.subheader("👀 Data Preview")
        st.dataframe(df.head())

        numeric_cols = df.select_dtypes(include='number').columns.tolist()
        categorical_cols = df.select_dtypes(exclude='number').columns.tolist()
        all_cols = df.columns.tolist()

        if all_cols:
            st.subheader("📌 Select Chart Options")
            chart_type = st.selectbox("Chart Type", [
                "Scatter", "Line", "Bar", "Box", "Histogram", "Pie",
                "Area", "Heatmap", "Violin", "Correlation Matrix", "KDE"
            ])

            x_axis = st.selectbox("X-axis", all_cols, key="x_axis")
            y_axis = st.selectbox("Y-axis", numeric_cols, key="y_axis") if chart_type not in ["Pie", "Histogram", "Correlation Matrix", "KDE"] else None

            st.markdown("---")

            # Chart rendering
            st.subheader("📈 Chart Output")

            if chart_type == "Scatter":
                fig = px.scatter(df, x=x_axis, y=y_axis, color=categorical_cols[0] if categorical_cols else None)
                st.plotly_chart(fig)

            elif chart_type == "Line":
                fig = px.line(df, x=x_axis, y=y_axis, color=categorical_cols[0] if categorical_cols else None)
                st.plotly_chart(fig)

            elif chart_type == "Bar":
                fig = px.bar(df, x=x_axis, y=y_axis, color=categorical_cols[0] if categorical_cols else None)
                st.plotly_chart(fig)

            elif chart_type == "Box":
                fig = px.box(df, x=x_axis, y=y_axis, color=categorical_cols[0] if categorical_cols else None)
                st.plotly_chart(fig)

            elif chart_type == "Histogram":
                fig = px.histogram(df, x=x_axis)
                st.plotly_chart(fig)

            elif chart_type == "Pie":
                if df[x_axis].nunique() <= 20:
                    pie_data = df[x_axis].value_counts().reset_index()
                    pie_data.columns = [x_axis, 'count']
                    fig = px.pie(pie_data, names=x_axis, values='count', title=f"{x_axis} Distribution")
                    st.plotly_chart(fig)
                else:
                    st.warning("Too many unique values for pie chart.")

            elif chart_type == "Area":
                fig = px.area(df, x=x_axis, y=y_axis)
                st.plotly_chart(fig)

            elif chart_type == "Heatmap":
                corr = df[numeric_cols].corr()
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
                st.pyplot(fig)

            elif chart_type == "Violin":
                fig = px.violin(df, x=x_axis, y=y_axis, box=True, points="all")
                st.plotly_chart(fig)

            elif chart_type == "Correlation Matrix":
                st.subheader("📊 Correlation Matrix Table")
                corr = df[numeric_cols].corr()
                st.dataframe(corr)
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(corr, annot=True, cmap='viridis', ax=ax)
                st.pyplot(fig)

            elif chart_type == "KDE":
                fig, ax = plt.subplots()
                sns.kdeplot(data=df, x=x_axis, fill=True, ax=ax)
                st.pyplot(fig)

    except Exception as e:
        st.error(f"❌ Error: {e}")
else:
    st.info("📂 Upload a file from the sidebar to begin.")
