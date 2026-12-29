# Python Socket Chat Application with AI Bot

A simple real-time chat application built using Python Socket Programming and Multithreading. It allows multiple clients to communicate through a central server and includes a built-in chatbot that responds to user queries.

## 🚀 Features

- **Real-Time Messaging:** Communicate instantly using TCP sockets.
- **Multiple Clients:** Supports multiple users connected to the same server.
- **AI Chatbot:** Chat with a built-in chatbot using the `/ai` command.
- **Multithreading:** Handles multiple client connections simultaneously.
- **Nickname Support:** Users can join the chat with their own nicknames.
- **Join Notifications:** Notifies users when someone joins or leaves the chat.
- **Lightweight:** Built using Python's standard libraries without external dependencies.

## 🛠️ Technologies Used

- Python 3
- Socket Programming (TCP)
- Multithreading
- Basic Rule-Based Chatbot

## 📁 Project Structure

```text
python-chat-bot/
│
└── python_chat_app_project/
    ├── ai_bot.py
    ├── client.py
    ├── server.py
    ├── requirements.txt
    └── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/python-chat-bot.git
```

### 2. Navigate to the Project Directory

```bash
cd python-chat-bot/python_chat_app_project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

No external Python packages are required.

## ▶️ How to Run

### Step 1: Start the Server

Open a terminal and execute:

```bash
python server.py
```

The server will start listening on port `5555`.

### Step 2: Start the Client

Open another terminal and execute:

```bash
python client.py
```

Enter your preferred nickname when prompted.

### Step 3: Connect Multiple Users

Open additional terminals and run `client.py` in each one to connect multiple users to the chat server.

## 🤖 AI Chatbot Usage

The application includes a simple rule-based chatbot.

To interact with the chatbot, type:

```text
/ai your_message
```

**Examples:**

| Command | Chatbot Response |
|---|---|
| `/ai hello` | Hello! How can I help you today? |
| `/ai how are you` | I'm just code, but thanks for asking. |
| `/ai python` | Python is great for networking, AI, and automation. |
| `/ai bye` | Goodbye! |

The chatbot logic is implemented in `ai_bot.py`.

## 🧠 How It Works

1. The server creates a TCP socket and listens for incoming client connections.
2. Clients connect to the server and provide their nicknames.
3. The server manages connected clients using lists and threads.
4. Messages sent by users are broadcast to all connected clients.
5. Messages beginning with `/ai` are processed by the chatbot instead of being broadcast.
6. The chatbot generates a response based on predefined rules.

## 🔮 Future Improvements

- Integrate an actual AI API for intelligent conversations.
- Add private messaging between users.
- Implement user authentication.
- Add a graphical user interface (GUI).
- Store chat history in a database.
- Improve error handling and connection management.

## 👨‍💻 Author

**Your Name**

## 📄 License

This project is open-source and available for educational and learning purposes.
