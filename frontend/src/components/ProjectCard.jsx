import React from 'react'
import API from '../services/api'

const ProjectCard = ({project, loading, progress, onClone, onRun}) => {

  console.log("progress check in card : ", progress)
  // const handleCloneClick = async(id)=>{
  //   try {
  //      const res = await API.post(`/pipeline/clone/${id}`)
  //      console.log(res.data)
  //     alert(id)
  //   } catch (e) {
  //      console.log(e)
  //   }
  // }

  const renderCloneButton = ()=>{
    if(project.clone_status === "cloning"){
      return (
        <div className="mb-3">
          <div className="w-full bg-gray-700 h-3 rounded-full">
            <div className="bg-green-500 h-3 rounded-full transition-all duration-700 ease-out" style={{width: `${Number(progress) || 0}%`}}></div>
            <p className="text-sm mt-1 text-center">
              Cloning... {Math.floor(progress || 0)}%
            </p>
          </div>
        </div>
      )   
    }
    if(project?.clone_status === "cloned"){
      return (
        <button 
        onClick={onRun}
        className="w-full bg-green-500 text-black py-3 rounded-lg font-bold hover:scale-105 transition">
          Create Pipeline
        </button>
      )
    }
    
      return(
        <button 
        onClick={onClone}
        className="absolute top-4 right-4 p-2 rounded-full bg-white/20 hover:bg-white/30">
          <span className='w-5 h-5 text-white'>⚙️</span>
        </button>
      )
  }

  return (
    <div
          
          className="relative bg-white/10 p-6 rounded-xl backdrop-blur-md shadow-lg"
        >
          {/* <button onClick={()=>{handleCloneClick(project?._id)}} className="absolute top-4 right-4 p-2 rounded-full cursor-pointer bg-white/20 hover:bg-white/30">
            <span className='w-5 h-5 text-white'>⚙️</span>
          </button> */}
          <h2 className="text-xl font-bold">{project.project_name}</h2>

          <p className="text-gray-400">{project.repo_name}</p>

          {renderCloneButton()}

          {/* {loading && (
            <div className="mb-3">

              <div className="w-full bg-gray-700 h-3 rounded-full">

                <div
                  className="bg-green-500 h-3 rounded-full transition-all duration-300"
                  style={{ width: `${progress || 0}%` }}
                />

              </div>

              <p className="text-sm mt-1 text-center">
                Cloning... {progress || 0}%
              </p>

            </div>
          )} */}

          {/* <button
            onClick={onRun}
            className="w-full bg-white text-black py-3 rounded-lg font-bold hover:scale-105 transition">
            Create Pipeline
          </button> */}
        </div>
  )
}

export default ProjectCard