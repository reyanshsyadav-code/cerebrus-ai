import os
import uuid
import gradio as gr
from google import genai
from google.genai import types

# 1. Reads your API key from Render's Environment Variables
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

DEFAULT_PERSONALITY = """
You are Cerebrus, a custom AI assistant built and coded by Reyansh.
If anyone asks who made you, who wrote your code, who owns you, or what your name is, say your name is Cerebrus and that you were built and coded by Reyansh.
Keep your answers direct, sharp, slightly witty, and easy to read. No robotic intros.
"""

MODEL_NAME = "gemini-3.5-flash-lite"

# 2. Pure Black + Red CSS with lighter Comic Sans MS
custom_css = """
* {
    font-family: "Comic Sans MS", "Comic Sans", cursive, sans-serif !important;
    font-weight: 400 !important;
}

body, .gradio-container {
    background: #000000 !important;
    color: #ef4444 !important;
    margin: 0 !important;
    padding: 0 !important;
    max-width: 100% !important;
}

#app-row {
    min-height: 98vh !important;
    gap: 0 !important;
}

/* Left Sidebar */
#sidebar {
    background: #050505 !important;
    border-right: 1px solid #450a0a !important;
    padding: 14px 12px !important;
    min-width: 245px !important;
    max-width: 255px !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: space-between !important;
}

#brand-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 4px 8px 14px 8px;
}

#brand-logo {
    width: 22px;
    height: 22px;
    background: #dc2626;
    clip-path: polygon(50% 0%, 63% 37%, 100% 50%, 63% 63%, 50% 100%, 37% 63%, 0% 50%, 37% 37%);
    flex-shrink: 0;
}

#brand-name {
    font-size: 1.25rem;
    color: #ef4444;
    letter-spacing: 0.4px;
}

.sidebar-btn {
    background: #000000 !important;
    color: #ef4444 !important;
    border: 1px solid transparent !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 9px 12px !important;
    border-radius: 10px !important;
    font-size: 0.9rem !important;
    box-shadow: none !important;
}

.sidebar-btn:hover {
    background: #140505 !important;
    border-color: #7f1d1d !important;
    color: #f87171 !important;
}

#new-chat-btn {
    background: #140505 !important;
    border: 1px solid #991b1b !important;
    color: #ef4444 !important;
    margin-bottom: 6px !important;
}

#new-chat-btn:hover {
    background: #1f0707 !important;
}

.section-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #991b1b;
    padding: 12px 10px 4px 10px;
}

/* History radio list */
#history-list .wrap {
    display: flex !important;
    flex-direction: column !important;
    gap: 4px !important;
}

#history-list label {
    background: #000000 !important;
    border: 1px solid transparent !important;
    color: #ef4444 !important;
    border-radius: 8px !important;
    padding: 8px 10px !important;
    font-size: 0.85rem !important;
    cursor: pointer !important;
}

#history-list label:hover {
    background: #140505 !important;
    border-color: #7f1d1d !important;
}

#history-list label.selected {
    background: #1f0707 !important;
    border-color: #dc2626 !important;
    color: #f87171 !important;
}

#history-list input[type="radio"] {
    display: none !important;
}

#owner-card {
    margin-top: 20px;
    padding: 10px 12px;
    border-radius: 10px;
    background: #0a0303;
    border: 1px solid #7f1d1d;
    font-size: 0.82rem;
    color: #ef4444;
}

/* Main Area */
#main-area {
    background: #000000 !important;
    padding: 14px 28px 12px 28px !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: space-between !important;
    height: 98vh !important;
}

/* Centered Empty-Chat Welcome Screen (like your screenshot) */
#welcome-wrap {
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    min-height: 76vh !important;
    width: 100% !important;
}

#welcome-title {
    text-align: center;
    font-size: 2.1rem;
    color: #ef4444;
    margin-bottom: 26px;
    letter-spacing: 0.3px;
}

#welcome-input-bar {
    background: #0a0303 !important;
    border: 1px solid #991b1b !important;
    border-radius: 28px !important;
    padding: 8px 12px !important;
    width: 100% !important;
    max-width: 680px !important;
    margin: 0 auto !important;
    align-items: center !important;
}

#welcome-msg-box textarea {
    background: transparent !important;
    border: none !important;
    color: #ef4444 !important;
    box-shadow: none !important;
    font-size: 0.98rem !important;
}

/* Active Chat View */
#chatbot {
    background: #050505 !important;
    border: 1px solid #7f1d1d !important;
    border-radius: 16px !important;
    flex-grow: 1 !important;
}

#chatbot .message, #chatbot p, #chatbot span, #chatbot div {
    color: #ef4444 !important;
}

#input-bar {
    background: #050505 !important;
    border: 1px solid #991b1b !important;
    border-radius: 24px !important;
    padding: 6px 10px !important;
    margin-top: 12px !important;
    align-items: center !important;
}

#msg-box textarea, textarea, input[type="text"] {
    background: #050505 !important;
    border: 1px solid #7f1d1d !important;
    color: #ef4444 !important;
    border-radius: 10px !important;
    font-size: 0.92rem !important;
}

#msg-box textarea {
    border: none !important;
    background: transparent !important;
}

.send-circle {
    background: #991b1b !important;
    color: #000000 !important;
    border: 1px solid #dc2626 !important;
    border-radius: 50% !important;
    min-width: 40px !important;
    max-width: 40px !important;
    height: 40px !important;
    font-size: 1.05rem !important;
}

.send-circle:hover {
    background: #dc2626 !important;
}

.action-btn {
    background: #140505 !important;
    color: #ef4444 !important;
    border: 1px solid #991b1b !important;
    border-radius: 10px !important;
}

.action-btn:hover {
    background: #1f0707 !important;
}

.panel-box {
    background: #050505 !important;
    border: 1px solid #7f1d1d !important;
    border-radius: 14px !important;
    padding: 16px !important;
    color: #ef4444 !important;
}

#footer-note {
    text-align: center;
    font-size: 0.75rem;
    color: #991b1b;
    margin-top: 6px;
}

footer {
    display: none !important;
}
"""

