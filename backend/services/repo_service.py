import os
import subprocess
import time
TMP_DIR = "temp_repos"
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# TEMP_DIR = os.path.join(BASE_DIR, "temp_repos")
def clone_repo(repo_url, project_name):
    print("Repo URL : ",repo_url)
    path = f"{TMP_DIR}/{project_name}"

    if os.path.exists(path):
        return path
    
    subprocess.run(["git", "clone", repo_url, path])
    return path

# def clone_repo(repo_url: str, project_name: str):

#     # repo_name = repo_url.split("/")[-1].replace(".git", "")
#     # owner = repo_url.split("/")[-2]

#     clone_path = os.path.join(TEMP_DIR, project_name)

#     if os.path.exists(clone_path):
#         return clone_path

#     os.makedirs(os.path.dirname(clone_path), exist_ok=True)

#     subprocess.run(["git", "clone", repo_url, clone_path])

#     return clone_path


def clone_repo(repo_url: str, project_name: str):

    clone_path = os.path.join(TMP_DIR, project_name)

    if os.path.exists(clone_path) and os.listdir(clone_path):
        return clone_path

    subprocess.run(
        ["git", "clone", repo_url, clone_path],
        check=True
    )

    return clone_path

# def clone_with_progress(repo_url, project_name):

#     path = f"{TMP_DIR}/{project_name}"

#     if os.path.exists(path):
#         yield "data:100\n\n"
#         return

#     process = subprocess.Popen(
#         ["git", "clone", "--progress", repo_url, path],
#         stderr=subprocess.PIPE,
#         text=True
#     )
#     # last_percent = 0

#     # for line in process.stderr:
#     #     if "%" in line:
#     #         percent = int(line.split("%")[0].split()[-1])

#     #         for p in range(last_percent, percent, 2):
#     #             yield f"data:{p}\n\n"
#     #             time.sleep(0.88)
            
#     #         last_percent = percent
#     #         yield f"data:{percent}\n\n"
#     # yield "data:100\n\n"
    
#     for line in process.stderr:

#         if "%" in line:
#             percent = line.split("%")[0].split()[-1]
#             yield f"data:{percent}\n\n"

#     yield "data:100\n\n"
#     time.sleep(0.2)

# ================== ye baad me return laga lena agar code work nahi kiya to

# def clone_with_progress(repo_url, project_name):
#     path = f"{TMP_DIR}/{project_name}"
#     if os.path.exists(path):
#         yield "data:100\n\n"
#         return

#     # --progress flag zaroori hai
#     process = subprocess.Popen(
#         ["git", "clone", "--progress", repo_url, path],
#         stderr=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         text=True,
#         bufsize=1  # Line buffering
#     )

#     buffer = ""
#     while True:
#         # Ek-ek character read karenge kyunki Git \r bhejta hai \n nahi
#         char = process.stderr.read(1)
#         if not char and process.poll() is not None:
#             break
        
#         buffer += char
#         if char in ['\r', '\n']:
#             if '%' in buffer:
#                 # Example line: "Receiving objects:  15% (12/80)"
#                 try:
#                     parts = buffer.split('%')[0].split()
#                     if parts:
#                         percent = parts[-1].strip()
#                         if percent.isdigit():
#                             yield f"data:{percent}\n\n"
#                 except:
#                     pass
#             buffer = "" # Reset buffer after finding progress

#     yield "data:100\n\n"


# def clone_with_progress(repo_url, project_name):
#     path = f"{TMP_DIR}/{project_name}"
    
#     # Check if already exists
#     if os.path.exists(path) and os.listdir(path):
#         yield "data:100\n\n"
#         return

#     process = subprocess.Popen(
#         ["git", "clone", "--progress", repo_url, path],
#         stderr=subprocess.PIPE,
#         text=True,
#         bufsize=1,
#         universal_newlines=True
#     )

#     buffer = ""
#     while True:
#         # read(1) block ho sakta hai agar git output na de, isliye poll check zaroori hai
#         char = process.stderr.read(1)
        
#         if not char:
#             if process.poll() is not None: # Process khatam ho gaya
#                 break
#             continue

