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


    sessions.value = await res.json()


}





async function deleteSession(id){


    await fetch(

        `http://127.0.0.1:8000/api/session/${id}`,

        {

            method:"DELETE"

        }

    )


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



<div class="brand">


<img

src="/logo.svg"

class="logo"

/>



<div>


<h2>

BIGDK AI

</h2>


<p>

AI Assistant

</p>


</div>


</div>





<button

class="new-chat"

@click="newChat"

>


<span>

+

</span>


新建聊天


</button>





<div class="title">


历史聊天


</div>





<div class="sessions">


<div


class="item"


v-for="item in sessions"


:key="item.session_id"



>


<div

class="name"

@click="selectSession(item.session_id)"

>


{{item.title || "新的聊天"}}


</div>




<button

@click.stop="deleteSession(item.session_id)"

>

删除

</button>



</div>


</div>





<div class="profile">


<img

src="/user-avatar.svg"

/>


<div>


<p>

BIGDK User

</p>


<span>

AI Member

</span>


</div>



</div>




</div>


</template>





<style scoped>


.sidebar{


width:280px;


height:100%;


padding:25px 18px;


position:relative;


z-index:3;



background:

rgba(255,255,255,.65);



backdrop-filter:

blur(20px);



border-right:

1px solid rgba(255,120,170,.2);


}



.brand{


display:flex;


align-items:center;


gap:12px;


margin-bottom:30px;


}



.logo{


width:48px;


height:48px;


border-radius:14px;


object-fit:cover;


}



h2{


margin:0;


color:#ff4f91;


font-size:24px;


}



.brand p{


margin:3px 0;


font-size:12px;


color:#999;


}




.new-chat{


width:100%;


height:48px;



border:none;


border-radius:18px;



background:

linear-gradient(

135deg,

#ff7db5,

#ff4f91

);



color:white;


font-size:16px;


font-weight:600;


}



.new-chat span{


font-size:25px;


}




.title{


margin:30px 0 15px;


color:#999;


font-size:14px;


}





.item{


display:flex;


justify-content:space-between;


align-items:center;



padding:12px 15px;


margin-bottom:10px;



border-radius:15px;


transition:.25s;


}



.item:hover{


background:#ffe4ef;


}





.name{


flex:1;


cursor:pointer;


overflow:hidden;


white-space:nowrap;


text-overflow:ellipsis;


}





.item button{


border:none;


background:none;


color:#ff4f91;


opacity:0;


}



.item:hover button{


opacity:1;


}





.profile{


position:absolute;


bottom:25px;


left:18px;


right:18px;



padding:12px;


display:flex;


gap:12px;


align-items:center;



background:white;


border-radius:20px;


}



.profile img{


width:40px;


height:40px;


border-radius:50%;


}



.profile p{


margin:0;


}



.profile span{


font-size:12px;


color:#999;


}


</style>