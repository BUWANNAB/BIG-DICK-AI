from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.db import get_db
from database.models import Message

from ai.llm import chat_with_ai


router = APIRouter()



class ChatRequest(BaseModel):

    message:str

    session_id:str="default"



@router.post("/chat")
def chat(
    request:ChatRequest,
    db:Session=Depends(get_db)
):


    # 保存用户消息

    user_msg = Message(
        session_id=request.session_id,
        role="user",
        content=request.message
    )

    db.add(user_msg)


    # 查询历史

    history = db.query(
        Message
    ).filter(
        Message.session_id ==
        request.session_id
    ).all()



    messages=[]


    for item in history:

        messages.append(
            {
                "role":item.role,
                "content":item.content
            }
        )


    # 调AI

    reply = chat_with_ai(
        messages
    )


    # 保存AI回复

    ai_msg = Message(
        session_id=request.session_id,
        role="assistant",
        content=reply
    )


    db.add(ai_msg)

    db.commit()



    return {

        "reply":reply,

        "session_id":
        request.session_id
    }