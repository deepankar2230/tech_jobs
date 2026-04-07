// synchromous code//
// console.log("start");
// function slowtask()
// {
//     for (let x=0;x<1000000000000;x++){}
// }
// slowtask();
// console.log("end");

// asynchromous code

console.log("start");
setTimeout(()=>{
    console.log("slow task completed");
},2000);
console.log("end");  

//call back function

// const varunannamarriage = {
//     date: "30-02-2025",
//     address:{
//         city:"hyd",
//         state:"telangana",
//     },
//     waitingforgiftpackage: function(flowers,fn){
//         console.log("preparing boquet using"+flowers);
//         return "completed";
//         fn("completed");
//     }
// }
// const result = varunannamarriage.waitingforgiftpackage("red roses",
//     function(msg){
//         console.log(msg);
//         console.log("will come to your home we will go");
//     }
//     );
//     console.log(result);
    // console.log("dressing");
   
// fastapi 
// async await


// flags
// writable
// comfigurable
// enumarable

// const person = {
//     name:"varun",
//     age:22,
//     marks:54
// }

// console.log(person);


const changetext = function(){
    document.querySelector('h1').innerHTML = 'CallBack Function'
}

const changeme = setTimeout(changetext, 2000);

clearTimeout()

document.querySelector('#stop').addEventListener('click', function(){
    clearTimeout(changeme)
    console.log('stopped');
    
})