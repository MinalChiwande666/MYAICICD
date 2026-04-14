import React, {useEffect, useState} from 'react'
import { Outlet } from 'react-router-dom'
import Sidebar from './Sidebar'
import API from '../../services/api'
const MainLayout = () => {
  const [user,setUser] = useState(null)
  useEffect(()=>{
   API.get("/auth/me").then((res) => setUser(res.data))
  },[])
  return (
    <div className="flex min-h-screen bg-gradient-to-br from-black via-gray-900 to-black text-white">
      <Sidebar user={user}/>
      <div className="flex-1 p-8 overflow-y-auto">
        <Outlet/>
      </div>
    </div>
  )
}

export default MainLayout