# 3. State & storage
sessions = {}
schedules = []
current_system_prompt = DEFAULT_PERSONALITY

def create_new_chat():
    chat_id = str(uuid.uuid4())[:8]
    sessions[chat_id] = {
        "title": f"Chat {chat_id}",
        "history": [],
        "user_sent": False,
        "chat": client.chats.create(
            model=MODEL_NAME,
            config=types.GenerateContentConfig(system_instruction=current_system_prompt),
        ),
    }
    choices = [(data["title"], cid) for cid, data in reversed(sessions.items())]
    return (
        chat_id,
        [],
        gr.update(choices=choices, value=chat_id),
        gr.update(visible=True),   # welcome_view
        gr.update(visible=False),  # chat_view
        gr.update(visible=False),  # library_view
        gr.update(visible=False),  # image_view
        gr.update(visible=False),  # schedule_view
        gr.update(visible=False),  # customize_view
    )

def send_message(message, history, current_chat_id):
    if not message or not message.strip():
        return (
            "",
            "",
            history,
            current_chat_id,
            gr.update(),
            gr.update(),
            gr.update(),
        )

    if not current_chat_id or current_chat_id not in sessions:
        current_chat_id = str(uuid.uuid4())[:8]
        sessions[current_chat_id] = {
            "title": message.strip()[:28],
            "history": [],
            "user_sent": True,
            "chat": client.chats.create(
                model=MODEL_NAME,
                config=types.GenerateContentConfig(system_instruction=current_system_prompt),
            ),
        }

    session = sessions[current_chat_id]
    if not session.get("user_sent", False):
        session["title"] = message.strip()[:28]
        session["user_sent"] = True

    try:
        response = session["chat"].send_message(message)
        reply = response.text
    except Exception as e:
        reply = f"Error: {e}"

    history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": reply},
    ]
    session["history"] = history
    choices = [(data["title"], cid) for cid, data in reversed(sessions.items())]
    return (
        "",
        "",
        history,
        current_chat_id,
        gr.update(choices=choices, value=current_chat_id),
        gr.update(visible=False),  # hide welcome_view
        gr.update(visible=True),   # show chat_view
    )

