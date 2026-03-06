from agent import app

initial_state = {
    "email_content": "My order hasn't arrived yet. It was supposed to be delivered yesterday.",
    "sender_email": "customer@gmail.com"
}

result = app.invoke(
    initial_state,
    config={"configurable": {"thread_id": "1"}}
)

print(result)