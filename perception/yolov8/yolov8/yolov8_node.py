#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from ultralytics import YOLO
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from tf_helper.StatusPublisher import StatusPublisher
from asurt_msgs.msg import BoundingBoxes, BoundingBox, ConeImg, ConeImgArray

class Yolov8Node(Node):

    def __init__(self):
        
        super().__init__("yolov8_node")
        self.get_logger().info("STARTING YOLOV8 NODE")

        self.status_pub = StatusPublisher("status/yolov8_node", self)
        self.status_pub.starting()
        self.status_pub.ready()
        self.create_timer(0.01, self.status_pub.running)

        #declaring params
        self.declare_parameters(
            namespace='',
            parameters=[
                ('/zed/zed_node/rgb/image_rect_color', rclpy.Parameter.Type.STRING), #change to camera/camera_interface for camera interface
                ('/yolov8/detections', rclpy.Parameter.Type.STRING),
                ('/yolov8/cropped_detections', rclpy.Parameter.Type.STRING),
                ('/yolov8/model_path', rclpy.Parameter.Type.STRING)
            ]
        )

        self.img_subscriber = None
        self.bboxes_publisher = None
        self.cropped_bboxes_publisher = None

        self.bridge = None
        
        self.detector = None

        self.start()

    def start(self):
        self.get_logger().info("started")
        #fetch parameters from launch file
        #camera_feed_topic = self.get_parameter('/camera_interface/camera_feed').get_parameter_value().string_value #use for actual camera(untested yet)
        camera_feed_topic = self.get_parameter('/zed/zed_node/rgb/image_rect_color').get_parameter_value().string_value 
        self.get_logger().info("got cam params")
        detections_topic = self.get_parameter('/yolov8/detections').get_parameter_value().string_value
        self.get_logger().info("detections params")
        cropped_detections_topic = self.get_parameter('/yolov8/cropped_detections').get_parameter_value().string_value
        self.get_logger().info("cropped params")
        MODEL_PATH = self.get_parameter('/yolov8/model_path').get_parameter_value().string_value
        self.get_logger().info("loaded model")

        #define subscriber & publisher
        self.img_subscriber = self.create_subscription(Image, camera_feed_topic, self.callback_yolo, 10)
        self.get_logger().info("sub")
        self.bboxes_publisher = self.create_publisher(BoundingBoxes, detections_topic, 10)
        self.get_logger().info("pub1")
        self.cropped_bboxes_publisher = self.create_publisher(ConeImgArray, cropped_detections_topic, 10) 
        self.get_logger().info("pub2")

        #define CvBridge
        self.bridge = CvBridge()
        #define model
        self.detector = YOLO(MODEL_PATH)
        self.status_pub.ready()
        self.status_timer = self.create_timer(0.01, self.status_pub.running) 

    def processBboxes(self, boxes, frame_id):
        detections = BoundingBoxes()
        detections.view_id = frame_id
        detections.object_count = len(boxes)
        detections.bounding_boxes = [] 

        for idx, box in enumerate(boxes):
            detection = BoundingBox()
            detection.probability = float(box.conf[0])

            detection.xmin = int(box.xyxy[0][0])
            detection.ymin = int(box.xyxy[0][1])
            detection.xmax = int(box.xyxy[0][2])
            detection.ymax = int(box.xyxy[0][3])
            detection.x_center = int(box.xywh[0][0])
            detection.y_center = int(box.xywh[0][1])
            detection.width = int(box.xywh[0][2])
            detection.height = int(box.xywh[0][3])

            detection.detection_id = idx
            detection.track_id = 0

            class_id = int(box.cls[0])  # Get YOLO class ID

            # Assign Landmark.type based on YOLO class ID
            if class_id == 0:
                detection.type = 0  # BLUE_CONE
                self.get_logger().info(f"Class {class_id} -> BLUE_CONE")
            elif class_id == 1:
                detection.type = 1  # YELLOW_CONE
                self.get_logger().info(f"Class {class_id} -> YELLOW_CONE")
            elif class_id == 2:
                detection.type = 2  # ORANGE_CONE
                self.get_logger().info(f"Class {class_id} -> ORANGE_CONE")
            elif class_id == 3:
                detection.type = 3  # LARGE_CONE
                self.get_logger().info(f"Class {class_id} -> LARGE_CONE")
            else:
                detection.type = 4  # CONE_TYPE_UNKNOWN
                self.get_logger().warn(f"Unknown class {class_id}, assigning CONE_TYPE_UNKNOWN")

            detections.bounding_boxes.append(detection)  

        return detections



    def cropBboxes(self, img, boxes, frame_id):
        
        cropped_detections = ConeImgArray()
        self.get_logger().info(f"Frame ID: {frame_id}")  # Check value

        #cropped_detections.view_id = int(frame_id)
        cropped_detections.view_id = frame_id
        cropped_detections.object_count = len(boxes)
        cropped_detections.imgs = []

        for idx, box in enumerate(boxes):

            cropped_detection = ConeImg()

            cropped_detection.detection_id = idx
            cropped_detection.rows = box.shape[0]
            cropped_detection.cols = box.shape[1]

            xmin = int(box.xyxy[0][0])
            ymin = int(box.xyxy[0][1])
            xmax = int(box.xyxy[0][2])
            ymax = int(box.xyxy[0][3])
            
            cropped_img = img[ymin:ymax, xmin:xmax]
            cropped_detection.img = self.bridge.cv2_to_imgmsg(cropped_img, encoding="bgr8")

            cropped_detections.imgs.append(cropped_detection) 

        return cropped_detections

    def callback_yolo(self, msg: Image):
        self.get_logger().info("reached ms1")

        # Convert ROS Image message to OpenCV image
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")

        # Process the image through YOLO
        try:
            result = self.detector(cv_image)[0]

            if len(result) > 0:
                self.get_logger().info("Detected Objects:")

                boxes = result.boxes.cpu().numpy()

                for box in boxes:
                    class_id = int(box.cls[0])  # Get YOLO class ID
                    conf = float(box.conf[0])  # Get confidence
                    self.get_logger().info(f"Detected: Class {class_id} with confidence {conf}")

                # Process bounding boxes
                processed_results = self.processBboxes(boxes, msg.header.frame_id)
                cropped_bboxes = self.cropBboxes(cv_image, boxes, msg.header.frame_id)

                # Publish bounding boxes
                self.bboxes_publisher.publish(processed_results)
                self.cropped_bboxes_publisher.publish(cropped_bboxes)

                self.get_logger().info('Published processed results')

            else:
                self.get_logger().info("No objects detected")

        except Exception as e:
            self.get_logger().error(f'Failed to process image: {e}')


def main(args=None):

    rclpy.init(args=args)
    node = Yolov8Node()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("Caught KeyboardInterrupt, shutting down.")
    except Exception as e:
        print(f"Caught exception: {e}") # Handle other exceptions
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()