from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    talker_node = Node(
        package='demo_nodes_cpp',
        executable='talker',
        output='screen',
        name='talker'
    )
    listener_node = Node(
        package='demo_nodes_cpp',
        executable='listener',
        output='screen',
        name='listener'
    )
    launchDescriptionObject = LaunchDescription()
    launchDescriptionObject.add_action(listener_node)
    launchDescriptionObject.add_action(talker_node)
    return launchDescriptionObject
