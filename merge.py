from moviepy import VideoFileClip, concatenate_videoclips

clips = [VideoFileClip(f"clip_{i}.mp4") for i in range(1, 7)]
final_video = concatenate_videoclips(clips, method="compose")
final_video.write_videofile("reel_base_video.mp4", fps=16, codec="libx264")
