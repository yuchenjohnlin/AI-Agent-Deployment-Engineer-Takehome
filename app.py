import streamlit as st
from main import generate_story, generate_judge, parse_judge_response, should_regenerate, refine_story

st.set_page_config(page_title="Children's Story Generator", layout="wide")
st.title("🎨 Children's Story Generator")

model = "gpt-3.5-turbo"
prompt = "arc"
tok = 3000
temp = 0.7

# Initialize state
if "story" not in st.session_state:
    st.session_state["story"] = None
if "judgment" not in st.session_state:
    st.session_state["judgment"] = None
if "story_history" not in st.session_state:
    st.session_state["story_history"] = []
if "request" not in st.session_state:
    st.session_state["request"] = {}

# Reset button — start new story
if st.button("🔄 Start New Story"):
    st.session_state["story"] = None
    st.session_state["judgment"] = None
    st.rerun()

# -------------------------------------
# 1️⃣ STORY GENERATION SECTION
# -------------------------------------
if not st.session_state["story"]:
    st.subheader("✏️ Create a new story")
    user_request = st.text_area("Enter your story idea:")
    category = st.selectbox(
        "Choose a category:",
        ["fantasy", "realistic", "adventurous", "romance", "scientific"]
    )

    if st.button("🪄 Generate Story"):
        if user_request.strip():
            with st.spinner("Generating your story... please wait..."):
                st.session_state["request"] = {
                    "id": "user_input",
                    "category": category,
                    "user": user_request
                }
                story = generate_story(st.session_state["request"], model, prompt, tok, temp, save=False)
                st.session_state["story"] = story
                st.session_state["story_history"].append(story)  # ✅ Add here
            st.success("Story generated successfully!")
    else:
        st.warning("Please enter a story idea first.")

# -------------------------------------
# 2️⃣ STORY INTERACTION SECTION
# -------------------------------------
if st.session_state["story"]:
    st.subheader("📖 Current Story")
    st.text_area("Your Story:", st.session_state["story"], height=300)

    # --- Judge section ---
    st.markdown("## 🧠 AI Judge Evaluation")
    if st.button("Run Judge"):
        with st.spinner("Judging the story ... please wait..."):
            judgment = generate_judge(st.session_state["story"], st.session_state["request"], model, prompt, tok, temp, save=False)
            st.session_state["judgment"] = judgment
            st.text_area("Judge Feedback (raw):", judgment, height=200)

    if st.session_state["judgment"]:
        if st.button("Refine using AI Judge Feedback"):
            with st.spinner("Refine using AI Judge Feedback ... please wait..."):
                story = st.session_state["story"]
                judgment_json = parse_judge_response(st.session_state["judgment"])
                if judgment_json:
                    refined = refine_story(story, judgment_json, st.session_state["request"], model, prompt, tok, temp, save=False)
                    st.session_state["story"] = refined
                    st.text_area("✨ AI-Refined Story:", refined, height=300)
                else:
                    st.warning("Could not parse judge feedback.")

    # --- User refinement section ---
    st.markdown("## ✍️ User Refinement")
    user_feedback = st.text_area("What would you like to change?")
    if st.button("Refine with My Feedback"):
        with st.spinner("Refine using User Feedback ... please wait..."):
            story = st.session_state["story"]
            refined = refine_story(story, user_feedback, st.session_state["request"], model, prompt, tok, temp, save=False)
            st.session_state["story"] = refined
            st.text_area("✨ Refined Story (User):", refined, height=300)
        st.success("✅ Story refined successfully!")

if len(st.session_state["story_history"]) > 1:
    st.markdown("## 📜 Story History")
    for i, s in enumerate(st.session_state["story_history"][:-1]):
        st.text_area(f"Previous Story #{i+1}", s, height=150)