from outline_generator import generate_outline
from section_writer import write_section
from blog_compiler import compile_blog


def run_blog_agent(topic):

    print("=" * 60)
    print("AGENT STARTED")
    print("=" * 60)

    outline = generate_outline(topic)

    sections = []

    for bullet in outline:
        sections.append(
            write_section(topic, bullet)
        )

    final_blog = compile_blog(
        topic,
        outline,
        sections,
    )

    return final_blog, outline, sections