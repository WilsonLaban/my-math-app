
import streamlit as st
from datetime import date


st.set_page_config(
    page_title="MathStep",
    page_icon="➗",
    layout="wide"
)


# Keep practice sets available when Streamlit reruns the page
if "practice_sets" not in st.session_state:
    st.session_state.practice_sets = []


def add_practice_set(title, topic, due_date, difficulty):
    st.session_state.practice_sets.append({
        "title": title,
        "topic": topic,
        "due_date": due_date.strftime("%Y-%m-%d"),
        "difficulty": difficulty,
        "completed": False
    })


def complete_practice_set(index):
    st.session_state.practice_sets[index]["completed"] = True


def reopen_practice_set(index):
    st.session_state.practice_sets[index]["completed"] = False


def delete_practice_set(index):
    st.session_state.practice_sets.pop(index)


# Page heading
st.title("➗ MathStep")
st.write(
    "Organize your mathematics practice sets and monitor your progress."
)


# Progress information
total = len(st.session_state.practice_sets)
completed = sum(
    task["completed"]
    for task in st.session_state.practice_sets
)
remaining = total - completed
percentage = completed / total if total else 0


column1, column2, column3 = st.columns(3)

column1.metric("Total practice sets", total)
column2.metric("Completed", completed)
column3.metric("Remaining", remaining)

st.progress(
    percentage,
    text=f"Progress: {percentage:.0%}"
)


st.divider()


# Add a practice set
st.subheader("Add a practice set")

with st.form("add_practice_set_form", clear_on_submit=True):
    title = st.text_input(
        "Practice-set name",
        placeholder="Example: Quadratic equations"
    )

    topic = st.selectbox(
        "Mathematics topic",
        [
            "Algebra",
            "Geometry",
            "Calculus",
            "Statistics",
            "Trigonometry",
            "Arithmetic",
            "Other"
        ]
    )

    due_date = st.date_input(
        "Due date",
        min_value=date.today()
    )

    difficulty = st.selectbox(
        "Difficulty",
        ["Low", "Medium", "High"]
    )

    submitted = st.form_submit_button(
        "Add practice set",
        type="primary"
    )

    if submitted:
        if title.strip():
            add_practice_set(
                title.strip(),
                topic,
                due_date,
                difficulty
            )

            st.success("Practice set added successfully!")
            st.rerun()
        else:
            st.warning("Enter a practice-set name.")


st.divider()


# Display and filter practice sets
st.subheader("Mathematics practice sets")

selected_filter = st.radio(
    "Show",
    ["All", "To do", "Completed"],
    horizontal=True
)


if not st.session_state.practice_sets:
    st.info("No practice sets available. Add one above.")

else:
    visible_count = 0

    for index, task in enumerate(st.session_state.practice_sets):
        if selected_filter == "To do" and task["completed"]:
            continue

        if selected_filter == "Completed" and not task["completed"]:
            continue

        visible_count += 1

        status = "Completed" if task["completed"] else "To do"

        with st.container(border=True):
            st.subheader(task["title"])

            st.write(f"**Topic:** {task['topic']}")
            st.write(f"**Due date:** {task['due_date']}")
            st.write(f"**Difficulty:** {task['difficulty']}")
            st.write(f"**Status:** {status}")

            button_column1, button_column2 = st.columns(2)

            with button_column1:
                if task["completed"]:
                    if st.button(
                        "Mark as to do",
                        key=f"reopen_{index}",
                        use_container_width=True
                    ):
                        reopen_practice_set(index)
                        st.rerun()

                else:
                    if st.button(
                        "Mark as completed",
                        key=f"complete_{index}",
                        type="primary",
                        use_container_width=True
                    ):
                        complete_practice_set(index)
                        st.rerun()

            with button_column2:
                if st.button(
                    "Delete",
                    key=f"delete_{index}",
                    use_container_width=True
                ):
                    delete_practice_set(index)
                    st.rerun()

    if visible_count == 0:
        st.info("No practice sets match this filter.")