#         buffer += char
#         if char in ['\r', '\n']:
#             if '%' in buffer:
#                 try:
#                     # 'Receiving objects:  15%' -> '15'
#                     content = buffer.split('%')[0].strip().split()[-1]
#                     if content.isdigit():
#                         yield f"data:{content}\n\n"
#                 except:
#                     pass
#             buffer = ""

#     # Ensure final state
#     if process.returncode == 0:
#         yield "data:100\n\n"
#     else:
#         yield "data:error\n\n"

import os
import subprocess

# def clone_with_progress(repo_url, project_name):
#     path = f"{TMP_DIR}/{project_name}"
#     if os.path.exists(path) and os.listdir(path):
#         yield "data:100\n\n"
#         return

#     process = subprocess.Popen(
#         ["git", "clone", "--progress", repo_url, path],
#         stderr=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         bufsize=0 # No buffering
#     )

#     while True:
#         # Git stderr mein progress bhejta hai
#         line = process.stderr.readline() # line by line read karega
#         if not line and process.poll() is not None:
#             break
        
#         decoded_line = line.decode('utf-8', errors='replace')
#         if '%' in decoded_line:
#             try:
#                 # String parsing for percentage
#                 parts = decoded_line.split('%')[0].strip().split()
#                 if parts:
#                     percent = parts[-1]
#                     if percent.isdigit():
#                         yield f"data:{percent}\n\n"
#             except:
#                 pass

#     if process.returncode == 0:
#    
#      yield "data:100\n\n"


def clone_with_progress(repo_url, project_name):
    # Folder create karlo agar nahi hai
    if not os.path.exists(TMP_DIR):
        os.makedirs(TMP_DIR)

    path = os.path.join(TMP_DIR, project_name)
    
    if os.path.exists(path) and os.listdir(path):
        yield "data:100\n\n"
        return

    # Git progress ko stderr mein bhejta hai
    # GIT_TERMINAL_PROMPT=0 se agar private repo hai toh turant fail hoga, hang nahi
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"

    process = subprocess.Popen(
        ["git", "clone", "--progress", repo_url, path],
        stderr=subprocess.PIPE,
        text=True,
        bufsize=0, # No buffering
        env=env
    )

    try:
        buffer = ""
        while True:
            # Ek ek char read karenge kyunki git \r use karta hai
            char = process.stderr.read(1)
            
            if not char:
                if process.poll() is not None:
                    break
                continue

            if char == '\r' or char == '\n':
                if '%' in buffer:
                    try:
                        # Parsing: "Receiving objects:  15% (12/80)"
                        percent = buffer.split('%')[0].strip().split()[-1]
                        if percent.isdigit():
                            yield f"data:{percent}\n\n"
                    except:
                        pass
                buffer = "" # Reset buffer
            else:
                buffer += char
    finally:
        if process.poll() is None:
            process.terminate()

    if process.returncode == 0:
        yield "data:100\n\n"
    else:
        yield "data:error\n\n"

# def clone_with_progress(repo_url, project_name):
#     path = f"{TMP_DIR}/{project_name}"
    
#     if os.path.exists(path) and os.listdir(path):
#         yield "data:100\n\n"
#         return

#     # --progress flag zaroori hai
#     process = subprocess.Popen(
#         ["git", "clone", "--progress", repo_url, path],
#         stderr=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         text=True,
#         bufsize=1
#     )

#     try:
#         while True:
#             # line by line read karo
#             line = process.stderr.readline()
            
#             if not line:
#                 if process.poll() is not None: # Process khatam ho gaya
#                     break
#                 continue

#             if "%" in line:
#                 try:
#                     # Git output: "Receiving objects:  15% (12/80)"
#                     parts = line.split('%')[0].strip().split()
#                     if parts:
#                         percent = parts[-1]
#                         if percent.isdigit():
#                             yield f"data:{percent}\n\n"
#                 except Exception:
#                     pass
#     finally:
#         # Safety ke liye process kill karo agar loop se bahar aaye
#         if process.poll() is None:
#             process.terminate()
        
#     if process.returncode == 0:
#         yield "data:100\n\n"
#     else:
#         yield "data:error\n\n"