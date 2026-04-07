// document.getElementById('me').addEventListener('click', function() {
//     alert('hello')
// })
// document.getElementById('me').addEventListener('click', function() {
//     alert('hello1')
// })

// const btn = document.getElementById('me')

// btn.onclick = function(){
//     console.log('button clicked');
    
// }
// btn.onclick = function(){
//     console.log('button clicked1');
    
// }

// btn.addEventListener('click', ()=>console.log('button clicked'));
// btn.addEventListener('click', ()=>console.log('second'));


// document.getElementById('me').addEventListener('click', function() {
//     console.log('hello2')
// })

// (function (params) {
//     console.log('hello world');
    
// })();

// function hof (a, b, task){
// let res=task(a,b);
// return res;
// };

// let add=hof(20,66, (x,y)=>x+y)
// console.log(add);


// console.log(hof(20,66));

var obj={
    user:'sundari',
    age:22,
    gender:'female',
    add:'odisha',
    pno:9966332255,
    email:'sundari@gmail.com'
}

console.log(Object(obj));

for(var i in obj){
    console.log(i);
    
}


for(var key in obj){
    console.log( obj[key]);
    
}

var arr = ['a', 'b', 'c', 'd', 'e']
var arr = 'hello'
for(var i of arr){
    console.log(i);
    
}

let arr = [1223]

