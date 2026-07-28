<template>


<div class="human">


<div class="avatar-box">


<img

src="/digital-human.png"

/>


</div>



<h2>

BIGDK AI

</h2>



<p>

智能助手

</p>




<div class="status">

在线运行

</div>



</div>



</template>




<style scoped>


.human{


height:100%;


background:

rgba(255,255,255,.65);



backdrop-filter:

blur(20px);



border-radius:30px;



display:flex;


flex-direction:column;


align-items:center;


justify-content:center;



box-shadow:

0 20px 50px rgba(255,100,150,.15);


}



.avatar-box{


width:160px;


height:160px;


border-radius:50%;


overflow:hidden;


}



.avatar-box img{


width:100%;


height:100%;


object-fit:cover;


}



h2{


margin-top:25px;


color:#ff4f91;


}



p{


color:#999;


}



.status{


margin-top:20px;


padding:8px 25px;


border-radius:20px;


background:#ffe5ef;


color:#ff4f91;


}


</style>