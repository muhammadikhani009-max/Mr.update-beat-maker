import glob, subprocess, sys, tempfile
import gradio as gr

def separate(song):
    if not song:
        raise gr.Error("Upload a song first")
    out = tempfile.mkdtemp()
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "--mp3", "-o", out, song], check=True)
    return (glob.glob(out + "/*/*/vocals.mp3")[0],
            glob.glob(out + "/*/*/no_vocals.mp3")[0])

gr.Interface(
    fn=separate,
    inputs=gr.Audio(type="filepath", label="Your song"),
    outputs=[gr.Audio(label="Voice"), gr.Audio(label="Instrumental")],
    title="Voice and instrumental separator",
).queue(max_size=5).launch()
