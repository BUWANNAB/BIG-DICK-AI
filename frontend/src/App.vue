<script setup>

import {
    ref
} from "vue"


import Sidebar from "./components/Sidebar.vue"
import ChatBox from "./components/ChatBox.vue"



const currentSession = ref(
    crypto.randomUUID()
)

const refreshHistory = ref(0)


function updateHistory(){

    refreshHistory.value++

}

function changeSession(id){

    currentSession.value=id

}



function newChat(){

    currentSession.value =
        crypto.randomUUID()

}



</script>



<template>


<div class="app">


<Sidebar

:refresh="refreshHistory"

@select-session="changeSession"

@new-chat="newChat"

/>


<ChatBox

:session-id="currentSession"

@message-sent="updateHistory"

/>



</div>


</template>


<style>

*{
 box-sizing:border-box;
}


html,
body,
#app{

width:100%;
height:100%;
margin:0;

}


.app{

width:100%;
height:100vh;

display:flex;

background:#343541;

overflow:hidden;

}


</style>