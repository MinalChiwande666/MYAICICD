import React from 'react'

const PipelineModal = ({ pipeline, logs, onClose, onRun }) => {

  console.log(pipeline)
  return (
    <div className="fixed inset-0 bg-black/70 flex justify-center items-center z-50">

      <div className="bg-zinc-900 w-[600px] rounded-2xl p-6 relative">

        <button
          onClick={onClose}
          className="absolute top-3 right-3 text-gray-400"
        >
          ✕
        </button>

        <h2 className="text-2xl font-bold mb-4">AI Pipeline</h2>

        {/* AI DETECTED TYPE */}

        <div className="mb-6">
          <span className="text-gray-400 text-sm">Detected:</span>


          <span className="ml-2 px-3 py-1 bg-green-500/20 text-green-400 rounded-full text-sm">
            {pipeline?.detected_type.type?.toUpperCase()}
          </span>
        </div>

        {/* STAGES */}

        <div className="flex items-center justify-between mt-6 relative">

          {pipeline?.stage?.map((stage, i) => (

            <div key={i} className="flex items-center w-full">

              {/* STAGE BOX */}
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

              {/* CONNECTOR LINE */}
              {i !== pipeline.stage.length - 1 && (
                <div className={`flex-1 h-[2px]
                    ${stage.status === "success" ? "bg-green-400" : "bg-gray-700"}
                `} />
              )}

            </div>
          ))}

        </div>
        <button
          onClick={onRun}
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
  )
}

export default PipelineModal