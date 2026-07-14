<script setup>

import {
    ref,
    onMounted,
    onBeforeUnmount,
    nextTick
} from "vue"

import {
defineProps
} from "vue"


const props = defineProps({

    sessionId:{
        type:String,
        default:"001"
    }

})

const emit = defineEmits([
    "message-sent"
])


import {
watch
} from "vue"



watch(

()=>props.sessionId,

()=>{

loadHistory()

}

)

import MessageItem from "./MessageItem.vue"



const messages = ref([])

const input = ref("")

const history = ref(null)


let ws = null



// 建立 websocket

function connect(){


    return new Promise((resolve,reject)=>{


        ws = new WebSocket(
            "ws://127.0.0.1:8000/api/ws/chat"
        )



        ws.onopen = ()=>{


            console.log(
                "WebSocket connected"
            )


            resolve()

        }




        ws.onmessage = (event)=>{


            let last =
            messages.value[
                messages.value.length-1
            ]



            if(last &&
               last.role==="assistant"){

                last.content += event.data

            }



        }



        ws.onerror=(error)=>{


            console.log(
                "WebSocket error",
                error
            )


            reject(error)

        }



        ws.onclose=()=>{


            console.log(
                "WebSocket closed"
            )


            ws=null

        }



    })


}




// 发送消息

async function send(){


    if(!input.value.trim())
        return



    let text=input.value



    // 如果没有连接
    // 等待连接完成

    if(
        !ws ||
        ws.readyState !== WebSocket.OPEN
    ){

        await connect()

    }



    // 用户消息

    messages.value.push({

        role:"user",

        content:text

    })



    // AI占位

    messages.value.push({

        role:"assistant",

        content:""

    })



    await nextTick()


    // 发送给后端

    ws.send(

    JSON.stringify({

    message:text,

    session_id:props.sessionId

    })

    )

    emit(
    "message-sent"
)
 

    // 立即清空

    input.value=""


}

async function loadHistory(){


const res = await fetch(

`http://127.0.0.1:8000/api/history/${props.sessionId}`

)


messages.value =
await res.json()


}



onMounted(()=>{


    connect()


})



onBeforeUnmount(()=>{


    if(ws){

        ws.close()

    }


})



</script>



<template>


<div class="chat">



<div class="header">

 Demo0.01

<span>

llama3 · 在线

</span>


</div>




<div

class="history"

ref="history"

>


<MessageItem

v-for="(item,index) in messages"

:key="index"

:message="item"

/>


</div>





<div class="input">


<input


v-model="input"


@keyup.enter="send"


placeholder="输入消息..."


/>



<button

@click="send"

>

发送

</button>



</div>



</div>


</template>



<style scoped>


.chat{

height:100vh;

flex:1;

display:flex;

flex-direction:column;

background:#343541;

}



.header{

height:60px;

display:flex;

align-items:center;

justify-content:center;

color:white;

font-size:18px;

border-bottom:1px solid #444;

}



.header span{

margin-left:10px;

font-size:13px;

color:#10a37f;

}



.history{

flex:1;

overflow-y:auto;

padding:30px;

}



.input{

height:90px;

display:flex;

align-items:center;

padding:20px;

border-top:1px solid #444;

}



input{

flex:1;

height:55px;

background:#40414f;

border:none;

outline:none;

border-radius:12px;

padding:0 20px;

font-size:16px;

color:white;

}



button{


height:55px;


padding:0 30px;


background:#10a37f;


border:none;


border-radius:12px;


color:white;


font-size:16px;


cursor:pointer;


transition:.2s;


}



button:hover{


background:#12b886;


transform:

translateY(-2px);


box-shadow:

0 8px 20px rgba(16,163,127,.3);


}



button:active{


transform:

scale(.95);


}

input:focus{


box-shadow:

0 0 0 2px rgba(16,163,127,.5);


background:#454654;


}

</style>