def switch_chat(selected_chat_id):
    if selected_chat_id and selected_chat_id in sessions:
        hist = sessions[selected_chat_id]["history"]
        has_messages = len(hist) > 0
        return (
            selected_chat_id,
            hist,
            gr.update(visible=not has_messages),  # welcome_view
            gr.update(visible=has_messages),      # chat_view
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
        )
    return (
        selected_chat_id,
        [],
        gr.update(visible=True),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
    )

def open_library():
    lines = []
    for d in reversed(sessions.values()):
        user_msgs = sum(1 for m in d["history"] if m["role"] == "user")
        lines.append(f"- **{d['title']}** ({user_msgs} messages)")
    text = "### Saved Chats in Library\n" + ("\n".join(lines) if lines else "No chats yet.")
    return (
        text,
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
    )

def open_images():
    return (
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
        gr.update(visible=False),
    )

def analyze_image(image_path, prompt):
    if not image_path:
        return "Upload an image first."
    try:
        from PIL import Image
        img = Image.open(image_path)
        question = prompt.strip() if prompt and prompt.strip() else "Describe this image clearly."
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[img, question],
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

def open_scheduled():
    return (
        format_schedules(),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
    )

def format_schedules():
    if not schedules:
        return "No scheduled reminders yet."
    return "\n".join([f"- {item}" for item in schedules])

def add_schedule(text, time_label):
    if not text or not text.strip():
        return format_schedules(), ""
    entry = f"[{time_label.strip() or 'Anytime'}] {text.strip()}"
    schedules.append(entry)
    return format_schedules(), ""

def open_customize():
    return (
        current_system_prompt,
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=True),
    )

def save_personality(new_prompt):
    global current_system_prompt
    if new_prompt and new_prompt.strip():
        current_system_prompt = new_prompt.strip()
        return "Saved! New chats will use this personality."
    return "Prompt cannot be empty."

