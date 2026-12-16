import arvadio

def app(prompt):
    return f"## Research question\n\n{prompt}"

arvadio.serve(
    agent=app,
    title="Research desk",
    description="What would you like to investigate?",
    suggestions=["Outline a report", "Compare findings", "Review a draft"],
    placeholder="Ask about your notes",
    accent="#a78bfa",
    max_chars=32000,
)
