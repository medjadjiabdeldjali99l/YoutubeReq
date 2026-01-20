from pytube import YouTube

url = "https://www.youtube.com/watch?v=yYaQA43q-R8"
yt = YouTube(url)
audio_stream = yt.streams.filter(only_audio=True).first()
audio_file = audio_stream.download(filename="video_audio.mp4")
