// import React from 'react';
// class Counter extends React.Component {
//     constructor(props) {
//         super(props);
//         this.state = {
//             count:0
//         };
//         console.log("constructor");
//     }

const { useContext, useReducer, useCallback, useMemo, useRef } = require("react")

//      componentDidMount() {
//         console.log("component mounted");
//      }
//      componentDidMount(prevProps, prevState){
//         console.log("component updated");
//      }
//       componentWillUnmount() {
//         console.log("component unmounted");

//       }
//     render() {
//         return(
//             <div>
//                 <h1>count:{this.state.count}</h1>
//                 <button onClick={()=>this.setState({count:this.state.count+2})}>increment</button>
//             </div>
//         );
//     }
// }
// export default Counter;

//useEffect------
// useContext------access the global data
// useReducer------mange comoplex state values
// useCallback------memorize functions
// useMemo---------memorized computed values
// useRef---------mutable values
