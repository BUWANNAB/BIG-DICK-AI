<script setup>

import MarkdownIt from "markdown-it"


const md = new MarkdownIt()


defineProps({

  message:{
    type:Object,
    required:true
  }

})


</script>


<template>

<div
class="message"
:class="message.role"
>


<div class="avatar">

{{ message.role==="user" ? " " : " " }}

</div>


<div class="content"

v-html="md.render(message.content)"

>


</div>


</div>

</template>



<style scoped>

.message{

display:flex;

width:100%;

margin-bottom:25px;

}


.user{

justify-content:flex-end;

}



.assistant{

justify-content:flex-start;

}



.avatar{

font-size:30px;

margin:0 15px;

}



.content{

max-width:800px;

padding:15px 20px;

border-radius:15px;

line-height:1.7;

font-size:16px;

}



.user .content{

background:#10a37f;

color:white;

}



.assistant .content{

background:#444654;

color:#eee;

}

.message{


animation:

fadeIn .25s ease;


}



@keyframes fadeIn{


from{

opacity:0;

transform:
translateY(10px);

}


to{

opacity:1;

transform:
translateY(0);

}


}

</style>