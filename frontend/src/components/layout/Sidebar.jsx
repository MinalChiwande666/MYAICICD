import { NavLink } from "react-router-dom";

const Sidebar = ({ user }) => {
  
  const linkStyle =
    "block px-4 py-3 rounded-lg transition hover:bg-white/10";

  const activeStyle = "bg-white text-black font-semibold";

  return (
    <div className="w-64 h-screen flex flex-col justify-between bg-black/40 backdrop-blur-xl border-r border-gray-800 p-5">

      {/* TOP */}
      <div>
        <h1 className="text-2xl font-bold mb-10">AI CI/CD</h1>

        <nav className="space-y-3">

          <NavLink to="/dashboard" className={({ isActive }) =>
            `${linkStyle} ${isActive ? activeStyle : "text-white"}`
          }>
            🏠 Home
          </NavLink>

          <NavLink to="/projects" className={({ isActive }) =>
            `${linkStyle} ${isActive ? activeStyle : "text-white"}`
          }>
            📦 Projects
          </NavLink>

          <NavLink to="/pipelines" className={({ isActive }) =>
            `${linkStyle} ${isActive ? activeStyle : "text-white"}`
          }>
            ⚙ Pipelines
          </NavLink>

          <NavLink to="/logs" className={({ isActive }) =>
            `${linkStyle} ${isActive ? activeStyle : "text-white"}`
          }>
            📜 Logs
          </NavLink>

        </nav>
      </div>

      {/* BOTTOM USER PROFILE */}
      <div className="flex items-center gap-3 border-t border-gray-700 pt-4">

        <img
          src={user?.avatar}
          alt="user"
          className="w-10 h-10 rounded-full border"
        />

        <div className="overflow-hidden">
          <p className="text-sm font-semibold truncate">
            {user?.username || "User"}
          </p>
          {/* <p className="text-xs text-gray-400 truncate">
            {user?.email}
          </p> */}
        </div>

      </div>

    </div>
  );
};

export default Sidebar;