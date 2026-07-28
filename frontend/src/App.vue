<script setup>

import { ref } from "vue"

import Sidebar from "./components/Sidebar.vue"
import ChatBox from "./components/ChatBox.vue"
import DigitalHuman from "./components/DigitalHuman.vue"



const sessionId = crypto.randomUUID
  ? crypto.randomUUID()
  : Date.now().toString() + Math.random().toString(36).substring(2)


const refreshHistory = ref(0)



function updateHistory(){

    refreshHistory.value++

}



function changeSession(id){

    currentSession.value = id

}



function newChat(){

    currentSession.value =
        crypto.randomUUID()

}



</script>



<template>


<div class="app">


<!-- 背景光效 -->

<div class="bg bg1"></div>

<div class="bg bg2"></div>




<!-- 左侧 -->

<Sidebar

:refresh="refreshHistory"

@select-session="changeSession"

@new-chat="newChat"

/>





<!-- 中间聊天 -->

<main class="workspace">


<ChatBox

:session-id="currentSession"

@message-sent="updateHistory"

/>


</main>





<!-- 右侧AI区域 -->


<div class="human-panel">


<DigitalHuman/>


</div>



</div>


</template>





<style scoped>


.app{


width:100%;


height:100vh;



display:flex;



overflow:hidden;



position:relative;




background:


linear-gradient(

135deg,

#fff3f8,

#ffe5ef

);



}



/* 中间聊天 */


.workspace{


flex:1;



height:100%;



padding:25px;



min-width:600px;



z-index:2;



}



/* 右侧数字人 */


.human-panel{


width:320px;



height:100%;



padding:


25px 25px 25px 0;



z-index:2;



}





/* 背景 */


.bg{


position:absolute;


border-radius:50%;


filter:blur(100px);


opacity:.4;


pointer-events:none;


}



.bg1{


width:400px;


height:400px;



background:#ff8fc7;



top:-150px;



left:-100px;



}



.bg2{


width:350px;


height:350px;



background:#ffcce1;



right:-100px;



bottom:-100px;



}




</style>