import streamlit as st
from src.crew_setup import run_crew

st.set_page_config(
    page_title="Система реагирования на инциденты кампуса",
    layout="wide"
)

st.title("Система реагирования на инциденты кампуса")
st.caption("Мультиагентная система анализа и координации устранения инцидентов на территории университета")

st.sidebar.header("Конфигурация агентов")

analyst_role = st.sidebar.text_input(
    "Роль аналитика",
    "Аналитик инцидентов кампуса"
)
analyst_goal = st.sidebar.text_input(
    "Цель аналитика",
    "Проанализировать описание инцидента и определить тип, срочность и ответственную службу"
)

coord_role = st.sidebar.text_input(
    "Роль координатора",
    "Координатор реагирования на инциденты"
)
coord_goal = st.sidebar.text_input(
    "Цель координатора",
    "Сформировать план реагирования и служебную заявку"
)

st.header("Ввод информации об инциденте")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader(
        "Загрузите фото инцидента",
        type=["jpg", "png", "jpeg"]
    )

    if uploaded_file:
        st.image(
            uploaded_file,
            caption="Загруженное изображение",
            use_container_width=True
        )

with col2:
    description = st.text_area(
        "Опишите, что произошло",
        height=220,
        placeholder="Например: В корпусе B, аудитория 215, разбито окно. На полу лежат осколки стекла, рядом проходят студенты."
    )

if st.button("Запустить анализ", use_container_width=True):
    if not description.strip():
        st.warning("Пожалуйста, введите описание инцидента.")
    else:
        with st.spinner("Анализируем инцидент..."):
            result = run_crew(description)

        st.divider()
        st.subheader("Результат анализа")

        st.markdown(result.raw)