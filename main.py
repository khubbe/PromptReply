import gradio as gr

# Core logic function
def generate_reply(user_input, tone):
    base_response = {
        "friendly": "Hey there! Thanks for reaching out. ",
        "formal": "Greetings. Thank you for your message. ",
        "apologetic": "We sincerely apologize for the inconvenience. "
    }

    user_input_lower = user_input.lower()

    # Smart keyword logic
    if "refund" in user_input_lower:
        return base_response[tone] + "We’d be happy to process your refund. Please provide your order number."

    elif "cancel" in user_input_lower or "unsubscribe" in user_input_lower:
        return base_response[tone] + "Your cancellation request is received. Please confirm your account details."

    elif "where is my order" in user_input_lower or "track" in user_input_lower or "delivery" in user_input_lower:
        return base_response[tone] + "You can track your order through your email or account dashboard. Let us know if you need help!"

    else:
        return base_response[tone] + "Thank you for your message. We’ll get back to you shortly with a suitable response."

# Gradio UI
iface = gr.Interface(
    fn=generate_reply,
    inputs=[
        gr.Textbox(lines=3, placeholder="Type customer message here...", label="Customer Message"),
        gr.Radio(["friendly", "formal", "apologetic"], label="Select Tone")
    ],
    outputs="text",
    title="🤖 AI Prompt Reply Generator",
    description="This tool generates a professional reply based on customer message & tone preference.",
    theme="default"
)

iface.launch()