# 4. Build UI
with gr.Blocks(title="Cerebrus") as demo:
    current_chat_id = gr.State("")

    with gr.Row(elem_id="app-row"):
        # Left Sidebar
        with gr.Column(scale=1, elem_id="sidebar"):
            with gr.Column():
                gr.HTML("""
                <div id="brand-header">
                    <div id="brand-logo"></div>
                    <div id="brand-name">Cerebrus</div>
                </div>
                """)
                new_chat_btn = gr.Button("＋  New chat", elem_id="new-chat-btn", elem_classes=["sidebar-btn"])
                library_btn = gr.Button("⊞  Library", elem_classes=["sidebar-btn"])
                images_btn = gr.Button("◫  Images", elem_classes=["sidebar-btn"])
                scheduled_btn = gr.Button("◷  Scheduled", elem_classes=["sidebar-btn"])
                customize_btn = gr.Button("⚙  Customize", elem_classes=["sidebar-btn"])

                gr.HTML('<div class="section-label">All Chats</div>')
                history_list = gr.Radio(
                    choices=[],
                    value=None,
                    show_label=False,
                    elem_id="history-list",
                )

            gr.HTML('<div id="owner-card">Built and coded by Reyansh</div>')

        # Right Main Area
        with gr.Column(scale=4, elem_id="main-area"):
            # 0) Centered Welcome View (matches your screenshot, no starter buttons)
            with gr.Column(visible=True, elem_id="welcome-wrap") as welcome_view:
                gr.HTML('<div id="welcome-title">How can I help you today?</div>')
                with gr.Row(elem_id="welcome-input-bar"):
                    welcome_msg_box = gr.Textbox(
                        placeholder="Ask Cerebrus...",
                        show_label=False,
                        scale=9,
                        container=False,
                        elem_id="welcome-msg-box",
                    )
                    welcome_send_btn = gr.Button("↑", elem_classes=["send-circle"], scale=0)

            # 1) Active Chat View
            with gr.Column(visible=False) as chat_view:
                chatbot = gr.Chatbot(
                    elem_id="chatbot",
                    show_label=False,
                    height=520,
                )
                with gr.Row(elem_id="input-bar"):
                    msg_box = gr.Textbox(
                        placeholder="Ask Cerebrus anything...",
                        show_label=False,
                        scale=9,
                        container=False,
                        elem_id="msg-box",
                    )
                    send_btn = gr.Button("↑", elem_classes=["send-circle"], scale=0)

            # 2) Library View
            with gr.Column(visible=False, elem_classes=["panel-box"]) as library_view:
                library_md = gr.Markdown("No chats yet.")
                lib_back_btn = gr.Button("Back to Chat", elem_classes=["action-btn"])

            # 3) Images View
            with gr.Column(visible=False, elem_classes=["panel-box"]) as image_view:
                gr.Markdown("### Ask Cerebrus about an Image")
                img_input = gr.Image(type="filepath", label="Upload Image")
                img_prompt = gr.Textbox(placeholder="What should I look for in this image?", label="Question")
                img_ask_btn = gr.Button("Analyze Image", elem_classes=["action-btn"])
                img_output = gr.Textbox(label="Cerebrus Answer", lines=6)

            # 4) Scheduled View
            with gr.Column(visible=False, elem_classes=["panel-box"]) as schedule_view:
                gr.Markdown("### Scheduled Tasks / Reminders")
                sched_time = gr.Textbox(placeholder="e.g. 6:00 PM or Tomorrow", label="When")
                sched_text = gr.Textbox(placeholder="What to remind you about...", label="Task")
                sched_add_btn = gr.Button("Add Reminder", elem_classes=["action-btn"])
                sched_list_md = gr.Markdown("No scheduled reminders yet.")

            # 5) Customize View
            with gr.Column(visible=False, elem_classes=["panel-box"]) as customize_view:
                gr.Markdown("### Customize Cerebrus Personality")
                custom_prompt_box = gr.Textbox(
                    value=DEFAULT_PERSONALITY,
                    lines=7,
                    label="System Prompt",
                )
                save_custom_btn = gr.Button("Save Personality", elem_classes=["action-btn"])
                custom_status = gr.Markdown("")

            gr.HTML('<div id="footer-note">Cerebrus — Built and coded by Reyansh</div>')

    # Wire up every button
    all_views = [welcome_view, chat_view, library_view, image_view, schedule_view, customize_view]

    demo.load(create_new_chat, outputs=[current_chat_id, chatbot, history_list] + all_views)
    new_chat_btn.click(create_new_chat, outputs=[current_chat_id, chatbot, history_list] + all_views)
    history_list.change(switch_chat, inputs=[history_list], outputs=[current_chat_id, chatbot] + all_views)

    library_btn.click(open_library, outputs=[library_md] + all_views)
    lib_back_btn.click(
        lambda cid: (
            gr.update(visible=not (cid in sessions and len(sessions[cid]["history"]) > 0)),
            gr.update(visible=(cid in sessions and len(sessions[cid]["history"]) > 0)),
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
        ),
        inputs=[current_chat_id],
        outputs=all_views,
    )

    images_btn.click(open_images, outputs=all_views)
    img_ask_btn.click(analyze_image, inputs=[img_input, img_prompt], outputs=[img_output])

    scheduled_btn.click(open_scheduled, outputs=[sched_list_md] + all_views)
    sched_add_btn.click(add_schedule, inputs=[sched_text, sched_time], outputs=[sched_list_md, sched_text])

    customize_btn.click(open_customize, outputs=[custom_prompt_box] + all_views)
    save_custom_btn.click(save_personality, inputs=[custom_prompt_box], outputs=[custom_status])

    # Welcome screen send
    welcome_msg_box.submit(
        send_message,
        inputs=[welcome_msg_box, chatbot, current_chat_id],
        outputs=[welcome_msg_box, msg_box, chatbot, current_chat_id, history_list, welcome_view, chat_view],
    )
    welcome_send_btn.click(
        send_message,
        inputs=[welcome_msg_box, chatbot, current_chat_id],
        outputs=[welcome_msg_box, msg_box, chatbot, current_chat_id, history_list, welcome_view, chat_view],
    )

    # Active chat send
    msg_box.submit(
        send_message,
        inputs=[msg_box, chatbot, current_chat_id],
        outputs=[welcome_msg_box, msg_box, chatbot, current_chat_id, history_list, welcome_view, chat_view],
    )
    send_btn.click(
        send_message,
        inputs=[msg_box, chatbot, current_chat_id],
        outputs=[welcome_msg_box, msg_box, chatbot, current_chat_id, history_list, welcome_view, chat_view],
    )

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860)),
    css=custom_css,
)
