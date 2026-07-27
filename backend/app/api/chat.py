from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.db import get_db
from database.models import Message

from ai.llm import chat_with_ai


router = APIRouter()


class ChatRequest(BaseModel):

    message: str

    session_id: str = "default"



@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    # =========================
    # 1. 保存用户消息
    # =========================

    user_msg = Message(
        session_id=request.session_id,
        role="user",
        content=request.message
    )

    db.add(user_msg)

    # 立即刷新，让下面查询能看到这条消息
    db.flush()



    # =========================
    # 2. 查询聊天历史
    # =========================

    history = db.query(
        Message
    ).filter(
        Message.session_id == request.session_id
    ).order_by(
        Message.id
    ).all()



    messages = []


    for item in history:

        messages.append(
            {
                "role": item.role,
                "content": item.content
            }
        )



    # =========================
    # 3. 调用 DeepSeek / LLM
    # =========================

    reply = chat_with_ai(
        messages
    )



    # =========================
    # 4. 保存 AI 回复
    # =========================

    ai_msg = Message(
        session_id=request.session_id,
        role="assistant",
        content=reply
    )


    db.add(ai_msg)

    db.commit()



    # =========================
    # 5. 返回结果
    # =========================

    return {

        "reply": reply,

        "session_id": request.session_id
    }