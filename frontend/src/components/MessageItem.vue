<script setup>


import MarkdownIt from "markdown-it"



const md=new MarkdownIt({

breaks:true

})



defineProps({

message:Object

})


</script>




<template>


<div

class="message"

:class="message.role"

>


<img

class="avatar"

:src="

message.role==='assistant'

?

'/ai-avatar.svg'

:

'/user-avatar.svg'

"


/>





<div

class="content"

v-html="md.render(message.content)"

>


</div>



</div>


</template>




<style scoped>


.message{


display:flex;


margin-bottom:25px;


gap:15px;


}



.user{


flex-direction:row-reverse;


}



.avatar{


width:45px;


height:45px;


border-radius:50%;


object-fit:cover;


}



.content{


max-width:750px;


padding:18px 22px;


border-radius:22px;


line-height:1.7;


}



.assistant .content{


background:white;


color:#444;


}



.user .content{


background:#ff4f91;


color:white;


}



.content :deep(pre){


background:#20202a;


color:white;


padding:15px;


border-radius:15px;


overflow:auto;


}


</style>