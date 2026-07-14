# AI Digital Human Platform

基于大语言模型的 AI 数字人交互平台。

实现本地大模型聊天、实时通信、聊天记忆管理，为后续语音交互和数字人驱动提供基础架构。


## 功能特点

- Vue3 前端交互界面
- FastAPI 后端服务
- WebSocket 实时聊天
- Ollama 本地大模型
- SQLite 聊天记忆
- 多会话管理
- 历史聊天加载
- ChatGPT 风格 UI


## 技术栈


### Frontend

- Vue3
- Vite
- JavaScript
- CSS


### Backend

- FastAPI
- WebSocket
- SQLAlchemy
- SQLite


### AI

- Ollama
- llama3


## 项目结构



## 运行方式


### 1. 启动 Ollama

安装 Ollama 后：

```bash
ollama run llama3


2. 启动后端


cd backend

pip install -r requirements.txt

uvicorn main:app --reload







3. 启动前端

cd frontend

npm install

npm run dev


后续计划
Whisper语音输入
TTS语音输出
Live2D数字人
用户系统
Docker部署