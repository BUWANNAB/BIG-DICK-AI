from fastapi import APIRouter, WebSocket

from database.db import SessionLocal
from database.models import Message, Session

from ai.llm import chat_with_ai


router = APIRouter()



@router.websocket("/ws/chat")
async def chat_socket(
    websocket: WebSocket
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



            # 创建会话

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

                db.add(new_session)

                db.commit()



            # 保存用户消息

            user_msg = Message(

                session_id=session_id,

                role="user",

                content=user_text

            )


            db.add(user_msg)

            db.commit()



            # 获取历史

            history = db.query(
                Message
            ).filter(

                Message.session_id == session_id

            ).order_by(

                Message.id

            ).all()



            messages = []


            for msg in history:

                messages.append({

                    "role": msg.role,

                    "content": msg.content

                })



            # 调用 DeepSeek

            reply = chat_with_ai(
                messages
            )



            # 流式返回（模拟）

            await websocket.send_text(
                reply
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