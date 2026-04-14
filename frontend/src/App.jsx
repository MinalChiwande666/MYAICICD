import React, { useEffect } from 'react'
import API from './services/api'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Login from './pages/Login'
import AuthSuccess from './pages/AuthSuccess'
import Dashboard from './pages/Dashboard'
import MainLayout from './components/layout/MainLayout'
import ProjectPage from './pages/ProjectPage'
import PipelinePage from './pages/PipelinePage'
import LogsPage from './pages/LogsPage'
const App = () => {

  useEffect(() => {
    API.get("/").then(res => console.log(res.data))
  }, [])
  return (
    <BrowserRouter>
      <Routes>
        <Route path='/' element={<Login />} />
        <Route element={<MainLayout />}>
          <Route path='/auth-success' element={<AuthSuccess />} />
          <Route path='/dashboard' element={<Dashboard />} />
          <Route path='/projects' element={<ProjectPage />} />
          <Route path='/pipelines' element={<PipelinePage />} />
          <Route path='/logs' element={<LogsPage />} />
        <Route />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App