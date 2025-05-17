'''import pyzed.sl as sl

# Initialize camera
init_params = sl.InitParameters()
init_params.camera_resolution = sl.RESOLUTION.HD720

zed = sl.Camera()
status = zed.open(init_params)

if status != sl.ERROR_CODE.SUCCESS:
    print("Failed to open ZED camera:", status)
    exit(1)

calib = zed.get_camera_information().camera_configuration.calibration_parameters
left_cam = calib.left_cam

print("=== ZED 2i Intrinsic Parameters ===")
print(f"fx: {left_cam.fx}")
print(f"fy: {left_cam.fy}")
print(f"cx: {left_cam.cx}")
print(f"cy: {left_cam.cy}")

zed.close()'''
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo


class CameraInfoPrinter(Node):
    def __init__(self):
        super().__init__('camera_info_printer')
        
        self.subscription = self.create_subscription(
            CameraInfo,
            '/zed/zed_node/left/camera_info',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        fx = msg.k[0]
        fy = msg.k[4]
        cx = msg.k[2]
        cy = msg.k[5]

        print("Camera Intrinsics:")
        print(f"  fx: {fx}")
        print(f"  fy: {fy}")
        print(f"  cx: {cx}")
        print(f"  cy: {cy}")

        # Shutdown after getting the info once
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = CameraInfoPrinter()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
