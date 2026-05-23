from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Chat Route
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"].lower()

    # Bot Replies

    if "hello" in user_message or "hi" in user_message:

        bot_reply = "Hi 👋 How can I help you?"

    elif "what is ai" in user_message:

        bot_reply = """
Artificial Intelligence (AI) is a technology
that enables machines to think and learn like humans.
AI is used in chatbots, robots, and voice assistants.
It helps automate tasks and solve problems.
"""

    elif "cloud computing" in user_message:

        bot_reply = """
Cloud computing is the delivery of services like storage,
servers, databases, and software through the internet.
It allows users to access data and applications from anywhere.
Cloud computing reduces hardware and maintenance costs.
It provides flexibility, scalability, and better performance.
Businesses use cloud computing for data storage and hosting.
Examples of cloud platforms are AWS, Google Cloud, and Azure.
"""

    elif "python" in user_message:

        bot_reply = """
Python is a high-level programming language.
It is easy to learn and widely used.
Python is used in web development, AI, and data science.
"""

    elif "html" in user_message:

        bot_reply = """
HTML stands for HyperText Markup Language.
It is used to create web pages.
HTML structures the content of websites.
"""

    elif "bye" in user_message:

        bot_reply = "Goodbye 👋"

    else:

        bot_reply = "Sorry, I only answer limited questions."

    return jsonify({
        "reply": bot_reply
    })

# Run Flask
if __name__ == "__main__":
    app.run(debug=True)