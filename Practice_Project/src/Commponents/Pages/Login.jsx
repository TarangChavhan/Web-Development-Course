import { useState } from 'react'
import '../Style/login.css'
const Login = () => {
  const [UserData,setUserData] = useState()

  console.log(UserData)
  return (
    <div className="container">
      <div className='card'>
      <h1 className='LoginName'>Login Here...</h1>

      <input onChange={(event)=>setUserData({...UserData,username:event.target.value})}
      className="input" type="text" placeholder="Enter Username"></input>

      <input onChange={(event)=>setUserData({...UserData,password:event.target.value})}
      className="input" type="text" placeholder="Enter Password"></input>

      <p className="forgot">Forgot Password</p>
      <button><a href='/User'>Login</a></button>
      <p><a href="/register">Create New Account</a></p>
      </div>
    </div>
  )
}

export default Login