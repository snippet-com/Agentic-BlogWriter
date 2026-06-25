import os
import json
from google import genai
from google.genai import types

# ============================================
# 1. CONFIGURATION
# ============================================
client = genai.Client()
MODEL_NAME = "gemini-2.5-flash"  
MEMORY_FILE = "conversation_memory.json"

# ============================================
# 2. PHASE 1: OUTLINE GENERATOR
# ============================================
def generate_outline(topic: str) -> list:
    """Generate a 3-point blog outline."""
    prompt = f"""
    Create a 3-bullet point outline for a comprehensive blog post about '{topic}'. 
    Each bullet point should be a compelling section title that covers a key aspect of the topic.
    Return ONLY a JSON list of strings.
    Example format: ["Intro to Quantum", "Real-World Applications", "Future Challenges"]
    """
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        )
    )
    
    return json.loads(response.text)

# ============================================
# 3. PHASE 2: SECTION WRITER
# ============================================
def write_section(topic: str, bullet_point: str, context: str = "") -> str:
    """Write a detailed section based on an outline point."""
    prompt = f"""
    Write a comprehensive, engaging blog section for a post about '{topic}'.
    
    Section Title: {bullet_point}
    
    Additional context: {context if context else "Write a well-researched, informative section."}
    
    Requirements:
    - Be detailed and specific (150-200 words)
    - Include relevant examples or analogies
    - Maintain a professional yet accessible tone
    - End with a smooth transition to the next section (if applicable)
    
    Return ONLY the section content as plain text (no JSON, no markdown headers).
    """
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text

# ============================================
# 4. PHASE 3: BLOG COMPILER
# ============================================
def compile_blog(topic: str, outline: list, sections: list) -> str:
    """Combine all sections into a complete blog post."""
    # Introduction
    intro_prompt = f"""
    Write a compelling introduction paragraph for a blog post about '{topic}'.
    The introduction should:
    - Hook the reader with an interesting fact or question
    - Briefly explain why this topic matters
    - Preview the 3 main sections: {', '.join(outline)}
    
    Return ONLY the introduction as plain text (150-200 words).
    """
    
    intro_response = client.models.generate_content(
        model=MODEL_NAME,
        contents=intro_prompt
    )
    introduction = intro_response.text
    
    # Conclusion
    conclusion_prompt = f"""
    Write a powerful conclusion for a blog post about '{topic}'.
    The conclusion should:
    - Summarize the key takeaways from: {', '.join(outline)}
    - End with a thought-provoking statement or call to action
    
    Return ONLY the conclusion as plain text (100-150 words).
    """
    
    conclusion_response = client.models.generate_content(
        model=MODEL_NAME,
        contents=conclusion_prompt
    )
    conclusion = conclusion_response.text
    
    # Assemble everything
    blog = f"# {topic}\n\n"
    blog += f"## Introduction\n\n{introduction}\n\n"
    
    for i, (section_title, section_content) in enumerate(zip(outline, sections), 1):
        blog += f"## {i}. {section_title}\n\n{section_content}\n\n"
    
    blog += f"## Conclusion\n\n{conclusion}\n\n"
    blog += f"---\n*Written by Agentic Blog Writer on {__import__('datetime').datetime.now().strftime('%Y-%m-%d')}*"
    
    return blog

# ============================================
# 5. THE MAIN AGENT (With Memory)
# ============================================
def run_blog_agent(topic: str):
    """Full agentic blog writer with memory and multiple phases."""
    print(f"\n{'='*60}")
    print(f"🤖 AGENTIC BLOG WRITER STARTED")
    print(f"📝 Topic: {topic}")
    print(f"{'='*60}\n")
    
    # ---- PHASE 1: Generate Outline ----
    print("📋 PHASE 1: Generating Outline...")
    print("-" * 40)
    
    outline = generate_outline(topic)
    print(f"✅ Outline complete with {len(outline)} sections:")
    for i, bullet in enumerate(outline, 1):
        print(f"   {i}. {bullet}")
    
    # ---- PHASE 2: Write Each Section ----
    print("\n✍️ PHASE 2: Writing Each Section...")
    print("-" * 40)
    
    sections = []
    for i, bullet in enumerate(outline, 1):
        print(f"   Writing section {i}/{len(outline)}: '{bullet}'...")
        section = write_section(topic, bullet)
        sections.append(section)
        print(f"   ✅ Section {i} complete ({len(section)} characters)")
    
    # ---- PHASE 3: Compile Blog ----
    print("\n📄 PHASE 3: Compiling Final Blog...")
    print("-" * 40)
    
    final_blog = compile_blog(topic, outline, sections)
    print(f"✅ Blog compiled! ({len(final_blog)} characters total)")
    
    # ---- SUMMARY ----
    print(f"\n{'='*60}")
    print("✅ AGENT COMPLETED SUCCESSFULLY")
    print(f"{'='*60}")
    print(f"📊 Statistics:")
    print(f"   - Sections: {len(outline)}")
    print(f"   - Total length: {len(final_blog)} characters")
    
    return final_blog, outline, sections

# ============================================
# 6. RUN THE AGENT
# ============================================
if __name__ == "__main__":
    # Change this to any topic you want
    topic = "The Future of Cloud Computing"
    
    # Run the full agent
    final_blog, outline, sections = run_blog_agent(topic)
    
    # Print the final result
    print(f"\n{'='*60}")
    print("📄 FINAL BLOG POST")
    print(f"{'='*60}\n")
    print(final_blog)
    print(f"\n{'='*60}")
    
    # Save to file
    filename = f"blog_{topic.replace(' ', '_').lower()}.md"
    with open(filename, 'w') as f:
        f.write(final_blog)
    print(f"💾 Blog saved to: {filename}")