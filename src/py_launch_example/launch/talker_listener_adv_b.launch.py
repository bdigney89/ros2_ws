from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument

def generate_launch_description():

    namespace = LaunchConfiguration('namespace')

    
    name_arg = DeclareLaunchArgument(
          'namespace',
          default_value='demo2_namespace',
          description='Namespace for the nodes'
        )
    
    talker_node = Node(
            package='demo_nodes_cpp',
            executable='talker',
            output='screen',
            name='talker',
            namespace=namespace
        )
    listener_node = Node(
            package='demo_nodes_cpp',
            executable='listener',
            output='screen',
            name='listener',
            namespace=namespace
        )
    
    launchDescriptionObject = LaunchDescription()
    launchDescriptionObject.add_action(listener_node)
    launchDescriptionObject.add_action(talker_node)
    launchDescriptionObject.add_action(name_arg)
    return launchDescriptionObject
    
        
#ros2 launch py_launch_example talker_listener_adv.launch.py namespace:=custom_namespace
#ros2 launch py_launch_example talker_listener_adv.launch.py -s


