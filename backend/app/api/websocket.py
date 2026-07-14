from fastapi import APIRouter, WebSocket

import requests
import json


from database.db import SessionLocal

from database.models import Message, Session



router = APIRouter()



OLLAMA_URL = (
    "http://localhost:11434/api/chat"
)


MODEL="llama3"




@router.websocket(
    "/ws/chat"
)
async def chat_socket(
    websocket:WebSocket
):


    await websocket.accept()



    db = SessionLocal()



    try:


        while True:



            data = await websocket.receive_json()



            user_text = data["message"]


            session_id = data.get(
                "session_id",
                "001"
            )



            # 创建聊天会话

            exist = db.query(
                Session
            ).filter(

                Session.session_id == session_id

            ).first()



            if not exist:


                new_session = Session(

                    session_id=session_id,

                    title=user_text[:20]

                )


                db.add(
                    new_session
                )


                db.commit()




            # 保存用户消息


            user_msg = Message(

                session_id=session_id,

                role="user",

                content=user_text

            )


            db.add(
                user_msg
            )

            db.commit()



            # 获取历史

            history = db.query(
                Message
            ).filter(

                Message.session_id==session_id

            ).order_by(

                Message.id

            ).all()



            messages=[]



            for msg in history:

                messages.append({

                    "role":msg.role,

                    "content":msg.content

                })




            response=requests.post(

                OLLAMA_URL,

                json={

                    "model":MODEL,

                    "messages":messages,

                    "stream":True

                },

                stream=True

            )



            reply=""



            for line in response.iter_lines():

                if not line:

                    continue



                chunk=json.loads(

                    line.decode()

                )



                text = chunk.get(
                    "message",
                    {}
                ).get(
                    "content",
                    ""
                )



                if text:


                    reply += text


                    await websocket.send_text(
                        text
                    )



            # 保存AI回复


            ai_msg = Message(

                session_id=session_id,

                role="assistant",

                content=reply

            )


            db.add(ai_msg)

            db.commit()



    finally:

        db.close()