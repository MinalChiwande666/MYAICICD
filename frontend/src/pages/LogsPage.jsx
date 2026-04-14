import React from 'react'

const LogsPage = () => {
  // const [logs, setLogs] = useState([])
  // const bottomref = useRef(null)
  // const pipeline_id = "6997edfab4237170c4ad2d5e"

  // useEffect(()=>{
  //   const eventSource = new EventSource(
  //     `http://127.0.0.1:8000/pipeline/logs/stream/${pipeline_id}`
  //   )

  //   eventSource.onmessage = (event)=>{
  //     const newLogs = JSON.parse(event.data)
  //     console.log(newLogs, "new logd")
  //     setLogs(prev => [...prev, ...newLogs])
  //   }

  //   return ()=> eventSource.close()
  // },[pipeline_id])

  // useEffect(()=>{
  //  bottomref.current?.scrollIntoView({behavior: "smooth"})
  // },[logs])

 
  return (
    <></>
    // <div className="p-6 h-[90vh] overflow-y-auto">
    //    <h1 className="text-2xl font-bold mb-4">
    //      {
    //       logs.map((log,i)=>(
    //         <div className="bg-black/40 p-4 rounded-lg mb-3">
    //           <div className='flex justify-between'>
               
    //           </div>
    //         </div>
    //       ))
    //      }
    //    </h1>
    // </div>
  )
}

export default LogsPage