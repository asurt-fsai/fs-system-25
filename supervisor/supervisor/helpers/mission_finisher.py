#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32, Bool, Int16
from eufs_msgs.msg import CanState
from .missionLauncher import AMIToConfig
import time

'''
Mission indicator

uint16 ami_state

uint16 AMI_NOT_SELECTED=10
uint16 AMI_ACCELERATION=11
uint16 AMI_SKIDPAD=12
uint16 AMI_AUTOCROSS=13
uint16 AMI_TRACK_DRIVE=14
uint16 AMI_AUTONOMOUS_DEMO=15
uint16 AMI_ADS_INSPECTION=16
uint16 AMI_ADS_EBS=17
uint16 AMI_DDT_INSPECTION_A=18
uint16 AMI_DDT_INSPECTION_B=19
uint16 AMI_JOYSTICK=20
uint16 AMI_MANUAL=21

'''

class MissionFinisher(Node):
    def __init__(self):
        super().__init__('mission_finisher')

        self.get_logger().info('Mission Finisher Node has started.')
        
        self.declare_parameter('/slam/distance', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/slam/loopClosure', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/perception/isOrangeCone', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/sleepTime', rclpy.Parameter.Type.DOUBLE)
        self.declare_parameter('/finisher/is_finished', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/acceleration_distance', rclpy.Parameter.Type.DOUBLE)
        self.declare_parameter('/skidpad_finisher', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/perception/isSmallOrangeCone', rclpy.Parameter.Type.STRING)
        self.declare_parameter('/supervisor/loopClosureCount', rclpy.Parameter.Type.STRING)
        self.mission_selected = None
        self.loopClosureCount = 0
        self.orangeConeCount = 0

        #self.declare_parameter('/ros_can/can_state', rclpy.Parameter.Type.STRING)
        #rosCanStateTopic = self.get_parameter("/ros_can/can_state").get_parameter_value().string_value
        self.subscription = self.create_subscription(
            CanState,
            '/ros_can/state',
            self.canStateCallback,
            10
        )
        
        

    def canStateCallback(self, msg: String):

        self.slamDistanceTopic = self.get_parameter("/slam/distance").get_parameter_value().string_value
        self.loopClosureTopic = self.get_parameter("/slam/loopClosure").get_parameter_value().string_value
        self.isOrangeConeTopic = self.get_parameter("/perception/isOrangeCone").get_parameter_value().string_value
        self.sleepTime = self.get_parameter("/sleepTime").get_parameter_value().double_value
        self.missionFinisherTopic = self.get_parameter("/finisher/is_finished").get_parameter_value().string_value
        self.acceleration_distance = self.get_parameter("/acceleration_distance").get_parameter_value().double_value
        self.skidpadFinisherTopic = self.get_parameter("/skidpad_finisher").get_parameter_value().string_value
        self.isSmallOrangeConeTopic = self.get_parameter("/perception/isSmallOrangeCone").get_parameter_value().string_value
        self.loopClosureCountTopic = self.get_parameter('/supervisor/loopClosureCount').get_parameter_value().string_value

        self.mission_finisher_pub = self.create_publisher(Bool, self.missionFinisherTopic, 10)
        self.loop_closure_pub = self.create_publisher(Int16, self.loopClosureCountTopic, 10)

        
        self.mission_selected = msg.ami_state
        
        self.get_logger().info(" \U0001f3af mission = " + str(self.mission_selected) ) 

        if(str(self.mission_selected)  == '11'):
            self.acceleration_mission()
        elif(str(self.mission_selected) == '12'):    
            self.skidpad_mission()
        elif(str(self.mission_selected)  == '13'):
            self.autocross_mission()
        elif(str(self.mission_selected)  == '14'):
            self.trackdrive_mission()
        else:
            self.get_logger().info("mission unknown " )  




    def acceleration_mission(self): 
        self.get_logger().info("mission acceleration selected " )  

        self.distanceSub = self.create_subscription(
            Float64,
            self.slamDistanceTopic,
            self.acceleration_distance_callback,
            10
        )


    def skidpad_mission(self): 
        self.get_logger().info("mission skidpad selected " ) 

        self.skidpadfinisherSub = self.create_subscription(
            Bool,
            self.skidpadFinisherTopic,
            self.skidpad_callback,
            10
        )

    def autocross_mission(self): 
        self.get_logger().info("mission autocross selected " )  

        self.orangeConeSub = self.create_subscription(
            Bool,
            self.isOrangeConeTopic,
            self.orangeCone_callback,
            10
        )

        self.loopClosureSub = self.create_subscription(
            Bool,
            self.loopClosureTopic,            
            self.loopClosure_autocross_callback,
            10
        )

    def trackdrive_mission(self):    
        self.get_logger().info("mission trackdrive selected " )  

        self.orangeConeSub = self.create_subscription(
            Bool,
            self.isOrangeConeTopic,
            self.orangeCone_callback,
            10
        )
        self.loopClosureSub = self.create_subscription(
            Bool,
            self.loopClosureTopic,            
            self.loopClosure_trackdrive_callback,
            10
        )
        

    def listener_callback(self, msg):
        self.get_logger().info(f'Received mission status: "{msg.data}"')
        if msg.data.lower() == 'completed':
            self.get_logger().info('\U0001f3af Mission complete! Finishing up...')
            # Add shutdown logic, service calls, or publishing to another topic here
            # For example:
            # self.publisher_.publish(String(data="Mission finished."))
            # Or shutdown
            rclpy.shutdown()


    def skidpad_callback(self, msg: Bool):

        if msg.data == True:
            self.get_logger().info("🏁 skidpad mission DONE")
            self.mission_finisher_pub.publish(Bool(data=True))
            self.get_logger().info("Finishing mission...")
        else:
            self.get_logger().info("skidpad mission NOT DONE")


    def loopClosure_autocross_callback(self, msg: Bool):
        if msg.data == True:
            self.get_logger().info("🏁 loop closure detected in autocross mission")
            self.mission_finisher_pub.publish(Bool(data=True))
            self.get_logger().info("Finishing mission...")

        else:
            self.get_logger().info("no loop closure detected in autocross mission")       


    def loopClosure_trackdrive_callback(self, msg: Bool):
        if msg.data == True:
            #time.sleep(self.sleepTime)
            self.loopClosureCount += 1
            self.loopClosureCount = Int16(data=self.loopClosureCount)
            self.loop_closure_pub.publish(self.loopClosureCount)
            self.get_logger().info("🏁 loop closure detected in trackdrive mission")
            self.get_logger().info("loop closure count = " + str(self.loopClosureCount))
            
            if self.loopClosureCount == 10:
                self.mission_finisher_pub.publish(Bool(data=True))
                self.get_logger().info("Finishing mission...")

        else:
            self.get_logger().info("no loop closure detected in trackdrive mission")
    
    
    
    def orangeCone_callback(self, msg: Bool):

        if str(self.mission_selected) in ["11", "13"]:

            if msg.data == True:
                self.get_logger().info("🏁 orange cone detected")
                self.mission_finisher_pub.publish(Bool(data=True))
                self.get_logger().info("Finishing mission...")

            else:
                self.get_logger().info("no orange cone detected")

        elif str(self.mission_selected) == "12":
            if msg.data == True:

                self.get_logger().info("🏁 orange cone detected in skidpad mission")
                self.mission_finisher_pub.publish(Bool(data=True))
                self.get_logger().info("Finishing mission...")
            else:
                self.get_logger().info("no orange cone detected in skidpad mission")


        elif str(self.mission_selected) == "14":
            if msg.data == True:
                time.sleep(self.sleepTime)
                self.orangeConeCount += 1
                self.get_logger().info("🏁 orange cone detected in trackdrive mission")
                self.get_logger().info("loop closure count = " + str(self.orangeConeCount))
                
                if self.orangeConeCount == 10:
                    self.mission_finisher_pub.publish(Bool(data=True))
                    self.get_logger().info("Finishing mission...")
            else:
                self.get_logger().info("no orange cone detected in trackdrive mission")        
 


    def acceleration_distance_callback(self, msg: Float32):

        self.get_logger().info("Distance = " + str(msg.data))

        if msg.data >= self.acceleration_distance:
            self.get_logger().info("🏁 distance reached in acceleration mission")
            self.mission_finisher_pub.publish(Bool(data=True))
            self.get_logger().info("Finishing mission...")
        else:
            self.get_logger().info("distance not reached in acceleration mission")




def main(args=None):
    rclpy.init(args=args)
    node = MissionFinisher()
    rclpy.spin(node)
    node.destroy_node()