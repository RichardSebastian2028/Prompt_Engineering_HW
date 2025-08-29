from google import genai
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_text(prompt):
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=prompt
    )
    return response.text

def ftc_prompt():
    print("🤖 Welcome to the FTC Robotics Prompt Engineering Activity!")
    print("In this activity, you’ll practice refining prompts by focusing on "
          "👉 Clarity & Specificity and 👉 Contextual Information.")
    print("\nWe’ll start with a vague robotics-related prompt, then make it more specific, "
          "and finally add context to tailor the AI’s response.")

    # Step 1: Vague Prompt Creation
    vague_prompt = input("\nStep 1: Please enter a vague robotics prompt (e.g., 'Tell me about robots.'): ")

    # Generate response for vague prompt
    print(f"\nGenerating response for the vague prompt: '{vague_prompt}'...")
    vague_response = generate_text(vague_prompt)
    print("\nAI's response to the vague prompt:")
    print(vague_response)

    # Step 2: Specific Prompt Creation
    specific_prompt = input("\nStep 2: Now, make your robotics prompt more specific "
                            "(e.g., 'Tell me about the motors used in FTC robots.'): ")

    # Generate response for specific prompt
    print(f"\nGenerating response for the specific prompt: '{specific_prompt}'...")
    specific_response = generate_text(specific_prompt)
    print("\nAI's response to the specific prompt:")
    print(specific_response)

    # Step 3: Contextual Prompt Creation
    context_prompt = input("\nStep 3: Finally, add context to the prompt "
                           "(e.g., 'As a rookie FTC mentor, explain the main types of motors used in FTC robots to a team of middle school students.'): ")

    # Generate response for contextual prompt
    print(f"\nGenerating response for the contextual prompt: '{context_prompt}'...")
    contextual_response = generate_text(context_prompt)
    print("\nAI's response to the contextual prompt:")
    print(contextual_response)

    # Reflection Questions
    print("\n💡 Reflection Questions:")
    print("1. How did the specificity of the robotics prompt affect the AI's response?")
    print("2. How did adding context improve the clarity and usefulness of the answer?")
    print("3. How can you use clarity, specificity, and context to ask better questions when learning FTC Robotics?")

# Run the FTC-themed interaction tutorial
ftc_prompt()
