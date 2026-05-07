import streamlit as st
from groq import Groq
import os
import json
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Setup Groq client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Setup page configuration
st.set_page_config(page_title="MoodLensAI", page_icon="✨", layout="centered")

# Custom CSS
st.markdown("""
<style>
    .mood-title { font-size: 3rem; font-weight: 800; background: -webkit-linear-gradient(45deg, #6366F1, #a855F7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .stTextArea textarea { background-color: #1e1e2f; color: white; border-radius: 15px; border: 1px solid #4f46e5; font-size: 1.1rem; }
    div.stButton > button { width: 100%; border-radius: 20px; background-color: #4f46e5; color: white; border: none; padding: 10px; font-weight: bold; }
    div.stButton > button:hover { background-color: #4338ca; border-color: #4338ca; color: white; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="mood-title">MoodLensAI</p>', unsafe_allow_html=True)
st.subheader("How is your inner world today?")

user_input = st.text_area("Pour your thoughts here...", height=150, placeholder="Today I feel a bit overwhelmed but also hopeful...")

if st.button("Illuminate Mood"):
    if user_input:
        with st.spinner("Analyzing your emotional signature..."):
            try:
                # Build the prompt asking for JSON output
                prompt = f"""
                Analyze this text and determine the user's mood: "{user_input}"
                
                Respond ONLY with a valid JSON object in this exact format, nothing else:
                {{
                    "mood": "the main mood (e.g. Happy, Sad, Anxious, Hopeful)",
                    "intensity": 7,
                    "description": "A short insight about their emotional state",
                    "music_recommendations": ["Song 1 - Artist", "Song 2 - Artist", "Song 3 - Artist"],
                    "activity_recommendations": ["Activity 1", "Activity 2", "Activity 3"],
                    "quote": "An inspirational quote matching their mood"
                }}
                """

                # Call Groq API
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                )

                # Extract and parse the response
                raw = response.choices[0].message.content
                result = json.loads(raw)

                # Display results
                st.success(f"**Recognized Mood:** {result['mood']} (Intensity: {result['intensity']}/10)")
                st.info(f"**Insight:** {result['description']}")

                col1, col2 = st.columns(2)
                with col1:
                    st.write("### 🎵 Sonic Landscape")
                    for song in result['music_recommendations']:
                        st.write(f"- {song}")

                with col2:
                    st.write("### 🧘 Daily Rituals")
                    for activity in result['activity_recommendations']:
                        st.write(f"- {activity}")

                st.write("---")
                st.markdown(f"> *\"{result['quote']}\"*")

            except json.JSONDecodeError:
                st.error("Could not parse the response. Please try again.")
            except Exception as e:
                st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please share your thoughts first.")