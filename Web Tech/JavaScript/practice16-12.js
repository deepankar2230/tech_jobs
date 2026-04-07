// function print_current_page() {
    // Call the window.print() method to initiate the printing of the current page
//     window.print();
// } 

// document.getElementById('me').addEventListener('click',)

const area_of_triangle = function area_of_triangle(l,b,h){
    s = (l+b+h)/2
    area = (s*(s-l)*(s-b)*(s-h))**0.5
    return area
}

console.log(area_of_triangle(5,3,6));

str = 'w3resource'
res = ''
for(let i = str.length-1;i>=0;i--){
    res += str[i]
}

console.log(res);
