import numpy as np,subprocess as sp
def ff(cmd):return sp.check_output(['ffmpeg','-v','error','-y']+cmd.split())
v='SCENA10_wideo_audio_v8.mp4'
a=np.frombuffer(ff('-i '+v+' -ac 2 -ar 48000 -f f32le -'),np.float32).reshape(-1,2)[:4974*2000].copy()
a[:35*48000]=np.frombuffer(ff('-i sound10.flac -f f32le -'),np.float32).reshape(-1,2)
a.astype('float32').tofile('mix10.raw')
# output -> source frame anchors, relative to each shot
maps={
840:[(23,21),(37,38),(76,77),(113,113)],
963:[(24,33),(35,44),(51,61)],
1332:[(16,14),(39,40)],
1388:[(3,5),(16,19)],
1415:[(47,51),(67,75),(79,83),(120,125)],
1583:[(28,26),(47,50),(66,76)],
1664:[(4,4),(17,19)],
1692:[(15,13),(27,27),(36,39),(57,70)],
2035:[(23,24),(26,27),(47,52),(50,53)],
2092:[(45,45),(64,63)],
2162:[(10,9),(24,28),(45,45),(51,49),(67,64),(77,71),(89,79),(99,95),(109,104)],
2428:[(79,78),(83,83),(103,105)],
2692:[(15,17),(36,39),(50,49)],
3364:[(18,20),(29,27),(34,31),(56,55)],
3430:[(5,6),(15,14)],
3458:[(4,3),(13,15),(24,30)],
3496:[(4,5),(15,18),(36,29),(43,46),(72,76),(79,87)],
3647:[(74,76),(78,80),(100,99)],
3767:[(61,62),(68,70),(93,91)],
4031:[(18,19),(23,22),(49,47),(57,56),(87,87),(95,95),(123,120)],
4166:[(4,5),(19,21)],
4195:[(6,7),(17,16)],
4221:[(6,8),(30,29),(39,40),(57,55),(69,68),(104,109),(118,119),(155,151),(163,162),(187,186)],
4540:[(16,19),(36,36)],
4590:[(49,46),(54,50),(94,98),(102,102)]}
bounds=[0,120,360,600,696,840,963,1114,1164,1332,1388,1415,1583,1664,1692,1795,1939,2035,2092,2162,2332,2428,2596,2692,2860,2956,3052,3172,3364,3430,3458,3496,3647,3767,3887,4031,4166,4195,4221,4444,4540,4590,4734,4830,4974]
with open('parts10.txt','w') as w:
 for l,r in zip(bounds,bounds[1:]):
  n=r-l;p='t10_%d.mp4'%l
  cmd='-ss %.8f -i %s -map 0:v -frames:v %d '%(l/24,v,n)
  if l in maps:
   z=np.frombuffer(ff(cmd+'-pix_fmt yuv420p -f rawvideo -'),np.uint8).reshape(n,-1)
   ids=np.interp(np.arange(n),*zip(*([(0,0)]+maps[l]+[(n-1,n-1)]))).round().astype(int)
   sp.run(('ffmpeg -v error -y -f rawvideo -s 854x480 -r 24 -pix_fmt yuv420p -i - -c:v libx264 -preset veryfast -crf 13 -video_track_timescale 12288 '+p).split(),input=z[ids].tobytes(),check=True)
  elif l==0:ff('-i opening10.mp4 -map 0:v -c copy '+p)
  elif l in (0,696):
   ff('-i '+('hall-v10' if not l else 'kitchen-v10')+'.mp4 -map 0:v -frames:v '+str(n)+' -c:v libx264 -preset veryfast -crf 13 -video_track_timescale 12288 '+p)
  else:ff(cmd+'-c:v copy '+p)
  print('file',p,file=w);print('duration',n/24,file=w)
ff('-f concat -safe 0 -i parts10.txt -f f32le -ar 48000 -ac 2 -i mix10.raw -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart SCENA10_v10.mp4')
ff('-i SCENA10_v10.mp4 -f null -')
