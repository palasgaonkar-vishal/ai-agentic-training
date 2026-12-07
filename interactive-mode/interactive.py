
import ipywidgets as widgets
from IPython.display import display, Markdown, clear_output
from langchain_core.messages import HumanMessage, AIMessage
from curriculum import CURRICULUM
from invoke import create_learning_chain, conversation_history
from llm import llm

# --------------------------------------------------
# 1. Flatten curriculum for sequential navigation
# --------------------------------------------------

CURRICULUM_ITEMS = [
    (topic, subtopic)
    for topic, subtopics in CURRICULUM.items()
    for subtopic in subtopics
]

total_items = len(CURRICULUM_ITEMS)

# --------------------------------------------------
# 2. Dashboard state
# --------------------------------------------------

current_index = 0
completed_items = set()

# --------------------------------------------------
# 3. UI Components
# --------------------------------------------------

topic_dropdown = widgets.Dropdown(
    options=list(CURRICULUM.keys()),
    description="Topic:",
    layout=widgets.Layout(width="100%"),
    style={"description_width": "100px"}
)

subtopic_dropdown = widgets.Dropdown(
    description="Subtopic:",
    layout=widgets.Layout(width="100%"),
    style={"description_width": "100px"}
)

mode_dropdown = widgets.Dropdown(
    options=["Learn Mode", "Build Mode"],
    value="Learn Mode",
    description="Mode:",
    layout=widgets.Layout(width="100%"),
    style={"description_width": "100px"}
)

level_dropdown = widgets.Dropdown(
    options=["Beginner", "Intermediate", "Advanced"],
    value="Intermediate",
    description="Level:",
    layout=widgets.Layout(width="100%"),
    style={"description_width": "100px"}
)

user_input = widgets.Textarea(
    value="Start teaching me this concept in detail.",
    placeholder="Enter an additional question or instruction...",
    description="Instruction:",
    layout=widgets.Layout(width="100%", height="85px"),
    style={"description_width": "100px"}
)

# --------------------------------------------------
# 4. Buttons
# --------------------------------------------------

start_button = widgets.Button(
    description="Start Learning",
    button_style="success",
    icon="play",
    layout=widgets.Layout(width="180px")
)

previous_button = widgets.Button(
    description="Previous",
    icon="backward",
    layout=widgets.Layout(width="120px")
)

next_subtopic_button = widgets.Button(
    description="Next Subtopic",
    icon="forward",
    layout=widgets.Layout(width="145px")
)

next_topic_button = widgets.Button(
    description="Next Topic",
    icon="step-forward",
    layout=widgets.Layout(width="130px")
)

complete_button = widgets.Button(
    description="Mark Complete",
    button_style="info",
    icon="check",
    layout=widgets.Layout(width="150px")
)

# --------------------------------------------------
# 5. Output areas
# --------------------------------------------------

progress_label = widgets.HTML()
status_label = widgets.HTML()
output = widgets.Output()

# --------------------------------------------------
# 6. Update progress display
# --------------------------------------------------

def update_progress():
    topic, subtopic = CURRICULUM_ITEMS[current_index]

    progress_label.value = f"""
    <div style="padding:12px; border-radius:8px;
                background:#e8f0fe; color:#1a365d;">
        <b>Curriculum Progress</b><br>
        Topic {list(CURRICULUM.keys()).index(topic) + 1}
        / {len(CURRICULUM)} &nbsp; | &nbsp;
        Subtopic {current_index + 1}
        / {total_items} &nbsp; | &nbsp;
        Completed: {len(completed_items)}
        / {total_items}
    </div>
    """

    complete_button.description = (
        "Completed ✓"
        if current_index in completed_items
        else "Mark Complete"
    )

    previous_button.disabled = current_index == 0
    next_subtopic_button.disabled = current_index == total_items - 1

    current_topic_index = list(CURRICULUM.keys()).index(topic)
    next_topic_button.disabled = (
        current_topic_index == len(CURRICULUM) - 1
    )

# --------------------------------------------------
# 7. Load topic and subtopic
# --------------------------------------------------

def load_selection(index):
    global current_index

    current_index = max(0, min(index, total_items - 1))

    topic, subtopic = CURRICULUM_ITEMS[current_index]

    topic_dropdown.value = topic

    subtopic_dropdown.options = CURRICULUM[topic]
    subtopic_dropdown.value = subtopic

    update_progress()

    status_label.value = (
        f"<span style='color:gray'>Selected: {topic} → {subtopic}</span>"
    )

