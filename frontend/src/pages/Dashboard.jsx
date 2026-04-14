import React, { useEffect, useState } from 'react'
import API from '../services/api';

const Dashboard = () => {
    const [user, setUser] = useState(null);
    const [repo, setRepo] = useState([]);
    const [selectedRepo, setSelectedRepo] = useState("")
    const [projectName, setProjectName] = useState("")
    const [toast,setToast] = useState({
        show:false,
        message:"",
        type:"success"
    })
    // const [projects, setProjects] = useState([])
    // const [progressMap, setProgressMap] = useState({});
    // const [loadingMap, setLoadingMap] = useState({});
    // const [selectedPipeline, setSelectedPipeline] = useState(null);
    // const [showModal, setShowModal] = useState(false);
    // const [pollinId, setPollingId] = useState(null)
    // const [logs, setLogs] = useState([]);

    useEffect(() => {
        API.get("/auth/me").then((res) => setUser(res.data))
        API.get("/repos").then((res) => setRepo(res.data))
        // API.get("/projects").then((res) => setProjects(res.data))
    }, [])




    const CreateProject = async () => {
        try {

            let slectedRepo = repo.filter((r) => { return r.url === selectedRepo })

            let data = {
                // id : user?.id,
                project_name: projectName,
                repo_url: slectedRepo[0]?.url,
                repo_name: slectedRepo[0]?.full_name
            }
            const res = await API.post("/create-project", data)
            console.log(res.data)

            setToast({
                show:true,
                message:"🚀 Project Created successfully",
                type:"success"
            })

            setProjectName("")
            setSelectedRepo(null)

            setTimeout(()=>{
              setToast((prev)=>({...prev, show:false}))
            },3000)
        } catch (e) {
            console.log(e)
             setToast({
                show:true,
                message:"❌ Project Creation Failed",
                type:"error"
            })

             setTimeout(()=>{
              setToast((prev)=>({...prev, show:false}))
            },3000)
        }
    }

    // const detectProject = async (pid) => {
    //     try {
    //         const res = await API.post(`/pipeline/detect/${pid}`)
    //         console.log("project data : ", res.data)
    //         setSelectedPipeline(res.data);
    //         setShowModal(true);
    //         setLoadingMap(prev => ({ ...prev, [pid]: false }));
    //     } catch (e) {
    //         console.log(e)
    //     }
    // }


    // const startClone = async (project) => {

    //     setLoadingMap(prev => ({ ...prev, [project._id]: true }));

    //     const eventSource = new EventSource(
    //         `http://localhost:8000/pipeline/clone-progress?repo_url=${project.repo_url}&project_name=${project.project_name}`
    //     );

    //     eventSource.onmessage = (event) => {

    //         const percent = parseInt(event.data);

    //         setProgressMap(prev => ({ ...prev, [project._id]: percent }));

    //         if (percent === 100) {
    //             eventSource.close();
    //             detectProject(project._id);
    //         }
    //     };
    // };

    // const handleRunPipeline = async (project) => {

    //     const res = await API.get(`/pipeline/check-clone/${project.project_name}`);

    //     if (res.data.cloned) {
    //         detectProject(project._id);
    //     } else {
    //         startClone(project);
    //     }
    // };

    // const fetchPipeline = async (pid) => {
    //     const res = await API.get(`/pipeline/${pid}`)
    //     setSelectedPipeline(res.data)

    //     if (res.data.status === "success" || res.data.status === "failed") {
    //         clearInterval(pollinId)
    //     }
    // }

    // const fetchLogs = async (pipelineId) => {
    //     const res = await API.get(`/pipeline/logs/${pipelineId}`);
    //     console.log(res.data)
    //     setLogs(res.data)
    // }

    // const runPipeline = async (project) => {
    //     await API.post(`/pipeline/run/${project?.project_id}`)

    //     const id = setInterval(() => {
    //         fetchPipeline(project.project_id)
    //     }, 6000)

    //     setPollingId(id)
    //     fetchLogs(project?._id)
    // }

    return (
        <>
          {toast.show && (
        <div
            className={`px-6 py-3 rounded-xl shadow-2xl text-white font-semibold
            backdrop-blur-lg border
            transform transition-all duration-500
            animate-slideIn
            ${toast.type === "success"
                    ? "bg-green-500/20 border-green-400"
                    : "bg-red-500/20 border-red-400"
                }`}
        >
            {toast.message}
        </div>
    )}
            <div className='flex justify-center items-center h-[80vh]'>
                <div className="bg-white/10 backdrop-blur-xl p-10 rounded-2xl w-[500px] shadow-2xl">
                    <h2 className="text-2xl mb-6 font-semibold">
                        Run AI Pipeline
                    </h2>

                    <input
                        value={projectName}
                        onChange={(e) => {
                            setProjectName(e.target.value)
                        }}
                        placeholder="Project Name"
                        className="mb-3 w-full p-3"
                    />


                    <select

                        className="w-full p-3 rounded-lg bg-black/30 border border-gray-700 mb-4"
                        onChange={(e) => {
                            console.log()
                            setSelectedRepo(e.target.value)
                        }}
                    >
                        <option>Select Repository</option>

                        {repo.map(repo => (
                            <option key={repo.url} value={repo.url}>
                                {repo.name}
                            </option>
                        ))}
                    </select>
                    <button
                        onClick={CreateProject}
                        className="w-full bg-white text-black py-3 rounded-lg font-bold hover:scale-105 transition">
                        Create Project
                    </button>
                    {/* <button className="w-full bg-white text-black py-3 rounded-lg font-bold hover:scale-105 transition">
                        Run Pipeline
                    </button> */}

                </div>

            </div>

            {/* <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {projects.map((p) => (
                    <div
                        key={p._id}
                        className="bg-white/10 p-6 rounded-xl backdrop-blur-md shadow-lg"
                    >
                        <h2 className="text-xl font-bold">{p.project_name}</h2>

                        <p className="text-gray-400">{p.repo_name}</p>

                        {loadingMap[p._id] && (
                            <div className="mb-3">

                                <div className="w-full bg-gray-700 h-3 rounded-full">

                                    <div
                                        className="bg-green-500 h-3 rounded-full transition-all duration-300"
                                        style={{ width: `${progressMap[p._id] || 0}%` }}
                                    />

                                </div>

                                <p className="text-sm mt-1 text-center">
                                    Cloning... {progressMap[p._id] || 0}%
                                </p>

                            </div>
                        )}

                        <button
                            onClick={() => { handleRunPipeline(p) }}
                            className="w-full bg-white text-black py-3 rounded-lg font-bold hover:scale-105 transition">
                            Run Pipeline
                        </button>
                    </div>
                ))}
            </div> */}

            {/* {showModal && (
                <div className="fixed inset-0 bg-black/70 flex justify-center items-center z-50">

                    <div className="bg-zinc-900 w-[600px] rounded-2xl p-6 relative">

                        <button
                            onClick={() => setShowModal(false)}
                            className="absolute top-3 right-3 text-gray-400"
                        >
                            ✕
                        </button>

                        <h2 className="text-2xl font-bold mb-4">AI Pipeline</h2>

                 
                        <div className="mb-6">
                            <span className="text-gray-400 text-sm">Detected:</span>


                            <span className="ml-2 px-3 py-1 bg-green-500/20 text-green-400 rounded-full text-sm">
                                {selectedPipeline?.detected_type.type?.toUpperCase()}
                            </span>
                        </div>

                     
                        <div className="flex items-center justify-between mt-6 relative">

                            {selectedPipeline?.stage?.map((stage, i) => (

                                <div key={i} className="flex items-center w-full">

                              
                                    <div className="flex flex-col items-center relative z-10">

                                        <div className={`w-10 h-10 flex items-center justify-center rounded-full border-2
                    ${stage.status === "pending" && "border-gray-500"}
                    ${stage.status === "running" && "border-blue-400 animate-pulse"}
                    ${stage.status === "success" && "border-green-400 bg-green-400/20"}
                    ${stage.status === "failed" && "border-red-400 bg-red-400/20"}
                `}>

                                            {stage.status === "success" && "✔"}
                                            {stage.status === "failed" && "✖"}
                                            {stage.status === "running" && "⏳"}
                                        </div>

                                        <p className="text-xs mt-2 text-center">{stage.name}</p>

                                        <p className={`text-[10px]
                    ${stage.status === "pending" && "text-gray-400"}
                    ${stage.status === "running" && "text-blue-400"}
                    ${stage.status === "success" && "text-green-400"}
                    ${stage.status === "failed" && "text-red-400"}
                `}>
                                            {stage.status}
                                        </p>
                                    </div>

                                 
                                    {i !== selectedPipeline.stage.length - 1 && (
                                        <div className={`flex-1 h-[2px]
                    ${stage.status === "success" ? "bg-green-400" : "bg-gray-700"}
                `} />
                                    )}

                                </div>
                            ))}

                        </div>
                        <button
                            onClick={() => runPipeline(selectedPipeline)}
                            className="mt-6 w-full bg-blue-600 py-2 rounded-lg">
                            Run Pipeline
                        </button>

                    </div>

                    {
                        logs.map((log, i) => (
                            <div className="bg-black/40 p-4 rounded-lg mt-4">
                                <h3 className="font-bold">{log.stage_name}</h3>
                                <p className="text-sm text-gray-400">{log.status}</p>
                                {
                                    log.ai_insights.slow_step && (
                                        <p className="text-blue-400">
                                            Slow step
                                        </p>

                                    )

                                }

                                {
                                    log?.ai_insights?.suggestion && (
                                        <p className="text-green-400">
                                            {log?.ai_insights?.suggestion}
                                        </p>
                                    )
                                }
                            </div>
                        ))
                    }
                </div>
            )} */}

        </>
    )
}

export default Dashboard