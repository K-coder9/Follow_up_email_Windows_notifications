import time 
from winotify import Notification,audio

toast = Notification(app_id="Internship Remainder",title = "Chaser email",msg = "Send a reminder email to: [name of company]",duration="short")
toast.set_audio(audio.Default,loop=False)
toast.add_actions(label="Draft the email",launch="https://www.geeksforgeeks.org/python/python-time-module/")
toast.show()