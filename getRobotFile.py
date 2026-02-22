import sys
import urllib.request
import io

ascii= """ 
███╗   ███╗ ██████╗ ███████╗███████╗██████╗  ██████╗ ████████╗
████╗ ████║██╔═══██╗██╔════╝██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝
██╔████╔██║██║   ██║███████╗█████╗  ██████╔╝██║   ██║   ██║   
██║╚██╔╝██║██║   ██║╚════██║██╔══╝  ██╔══██╗██║   ██║   ██║   
██║ ╚═╝ ██║╚██████╔╝███████║███████╗██████╔╝╚██████╔╝   ██║   
╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚══════╝╚═════╝  ╚═════╝    ╚═╝   
"""

def getRobots(url):
  if url.endswith("/"):
    path=url
  else:
    path=url+"/"
  if url.endswith("/"):
    path=url
  else: 
     path=url+"/"
  requestingData = urllib.request.urlopen(path + "robots.txt", data=None)
  data = io.TextIOWrapper(requestingData, encoding="utf 8")
  return data.read()
try:
 print (ascii+"\n\t\t\t[ Made by Moise ]")
 site=input ("Entrez l'url\n>>>>")
 print (getRobots(site))
except KeyboardInterrupt:
 sys.exit()
