import sys
from transformers import pipeline

# Initialize the text generation pipeline with GPT-2
# You may need to install the required packages:
#   pip install transformers torch

def load_generator():
    """Load the text generation pipeline.

    Returns:
        Callable: a generator function that accepts a prompt and generation parameters.
    """
    generator = pipeline("text-generation", model="gpt2")
    return generator


def generate_story(story_type: str, prompt: str = "In the year 2050, robots started", max_length: int = 100, num_return_sequences: int = 1, temperature: float = 0.7):
    """Generate a short story based on the requested type.

    Args:
        story_type (str): One of "space", "horror", "motivational".
        prompt (str): Seed text for generation.
        max_length (int): Maximum length of the generated text.
        num_return_sequences (int): Number of different stories to return.
        temperature (float): Sampling temperature.
    """
    generator = load_generator()
    # Adjust the prompt slightly depending on the story type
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
        # suppress the warning about truncation in newer transformers versions
        clean_up_tokenization_spaces=True,
    )
    return [o["generated_text"] for o in outputs]


def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py <story_type> [prompt]")
        sys.exit(1)
    story_type = sys.argv[1]
    prompt = sys.argv[2] if len(sys.argv) > 2 else "In the year 2050, robots started"
    stories = generate_story(story_type, prompt)
    for i, s in enumerate(stories, 1):
        print(f"--- Story {i} ---\n{s}\n")

if __name__ == "__main__":
    main()
