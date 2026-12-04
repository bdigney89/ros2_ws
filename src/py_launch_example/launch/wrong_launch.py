from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument

def generate_launch_description():

    namespace = LaunchConfiguration('namespace')
    name_prefix = LaunchConfiguration('name_prefix')

    return LaunchDescription([
        DeclareLaunchArgument(
          'namespace',
          default_value='demo_namespace',
          description='Namespace for the nodes'
        ),
        DeclareLaunchArgument(
          'name_prefix',
          default_value='',
          description='Common prefix for the node names'
        ),
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            output='screen',
            name=name_prefix + 'talker', # Operation on the node name
            namespace=namespace
        ),
        Node(
            package='demo_nodes_cpp',
            executable='listener',
            output='screen',
            name=name_prefix + 'listener', # Operation on the node name
            namespace=namespace
        )
    ])
