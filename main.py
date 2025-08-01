from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
import time

def run_agent_conversation():
    project = AIProjectClient(
        "https://agentic-rag1.services.ai.azure.com/api/projects/Agenti-Rag-Project",
        DefaultAzureCredential())

    agent = project.agents.get_agent("asst_r5998te09sLxrKCw5UsXEDlZ")
    print(f"Retrieved agent: {agent.name}")

    thread = project.agents.threads.create()
    print(f"Created thread, ID: {thread.id}")

    # Create message with correct format
    message = project.agents.messages.create(
        thread_id=thread.id,
        body={
            "role": "user",
            "content": [{"type": "text", "text": "Hi Darshan_1999"}]
        }
    )
    print(f"Created message, ID: {message.id}")

    # Create run with correct parameters
    run = project.agents.runs.create(
        thread_id=thread.id,
        body={"assistant_id": agent.id}
    )

    # Poll until the run reaches a terminal status
    while run.status == "queued" or run.status == "in_progress":
        # Wait for a second
        time.sleep(1)
        run = project.agents.runs.get(thread.id, run.id)

    if run.status == "failed":
        print(f"Run failed: {run.last_error}")

    print(f"Run completed with status: {run.status}")

    # Retrieve messages
    messages = project.agents.messages.list(thread.id, order="asc")

    # Display messages
    for m in messages:
        content = next((c for c in m.content if c.type == "text" and hasattr(c, 'text')), None)
        if content:
            print(f"{m.role}: {content.text.value}")

# Main execution
if __name__ == "__main__":
    run_agent_conversation()