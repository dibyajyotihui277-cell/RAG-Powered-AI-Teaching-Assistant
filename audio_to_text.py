import os
import whisper
import json

model = whisper.load_model("base")

for audio_file in os.listdir(("audios")):
    audio_number = audio_file.split("_")[0]
    audio_name = audio_file.split("_")[1].split(".mp3")[0].strip()
    
    result = model.transcribe(audio = f"audios/{audio_file}",
                            language = "hi", 
                            task = "translate",
                            word_timestamps=False)
    chunks = []
    for segment in result["segments"]:
        chunks.append({"audio Number" : audio_number, 
                    "audio Name" : audio_name,
                    "id" : segment["id"], 
                    "start" : segment["start"], 
                    "end" : segment["end"], 
                    "text" : segment["text"]})

    json_name = audio_file.replace(".mp3",".json")
    with open(f"{json_name}", "w") as f:
        json.dump(chunks , f)
    print(f"{json_name} saved")