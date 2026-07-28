<script setup>


import {

ref,

onMounted,

onBeforeUnmount,

nextTick,

watch

} from "vue"



import MessageItem from "./MessageItem.vue"



const props = defineProps({

    sessionId:String

})



const emit = defineEmits([

"message-sent"

])



const messages = ref([])


const input = ref("")


const history = ref(null)



let ws=null





function connect(){


return new Promise((resolve,reject)=>{


ws=new WebSocket(

"ws://127.0.0.1:8000/api/ws/chat"

)



ws.onopen=()=>{

resolve()

}



ws.onmessage=(event)=>{


let last =
messages.value[
messages.value.length-1
]


if(
last &&
last.role==="assistant"
){

last.content += event.data

}


}



ws.onerror=reject



ws.onclose=()=>{

ws=null

}



})


}






async function send(){


if(!input.value.trim())

return



let text=input.value



if(
!ws ||
ws.readyState!==WebSocket.OPEN
){

await connect()

}





messages.value.push({

role:"user",

content:text

})




messages.value.push({

role:"assistant",

content:""

})




await nextTick()



ws.send(JSON.stringify({

message:text,

session_id:props.sessionId

}))



emit(
"message-sent"
)



input.value=""



}




async function loadHistory(){


const res=await fetch(

`http://127.0.0.1:8000/api/history/${props.sessionId}`

)



messages.value=await res.json()


}




watch(

()=>props.sessionId,

()=>{

loadHistory()

}

)




onMounted(()=>{


connect()


loadHistory()


})




onBeforeUnmount(()=>{


if(ws)

ws.close()


})



</script>




<template>


<div class="chat">


<div class="header">


BIGDK AI


<span>

Online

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





<div class="input-area">


<input

v-model="input"

@keyup.enter="send"

placeholder="输入消息..."

>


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


height:100%;


display:flex;


flex-direction:column;



background:

rgba(255,255,255,.65);



border-radius:30px;


overflow:hidden;


}



.header{


height:70px;


display:flex;


justify-content:center;


align-items:center;


gap:15px;


font-size:22px;


font-weight:700;


color:#ff4f91;


border-bottom:

1px solid #ffe0ec;


}



.header span{


font-size:13px;


color:#22c55e;


}



.history{


flex:1;


overflow:auto;


padding:30px;


}



.input-area{


padding:20px;


display:flex;


gap:15px;


}



input{


flex:1;


height:55px;


border:none;


border-radius:20px;


padding:0 20px;


background:white;


}



button{


width:100px;


border:none;


border-radius:20px;


background:#ff4f91;


color:white;


font-size:16px;


}


</style>