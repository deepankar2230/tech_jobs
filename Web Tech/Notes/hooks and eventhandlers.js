// react hooks--for using state values in a functional based component
// different types of react hooks
// 1.usestate
// 2.useeffect
// 3.usecontext
// 4.usereducer
// 5.usecallback
// 6.usememo
// 7.useref

// 1.usestate
// for storing the state values we are going to use use state hook

// import React, { useState } from 'react';

// const App = () => {
//     const[name,setname]=useState("vikas");
// // using second variable we can update the value
//     return (
//         <div>
//             <center>
//                 <h1>hello {name}</h1>
//             </center>
//         </div>
//     )
// }

// export default App;


// structuring
// import React, { useState } from 'react';

// const App = () => {
//     const [data,value]=useState({
//         name:"virat",
//         age:22,
//     });

//     return(
//         <div>
//             <center>
//                 <h1>name:{data.name}</h1>
//                 <h1>age:{data.age}</h1>
//             </center>
//         </div>
//     )
// }
// export default App;


//destructuring
// import React, { useState } from 'react';

// const App = () => {
//     const [data,value]=useState({
//         name:"virat",
//         age:22,
//     });
//     const {name,age}=data;              //destructing
//     return(
//         <div>
//             <center>
//                 <h1>name:{name}</h1>
//                 <h1>age:{age}</h1>
//             </center>
//         </div>
//     )
// }
// export default App;


//event handlers
//1.onclick event handle
//2.onchange event handler
//3.onsubmit event handler

//1.onclick event handle(click and action should be perfomed)
// import React from 'react';
// const ABC = () => {
//     return(
//         <div>
//             <center>
//                 <button onClick={()=>alert("hello world")}>clickme</button>
//             </center>
//         </div>
//     )
// }
// export default ABC;

//2.onchange event handler(change and action should be perfomed)
// import React, { useState } from 'react';
// const ABC = () => {
//     const [name,initialname]=useState("");
//     return(
//         <div>
//             <center>
//                 the name is :{name}<br></br>
//                 <input type="text" name="name" onChange={(e)=>initialname(e.target.value)}/>
//             </center>
//         </div>
//     )
// }
// export default ABC;

//3.onsubmit event handler(submit and action should be perfomed)
// import React, { useState } from 'react';
// const ABC = () =>{
//     const[name,initialname]=useState("");
//     return(
//         <div>
//             <center>
//                 <form>
//                     <label>e-mail</label><br/>
//                     <input type="text"/><br/>
//                     <label>password</label><br/>
//                     <input type="password"/><br/>
//                     <input type="submit" value="login"/>
//                 </form>
//             </center>
//         </div>
//     )
// }
// export default ABC;
