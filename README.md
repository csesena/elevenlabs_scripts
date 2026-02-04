# ElevenLabs Agent CLI Interaction

A lightweight Python script to interact with [ElevenLabs Conversational AI Agents](https://elevenlabs.io/docs/conversational-ai/overview) via the command line using text.

## Features

- **Text-to-Text Interaction**: Send a text prompt and receive the agent's response in your terminal.
- **WebSocket Driven**: Uses the official ElevenLabs SDK for real-time communication.
- **Simple Configuration**: Supports environment variables and command-line arguments.

## Prerequisites

- **Python 3.9+**
- **ElevenLabs API Key**: Found in your [ElevenLabs Profile](https://elevenlabs.io/app/settings/api-keys).
- **ElevenLabs Agent ID**: Create an agent in the ElevenLabs dashboard and copy its ID.

## Installation

1.  **Clone the repository** (or copy the files):
    ```bash
    git clone <your-repo-url>
    cd elevenlabs_scripts
    ```

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Using Command Line Arguments

You can pass the API key and Agent ID directly:

```bash
python interact_agent.py "Hello, what's the capital of Spain?" --api-key YOUR_API_KEY --agent-id YOUR_AGENT_ID
```

### Using Environment Variables

For convenience, you can set environment variables:

```bash
export ELEVENLABS_API_KEY='your_api_key'
export ELEVENLABS_AGENT_ID='your_agent_id'

python interact_agent.py "What is the capital of France?"
```

Alternatively, you can create a `.env` file in the same directory:

```env
ELEVENLABS_API_KEY=your_api_key
ELEVENLABS_AGENT_ID=your_agent_id
```

## How it Works

The script uses the `Conversation` class from the `elevenlabs` SDK. It implements a custom `AudioInterface` that ignores audio output, allowing for a pure text-based interaction. The script:
1.  Connects to the ElevenLabs WebSocket.
2.  Sends your message as a user message.
3.  Listens for the agent's response.
4.  Closes the session gracefully.

## Troubleshooting

- **WebSocket Connection Failed**: Ensure your Agent's "Security" settings in the ElevenLabs dashboard allow for the type of authentication you are using (e.g., "Requires Auth" should be toggled on if using an API key).
- **Timeout**: If the agent takes too long to respond, the script might time out. You can adjust the `timeout` value in `interact_agent.py`.
