import React, { useState, useEffect } from 'react'
import API from '../services/api';
import ProjectCard from '../components/ProjectCard';
import PipelineModal from '../components/PipelineModal';
const ProjectPage = () => {

  const [projects, setProjects] = useState([])
  const [progressMap, setProgressMap] = useState({});
  const [loadingMap, setLoadingMap] = useState({});
  const [selectedPipeline, setSelectedPipeline] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [pollinId, setPollingId] = useState(null)
  const [logs, setLogs] = useState([]);


  useEffect(() => {

    // eslint-disable-next-line react-hooks/immutability
    fetchProjects()
  }, [])

  const fetchProjects = async () => {
    const res = await API.get("/projects")
    setProjects(res.data)
  }



  // const detectProject = async (pid) => {
  //   // alert(pid)
  //   try {
  //     const res = await API.post(`/pipeline/detect/${pid}`)

  //     setSelectedPipeline(res.data);
  //     console.log(res.data)
  //     // setShowModal(true);

  //   } catch (e) {
  //     console.log(e)
  //   }finally{
  //     setLoadingMap(prev => ({ ...prev, [pid]: false }));
  //   }
  //   }

  useEffect(() => {
    if (selectedPipeline) {
      setShowModal(true)
    }
  }, [selectedPipeline])

  const handleClone = async (project) => {
    console.log(project)
    updateProjectStatus(project?._id, "cloning")
    setProgressMap(prev => ({ ...prev, [project?._id]: 0 }));

    const eventSource = new EventSource(
      `http://localhost:8000/pipeline/clone-progress/${project?._id}`
    )

    eventSource.onmessage = (event) => {

      if (event.data === "error") {
        eventSource.close()
        alert("Cloning Failed")
        updateProjectStatus(project?._id, "failed")
        return
      }
      const percent = parseInt(event.data)
      if (!isNaN(percent)) {

        console.log("percentage :=>", percent)
        setProgressMap(prev => ({ ...prev, [project?._id]: percent }))

        if (percent === 100) {
          eventSource.close()
          updateProjectStatus(project?._id, "cloned")
          setTimeout(() => {
            fetchProjects();
          }, 2000);
        }
      }
    }
  }

  const updateProjectStatus = (id, status) => {
    setProjects(prev =>
      prev.map(p => p._id === id ? { ...p, clone_status: status } : p)
    )
  }

  const detectProject = async (pid) => {
    alert(pid)
    const res = await API.post(`/pipeline/detect/${pid}`)
    setSelectedPipeline(res.data)
  }

  useEffect(() => {
    if (selectedPipeline) setShowModal(true)
  }, [selectedPipeline])

  const handleRunPipeline = async (project) => {
    if (project.clone_status !== "cloned") return
    detectProject(project?._id)
  }
  // const startClone = async (project) => {

  //   setLoadingMap(prev => ({ ...prev, [project._id]: true }));

  //   const eventSource = new EventSource(
  //     `http://localhost:8000/pipeline/clone-progress?repo_url=${project.repo_url}&project_name=${project.project_name}`
  //   );

  //   eventSource.onmessage = (event) => {

  //     const percent = parseInt(event.data);

  //     setProgressMap(prev => ({ ...prev, [project._id]: percent }));

  //     if (percent === 100) {
  //       eventSource.close();
  //       detectProject(project._id);
  //     }
  //   };
  // };

  //  handleRunPipeline previous code
  // const handleRunPipeline = async (project) => {

  //   const res = await API.get(`/pipeline/check-clone/${project.project_name}`);
  //   console.log(res?.data)
  //   if (res.data.cloned) {
  //     detectProject(project._id);
  //     // print("test...............")
  //     console.log(res?.data)
  //   } else {
  //     console.log(res?.data)
  //     startClone(project);
  //   }
  // };

  const fetchPipeline = async (pid) => {
    const res = await API.get(`/pipeline/${pid}`)
    setSelectedPipeline(res.data)

    if (res.data.status === "success" || res.data.status === "failed") {
      clearInterval(pollinId)
    }
  }

  const fetchLogs = async (pipelineId) => {
    const res = await API.get(`/pipeline/logs/${pipelineId}`);
    console.log(res.data)
    setLogs(res.data)
  }

  const handleCloseModal = () => {
    setShowModal(false);
    setSelectedPipeline(null); // Ye line zaroori hai taaki modal wapas na khule
    if (pollinId) {
      clearInterval(pollinId); // Polling bhi band karo
      setPollingId(null);
    }
  };


  useEffect(() => {
    if (selectedPipeline) {
      setShowModal(true);
    } else {
      setShowModal(false);
    }
  }, [selectedPipeline]);

  const runPipeline = async (project) => {
    await API.post(`/pipeline/run/${project?.project_id}`)

    const id = setInterval(() => {
      fetchPipeline(project.project_id)
    }, 6000)

    setPollingId(id)
    fetchLogs(project?._id)
  }
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {projects.map((p) => (
        <ProjectCard
          key={p._id}
          project={p}
          loading={loadingMap[p._id]}
          progress={progressMap[p._id]}
          onClone={() => handleClone(p)}
          onRun={() => handleRunPipeline(p)}
        />
      ))}
      {
        showModal && selectedPipeline && (
          <PipelineModal
            pipeline={selectedPipeline}
            logs={logs}
            onClose={handleCloseModal}
            onRun={() => runPipeline(selectedPipeline)}
          />
        )
      }
    </div>
  )
}

export default ProjectPage