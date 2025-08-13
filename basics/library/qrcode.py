# import pyqrcode
# youtube_url="http://youtube.com/watch?v=bNE0McvOH2k"
# video_qr=pyqrcode.create(youtube_url)
# video_qr.svg('video1.svg',scale=15)



import pyqrcode
f=open("jithu.txt","r")
data=f.read()
message_qr=pyqrcode.create(data)
message_qr.svg('detail.svg')



# import pyqrcode
# message="hello"
# message_qr=pyqrcode.create(message)
# message_qr.svg('message.svg',scale=15)
