import edge_tts
import asyncio


async def generate_voice(
        text,
        output="voice.mp3"
):

    communicate = edge_tts.Communicate(
        text,
        "zh-CN-XiaoxiaoNeural"
    )


    await communicate.save(
        output
    )



def text_to_voice(text):

    asyncio.run(
        generate_voice(text)
    )


    return "voice.mp3"