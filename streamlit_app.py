import streamlit as st
from transformers import pipeline

# Load the generator once (cached by Streamlit)
@st.cache_resource
def load_generator():
    return pipeline("text-generation", model="gpt2")

def generate_story(story_type: str, prompt: str, max_length: int = 100, num_return_sequences: int = 1, temperature: float = 0.7):
    generator = load_generator()
    type_prefix = {
        "space": "A thrilling space adventure: ",
        "horror": "A chilling horror tale: ",
        "motivational": "An uplifting motivational paragraph: ",
    }.get(story_type.lower(), "")
    full_prompt = type_prefix + prompt
    outputs = generator(
        full_prompt,
        max_length=max_length,
        num_return_sequences=num_return_sequences,
        temperature=temperature,
        clean_up_tokenization_spaces=True,
    )
    return [o["generated_text"] for o in outputs]

st.title("🤖 AI Story Generator")
st.write("Generate a short story or paragraph using GPT‑2.")

story_type = st.selectbox("Story type", ["space", "horror", "motivational"])
prompt = st.text_input("Prompt", "In the year 2050, robots started")
max_len = st.slider("Max length", 20, 200, 100)
num_seq = st.slider("Number of results", 1, 5, 1)
temp = st.slider("Temperature", 0.1, 1.5, 0.7, step=0.1)

if st.button("Generate"):
    with st.spinner("Generating..."):
        stories = generate_story(story_type, prompt, max_len, num_seq, temp)
    for i, s in enumerate(stories, 1):
        st.subheader(f"Story {i}")
        st.write(s)
