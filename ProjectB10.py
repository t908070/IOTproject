import pafy
import vlc
import time
import urllib.request
import random
import re
import cv2
import mediapipe
from collections import Counter
import numpy as np
import subprocess
from module import findnameoflandmark,findpostion,speak
import speech_recognition as sr
from gtts import gTTS
import os


r=sr.Recognizer()
cap = cv2.VideoCapture(0)
s= 2
url=""
Instance = vlc.Instance("prefer-insecure")
player = Instance.media_player_new()
def p():
   with sr.Microphone(device_index = 2, sample_rate = 48000) as source:
      print("Please wait. Calibrating microphone...")
      #listen for 1 seconds and create the ambient noise energy level
      r.adjust_for_ambient_noise(source, duration=1)
      # r.energy_threshold = 4000
      print("Say something!")
      audio=r.listen(source)
      print("Google Speech Recognition thinks you said:")
      results = r.recognize_google(audio, language='en-US')  
      html = urllib.request.urlopen("http://www.youtube.com/results?search_query="+str(results.replace(' ', '_')))
      video_ids = re.findall(r"watch\?v=(\S{11})" , html.read().decode())
      num = random.randint(0,5)
      url = "https://www.youtube.com/watch?v=" + video_ids[num]
      print(url)
      video = pafy.new(url)
      best = video.getbest()
      playurl = best.url
      Media = Instance.media_new(playurl)
      Media.get_mrl()
      player.set_media(Media)
      player.play()
  

while True:

     if s%2==0:
      p()
      tip=[8,12,16,20]
      tipname=[8,12,16,20]
      fingers=[]
      finger=[]
      s+=1 
     ret, frame = cap.read()
     #flipped = cv2.flip(frame, flipCode = -1)
     frame1 = cv2.resize(frame, (640, 480))

     
     a=findpostion(frame1)
     b=findnameoflandmark(frame1)
   
     if len(b and a)!=0:
        finger=[]
        if a[0][1:] < a[4][1:]: 
           finger.append(1)
           
           
           #My Additions
           
           #volume = 100
           #command = ["amixer", "sset", "Master", "{}%".format(volume)]
           #subprocess.Popen(command)
           
                      
        else:
           finger.append(0)     
        
        
        
        fingers=[] 
        for id in range(0,4):
            if a[tip[id]][2:] < a[tip[id]-2][2:]:
               
               
               
               if a[tip[2]] < a[tip[2]-2]:
                   kit.servo[0].angle = 50
               
                   
               
               
               fingers.append(1)
    
            else:
               fingers.append(0)
               
              
     x=np.array(a)
     
     #print(x[8,1])
               
     x=fingers + finger
     c=Counter(x)
     up=c[1]
     down=c[0]

     cv2.imshow("Frame", frame1);
     key = cv2.waitKey(1) & 0xFF
     
     
     if up == 4:
       if not player.is_playing(): 
          player.play()
        
         
     if up == 3:
      if player.is_playing():
         player.pause()

  
        
     
     if up == 2:
           
        volume = 100
        command = ["amixer", "sset", "Master", "{}%".format(volume)]
        subprocess.Popen(command)
     
     if up == 1:
      try:
        volume= a[8][1]/640*100
        command = ["amixer", "sset", "Master", "{}%".format(volume)]
        subprocess.Popen(command)
        time.sleep(3)    
      except:
        o=0
     
     if up == 5:
      player.stop()
      cv2.destroyAllWindows()
      s+=1