# --------------------------------------------------
# 8. Topic dropdown callback
# --------------------------------------------------

def on_topic_change(change):
    if change["name"] != "value" or change["new"] is None:
        return

    topic = change["new"]

    subtopic_dropdown.options = CURRICULUM[topic]
    subtopic_dropdown.value = CURRICULUM[topic][0]

    index = CURRICULUM_ITEMS.index(
        (topic, CURRICULUM[topic][0])
    )

    load_selection(index)

# --------------------------------------------------
# 9. Subtopic dropdown callback
# --------------------------------------------------

def on_subtopic_change(change):
    if change["name"] != "value" or change["new"] is None:
        return

    selected = (
        topic_dropdown.value,
        change["new"]
    )

    if selected in CURRICULUM_ITEMS:
        global current_index
        current_index = CURRICULUM_ITEMS.index(selected)
        update_progress()

topic_dropdown.observe(on_topic_change, names="value")
subtopic_dropdown.observe(on_subtopic_change, names="value")

# --------------------------------------------------
# 10. Navigation callbacks
# --------------------------------------------------

def on_previous_clicked(button):
    load_selection(current_index - 1)

def on_next_subtopic_clicked(button):
    load_selection(current_index + 1)

def on_next_topic_clicked(button):
    current_topic = topic_dropdown.value
    topics = list(CURRICULUM.keys())

    topic_index = topics.index(current_topic)

    if topic_index < len(topics) - 1:
        next_topic = topics[topic_index + 1]

        next_index = CURRICULUM_ITEMS.index(
            (next_topic, CURRICULUM[next_topic][0])
        )

        load_selection(next_index)

def on_complete_clicked(button):
    if current_index in completed_items:
        completed_items.remove(current_index)
    else:
        completed_items.add(current_index)

    update_progress()

previous_button.on_click(on_previous_clicked)
next_subtopic_button.on_click(on_next_subtopic_clicked)
next_topic_button.on_click(on_next_topic_clicked)
complete_button.on_click(on_complete_clicked)

# --------------------------------------------------
# 11. Invoke LLM
# --------------------------------------------------


def on_start_clicked(button):

    start_button.disabled = True
    start_button.description = "Generating..."

    try:
        topic = topic_dropdown.value
        subtopic = subtopic_dropdown.value
        mode = mode_dropdown.value
        level = level_dropdown.value

        # Separate conversation for each topic/subtopic/mode
        session_key = (topic, subtopic, mode)

        if session_key not in conversation_history:
            conversation_history[session_key] = []

        history = conversation_history[session_key]

        chain = create_learning_chain(mode, llm)

        with output:
            clear_output(wait=True)

            print(f"Mode: {mode}")
            print(f"Topic: {topic}")
            print(f"Subtopic: {subtopic}")
            print("-" * 60)

            response = chain.invoke({
                "topic": topic,
                "subtopic": subtopic,
                "learning_level": level,
                "history": history,
                "user_input": user_input.value
            })

            # Retain both sides of the conversation
            history.append(HumanMessage(content=user_input.value))
            history.append(AIMessage(content=response.content))

            display(Markdown(response.content))

            status_label.value = (
                "<span style='color:green'>"
                "Response generated successfully."
                "</span>"
            )

    except Exception as e:
        with output:
            clear_output(wait=True)
            print(f"Error: {str(e)}")

    finally:
        start_button.disabled = False
        start_button.description = "Start Learning"


start_button.on_click(on_start_clicked)

# --------------------------------------------------
# 12. Display dashboard
# --------------------------------------------------

load_selection(0)

dashboard = widgets.VBox([
    widgets.HTML(
        "<h2>AI Engineering Learning Dashboard</h2>"
        "<p>Learn concepts and build practical applications "
        "step by step.</p>"
    ),

    progress_label,

    topic_dropdown,
    subtopic_dropdown,
    mode_dropdown,
    level_dropdown,
    user_input,

    widgets.HBox([start_button, complete_button]),

    widgets.HTML("<hr><b>Curriculum Navigation</b>"),

    widgets.HBox([
        previous_button,
        next_subtopic_button,
        next_topic_button
    ]),

    status_label,

    widgets.HTML("<hr><h3>LLM Response</h3>"),
    output
])

# display(dashboard)
