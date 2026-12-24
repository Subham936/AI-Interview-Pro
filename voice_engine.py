
import asyncio
import os
import edge_tts

VOICE = "en-US-AriaNeural"


async def create_voice(text, output_path):

    communicator = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="+0%"
    )

    await communicator.save(output_path)


def generate_speech(text, output_path="assets/interviewer.mp3"):

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    asyncio.run(create_voice(text, output_path))

    return output_path
