import streamlit as st
from dotenv import load_dotenv
from llm_client import generate_pseudocode

load_dotenv()

st.set_page_config(page_title="Edu2Pseudo", page_icon="🧠", layout="wide")

st.title("🧠 Edu2Pseudo")
st.caption("LLM-ассистент для преобразования учебных задач с естественного языка в псевдокод")

with st.sidebar:
    st.header("Параметры")
    task_type = st.selectbox(
        "Тип задачи",
        ["Автоматически определить", "Линейный алгоритм", "Условие", "Цикл", "Массивы", "Строки", "Функции"],
    )
    detail_level = st.selectbox("Подробность", ["Подробно", "Стандартно", "Кратко"], index=0)
    st.info("Не вводите персональные данные, пароли и другую конфиденциальную информацию.")

task = st.text_area(
    "Условие учебной задачи",
    height=180,
    placeholder="Например: Дан массив из N целых чисел. Найти количество положительных элементов.",
)

if st.button("Преобразовать в псевдокод", type="primary", use_container_width=True):
    if not task.strip():
        st.warning("Сначала введите условие задачи.")
    else:
        with st.spinner("Модель анализирует условие и строит алгоритм..."):
            try:
                result = generate_pseudocode(
                    task=task.strip(),
                    task_type=task_type,
                    detail_level=detail_level,
                )
                st.session_state["last_result"] = result
                st.session_state["last_task"] = task.strip()
            except Exception as exc:
                st.error(f"Не удалось получить ответ от модели: {exc}")

if "last_result" in st.session_state:
    st.divider()
    st.subheader("Результат преобразования")
    st.markdown(st.session_state["last_result"])
    st.download_button(
        "Скачать результат (.md)",
        data=f"# Исходная задача\n\n{st.session_state['last_task']}\n\n# Результат\n\n{st.session_state['last_result']}",
        file_name="edupseudo_result.md",
        mime="text/markdown",
        use_container_width=True,
    )

st.divider()
st.caption("Edu2Pseudo — учебный прототип. Сгенерированный алгоритм необходимо проверять на соответствие исходному условию.")
