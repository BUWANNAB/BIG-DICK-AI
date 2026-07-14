<script setup>

import {
    ref,
    onMounted,
    watch
} from "vue"


const sessions = ref([])



const props = defineProps({

    refresh:{
        type:Number,
        default:0
    }

})



const emit = defineEmits([

    "select-session",

    "new-chat"

])



async function loadSessions(){


    const res = await fetch(

        "http://127.0.0.1:8000/api/sessions"

    )


    sessions.value =
        await res.json()



    console.log(
        "历史记录:",
        sessions.value
    )


}

async function deleteSession(id){


    await fetch(

        `http://127.0.0.1:8000/api/session/${id}`,

        {

            method:"DELETE"

        }

    )


    //重新加载列表

    loadSessions()


}

function selectSession(id){

    emit(
        "select-session",
        id
    )

}



function newChat(){

    emit(
        "new-chat"
    )

}



onMounted(()=>{

    loadSessions()

})



watch(

()=>props.refresh,

()=>{

    loadSessions()

}

)


</script>



<template>


<div class="sidebar">


<button

class="new-chat"

@click="newChat"

>

<span class="icon">
＋
</span>

新建聊天

</button>




<div class="title">

历史聊天

</div>




<div

class="item"

v-for="item in sessions"

:key="item.session_id"

>


<span

@click="selectSession(item.session_id)"

>

{{item.title}}

</span>



<button

@click.stop="deleteSession(item.session_id)"

>

🗑

</button>


</div>




</div>


</template>



<style scoped>


.sidebar{

width:280px;

height:100vh;

background:#202123;

color:white;

padding:15px;

}



.new-chat{

width:100%;

height:46px;

display:flex;

align-items:center;

justify-content:center;

gap:8px;


background:#343541;

border:1px solid #565869;

border-radius:10px;


color:white;

font-size:15px;


cursor:pointer;


transition:

all .2s ease;


}


.new-chat:hover{

background:#10a37f;

border-color:#10a37f;


transform:

translateY(-2px);


box-shadow:

0 8px 20px rgba(16,163,127,.25);


}



.new-chat:active{


transform:

scale(.96);


}



.icon{

font-size:20px;

}



.title{

margin-top:25px;

color:#aaa;

}



.item{


margin-top:10px;

padding:12px;


border-radius:10px;


cursor:pointer;


transition:

all .2s;


color:#ddd;


}



.item:hover{


background:#343541;


transform:

translateX(5px);


color:white;


}



.item:active{


transform:

scale(.98);


}


.item:hover{

background:#343541;

}



.bottom{

position:absolute;

bottom:20px;

}


.item{

display:flex;

justify-content:space-between;

align-items:center;

}


.item button{

background:none;

border:none;

cursor:pointer;

opacity:0;

transition:.2s;

}


.item:hover button{

opacity:1;

}


.item button:hover{

transform:scale(1.2);

}






</style>