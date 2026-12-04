from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument

def generate_launch_description():

    namespace = LaunchConfiguration('namespace')

    return LaunchDescription([
        DeclareLaunchArgument(
          'namespace',
          default_value='demo_namespace',
          description='Namespace for the nodes'
        ),
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            output='screen',
            name='talker',
            namespace=namespace
        ),
        Node(
            package='demo_nodes_cpp',
            executable='listener',
            output='screen',
            name='listener',
            namespace=namespace
        )
    ])
#ros2 launch py_launch_example talker_listener_adv.launch.py namespace:=custom_namespace
#ros2 launch py_launch_example talker_listener_adv.launch.py -s


