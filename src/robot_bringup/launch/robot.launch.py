from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package="robot_motor",
            executable="motor_node",
            output="screen"
        ),

        Node(
            package="sensor_driver",
            executable="sensor_node",
            output="screen"
        ),

        Node(
            package="obstacle_avoidance",
            executable="obstacle_node",
            output="screen"
        ),

    ])
