import asyncio
import argparse
import os
import sys
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation, AudioInterface, ConversationInitiationData

# Load environment variables from .env if present
load_dotenv()

class TextOnlyAudioInterface(AudioInterface):
    """
    A minimal AudioInterface that does not play audio.
    We use it because the SDK's Conversation class currently expects an AudioInterface.
    """
    def start(self, on_audio_data):
        pass

    def stop(self):
        pass

    def output(self, audio):
        pass

    def interrupt(self):
        """
        Handles interruption of audio playback.
        For text-only, no-op since no audio is played.
        """
        pass  # No-op for text-only interface

async def interact_with_agent(prompt, agent_id, api_key):
    client = ElevenLabs(api_key=api_key)
    
    conversation = Conversation(
        client=client,
        agent_id=agent_id,
        requires_auth=True,
        audio_interface=TextOnlyAudioInterface(),
        callback_agent_response=lambda response: print(f"\nAgent: {response}"),
    )

    try:
        conversation.start_session()
        
        # Wait for websocket to fully connect (critical)
        await asyncio.sleep(2.0)
        
        # Send text (now connected)
        conversation.send_user_message(prompt)
        
        # Wait for response
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=30.0)
        
    except RuntimeError as e:
        if "websocket not connected" in str(e):
            print("Connection failed - check agent auth/security settings.")
        else:
            raise
    finally:
        try:
            conversation.end_session()
        except:
            pass

def main():
    parser = argparse.ArgumentParser(description="Interact with an ElevenLabs Agent via command line.")
    parser.add_argument("prompt", help="The text prompt to send to the agent.")
    parser.add_argument("--agent-id", help="ElevenLabs Agent ID (or set ELEVENLABS_AGENT_ID env var)")
    parser.add_argument("--api-key", help="ElevenLabs API Key (or set ELEVENLABS_API_KEY env var)")

    args = parser.parse_args()

    agent_id = args.agent_id or os.getenv("ELEVENLABS_AGENT_ID")
    api_key = args.api_key or os.getenv("ELEVENLABS_API_KEY")

    if not agent_id:
        print("Error: Agent ID is required. Provide it via --agent-id or ELEVENLABS_AGENT_ID environment variable.")
        sys.exit(1)
    
    if not api_key:
        print("Error: API Key is required. Provide it via --api-key or ELEVENLABS_API_KEY environment variable.")
        sys.exit(1)

    asyncio.run(interact_with_agent(args.prompt, agent_id, api_key))

if __name__ == "__main__":
    main()
