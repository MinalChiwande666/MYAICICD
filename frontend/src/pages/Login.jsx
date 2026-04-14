import React from 'react'
import { motion } from 'framer-motion'
const Login = () => {

    const login = () => {
    window.location.href = "http://localhost:8000/github/login";
  };
    return (
        <div className="h-screen flex items-center justify-center bg-gradient-to-br from-black via-gray-900 to-black">
            <motion.div
                initial={{ opacity: 0, y: 40 }}
                animate={{ opacity: 1, y: 0 }}
                className="bg-white/10 backdrop-blur-xl p-10 rounded-2xl shadow-2xl text-center w-[400px]"
            >
                <h1 className="text-3xl font-bold text-white mb-6">
                    AI CI/CD Platform
                </h1>

                <button
                    onClick={login}
                    className="bg-white text-black px-6 py-3 rounded-xl font-semibold hover:scale-105 transition"
                >
                    Login with GitHub
                </button>
            </motion.div>
        </div>
    )
}

export default Login