# convert the videos into mp3
import os # os helps python to interact with : folders , files , system paths
import subprocess # subprocess is used when Python needs to run: terminal commands , CMD commands , external software/programs


files = os.listdir("videos") # This reads all files inside the videos folder
print(files)

for file in files:
    file_number = file.split("#")[1].split(" ")[0]
    file_name = file.split("#")[0].split("-")[0].strip()
    print(f"File Number = {file_number} & file name is = {file_name}")
    subprocess.run(["ffmpeg" , "-i" , f"videos/{file}" , f"audios/{file_number}_{file_name}.mp3"]) # It converts our videos into audios