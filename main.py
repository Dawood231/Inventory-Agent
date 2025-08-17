import chainlit as cl
from inventory_agent import agent_response

@cl.on_chat_start
async def on_chat_start():
    cl.user_session.set("history", [])
    await cl.Message(
        content="Hello! I am a Invertory Manage Agent. How may I help you today?").send()

@cl.on_message
async def handle_message(message: cl.Message):

    history = cl.user_session.get("history")
    history.append({
        "role": "user",
        "content": message.content
    })

    msg = cl.Message(content="")
    await msg.send()

    full_response = ""
    async for chunk in agent_response(history):
        full_response += chunk
        await msg.stream_token(chunk)

    await msg.update()

    history.append({
        "role": "assistant",
        "content": full_response
    })
    cl.user_session.set("history", history)