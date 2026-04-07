const changetext = function(){
    document.querySelector('h1').innerHTML = 'CallBack Function'
}

const changeme = setTimeout(changetext, 2000);

clearTimeout()

document.querySelector('#stop').addEventListener('click', function(){
    clearTimeout(changeme)
    console.log('stopped');
    
})