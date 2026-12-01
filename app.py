import streamlit as st

NAME = "كاظم جودة الجبوري"
DEPARTMENT = "قسم برمجيات وذكاء اصطناعي"
SECTION = "الشعبة 5"

knowledge = {
    "محاضرات": "جدول المحاضرات معلن في لوحة القسم.",
    "امتحان": "مواعيد الامتحانات تعلنها اللجنة الامتحانية.",
    "برمجة": "ابدأ بالأساسيات وحل تمارين يوميًا.",
    "ذكاء": "ابدأ بلغة Python ثم الرياضيات والإحصاء.",
}


def reply(question):
    for keyword, answer in knowledge.items():
        if keyword in question:
            return answer
    return "عذرًا، لا أعرف الإجابة. جرّب صيغة أخرى."


st.set_page_config(page_title=f"مساعد {NAME}", page_icon="🤖")
st.title(f"🤖 مساعد {NAME}")
st.caption(f"{DEPARTMENT} | {SECTION}")
st.caption(f"برمجة وتطوير: {NAME}")

if "messages" not in st.session_state:
    st.session_state.messages = [("assistant", "أهلًا بك! كيف أقدر أساعدك؟")]

question = st.chat_input("اكتب سؤالك هنا")
if question:
    st.session_state.messages.append(("user", question))
    st.session_state.messages.append(("assistant", reply(question)))

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)
