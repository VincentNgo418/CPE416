import rclpy
from rclpy.node import Node
import math

'''
    We're going to implement an open loop controller/FSM to have the turtlebot
    draw a square on the screen. Below I have commented parts of the code that
    you need to fill in to make the logic complete.
'''

# We have to use the geometry_msgs/msg/Twist to control robots
# Write in here what the correct import should be
from geometry_msgs.msg import Twist

class DrawOL(Node):    ## <-- this is the syntax for python inheritance. who wuda thunk

    def __init__(self):
        # Init the node with a name (this is the name that appears when running)
        # 'ros2 node list'
        super().__init__('draw_OL')
        
        # Remember that the 'create_publisher' function takes in three arguments
        # Message Type | Topic Name | Queue Length
        # Fill in those values here
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 2)

        # Functions running at 1Hz
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Think of this flag as a FSM, 
        # or that the turtle has two modes of operation.
        # The robot is either turning in place, or not turning in place
        # i.e. moving forward.
        self.turning = False

        # Let's create two messages to send to the robot depending
        # on the mode its in.
        # What should their type be (should the same as 'Import' above)

        # If I want the robot to move "1m forward" what should
        # the speed be, given the timer is running at 1hz?
        # (Note that values are in m/s)
        # Along which axis should I move in?
         
        self.i = 1
        self.vel_msg = self.update_vel(self.i)

    def update_vel(self, i):
        tmp_vel_msg = Twist()
        match i:
            case 1:
                tmp_vel_msg.linear.x = 1.0
            case 2:
                tmp_vel_msg.angular.z = math.pi/2
            case 3:
                tmp_vel_msg.linear.x = 1.0
            case 4:
                tmp_vel_msg.angular.z = math.pi/2
            case _:
                 tmp_vel_msg = Twist()
        return tmp_vel_msg
    
    # Callback for the events
    def timer_callback(self):
        
        self.get_logger().info('Robot is driving')
        self.publisher_.publish(self.vel_msg)
        self.i += 1
        self.vel_msg = self.update_vel(self.i)
       


def main(args=None):
    rclpy.init(args=args)

    draw_OL = DrawOL()

    # Spin function *important*
    # makes sure that the program does not terminate
    # immediately
    rclpy.spin(draw_OL)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    draw_OL.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
