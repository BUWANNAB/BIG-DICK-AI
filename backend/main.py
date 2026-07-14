from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from app.api.chat import router as chat_router
from app.api.websocket import router as ws_router


from database.db import SessionLocal, engine
from database.models import Base, Message, Session



app = FastAPI(
    title="AI Digital Human Platform",
    version="1.0"
)



# 创建数据库表

Base.metadata.create_all(
    bind=engine
)



# CORS

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

)



# 注册接口

app.include_router(
    chat_router,
    prefix="/api"
)



app.include_router(
    ws_router,
    prefix="/api"
)



@app.get("/")
def root():

    return {

        "status":"running",

        "project":"AI Digital Human"

    }



# =========================
# 获取聊天记录
# =========================


@app.get(
    "/api/history/{session_id}"
)
def get_history(session_id:str):

    db = SessionLocal()


    try:


        messages = db.query(
            Message
        ).filter(

            Message.session_id == session_id

        ).order_by(

            Message.id

        ).all()



        return [

            {

                "role":msg.role,

                "content":msg.content

            }

            for msg in messages

        ]


    finally:

        db.close()



# =========================
# 获取聊天列表
# =========================


@app.get(
    "/api/sessions"
)
def get_sessions():

    db = SessionLocal()


    try:


        sessions = db.query(
            Session
        ).order_by(

            Session.id.desc()

        ).all()



        return [

            {

                "session_id":item.session_id,

                "title":item.title

            }

            for item in sessions

        ]




    finally:

        db.close()


@app.delete("/api/session/{session_id}")
def delete_session(session_id:str):

    db = SessionLocal()

    try:

        # 删除消息
        db.query(
            Message
        ).filter(
            Message.session_id == session_id
        ).delete()


        # 删除会话
        db.query(
            Session
        ).filter(
            Session.session_id == session_id
        ).delete()


        db.commit()


        return {
            "message":"删除成功"
        }


    finally:

        db.close()