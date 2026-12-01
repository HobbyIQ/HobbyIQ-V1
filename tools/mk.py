import json,sys
sys.path.insert(0,'.')
from content import REELS,CAROUSELS,GIVEAWAY
B="https://raw.githubusercontent.com/HobbyIQ/HobbyIQ-V1/social-media/ig/2026-12-week2/"
posts=[]
for r in REELS:
  info=dict(autoPublish=True,draft=False,descendants=[],firstCommentText="",hasNotReadNotes=False,
    media=[B+r['slug']+'.mp4'],mediaAltText=[r['alt']],providers=[{"network":"instagram"}],
    publicationDate={"dateTime":r['date'],"timezone":"America/New_York"},shortener=False,smartLinkData={"ids":[]},
    text=r['caption']+"\n\n"+GIVEAWAY+"\n\n"+r['tags'],videoCoverMilliseconds=1500,
    instagramData={"type":"REEL","showReelOnFeed":True,"isAiGenerated":False})
  posts.append((r['slug'],r['date'],info))
for c in CAROUSELS:
  n=len(c['slides'])
  info=dict(autoPublish=True,draft=False,descendants=[],firstCommentText="",hasNotReadNotes=False,
    media=[B+f"{c['slug']}-{i+1}.png" for i in range(n)],mediaAltText=[c['alt']]*n,providers=[{"network":"instagram"}],
    publicationDate={"dateTime":c['date'],"timezone":"America/New_York"},shortener=False,smartLinkData={"ids":[]},
    text=c['caption']+"\n\n"+GIVEAWAY+"\n\n"+c['tags'],
    instagramData={"type":"POST","isAiGenerated":False})
  posts.append((c['slug'],c['date'],info))
json.dump([{"slug":s,"date":d+"-05:00","info":json.dumps(i)} for s,d,i in posts],open('posts.json','w'),indent=1)
print(len(posts))
