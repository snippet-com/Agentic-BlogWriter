from blog_agent import run_blog_agent
from utils import save_blog


def main():

    topic = "The Future of Cloud Computing"

    final_blog, outline, sections = run_blog_agent(topic)

    print(final_blog)

    filename = (
        f"blog_{topic.replace(' ', '_').lower()}.md"
    )

    save_blog(filename, final_blog)

    print(f"Saved to {filename}")


if __name__ == "__main__":
    main()