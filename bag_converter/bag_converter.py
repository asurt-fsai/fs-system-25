 from pathlib import Path
 from rosbags.highlevel import AnyReader
 from rosbags.typesys import Stores, get_typestore
 
 bagpath = Path('/home/ahmed/Bags/f1')
 
 typestore = get_typestore(Stores.ROS2_HUMBLE)
 
 with AnyReader([bagpath], default_typestore=typestore) as reader:
     connections = [x for x in reader.connections if x.topic == '/zed/zed_node/rgb/image_rect_color']
     for connection, timestamp, rawdata in reader.messages(connections=connections):
          msg = reader.deserialize(rawdata, connection.msgtype)
          print(msg.header.frame_id)