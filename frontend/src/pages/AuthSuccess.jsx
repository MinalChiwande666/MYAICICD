import React, {useEffect} from 'react'
import { useNavigate } from 'react-router-dom'
const AuthSuccess = () => {
    const navigate = useNavigate()
   useEffect(()=>{
    const token = new URLSearchParams(window.location.search).get('token')
    localStorage.setItem("token", JSON.stringify(token))
    console.log(token)
    setTimeout(()=>{
        navigate("/dashboard")
    },5000)
   },[navigate])
  return (
    <div>AuthSuccess</div>
  )
}

export default AuthSuccess