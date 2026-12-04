from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import (
    DeclareLaunchArgument,
    OpaqueFunction
)

# This is the function that fills the array of actions used to generate the launch description.
def launch_setup(context, *args, **kwargs):
    # Empty actions array
    actions = []

    # Declare the launch configurations
    namespace_conf = LaunchConfiguration('namespace')
    name_prefix_conf = LaunchConfiguration('name_prefix')

    # Create variables storing the launch configuration values
    namespace_str = namespace_conf.perform(context)
    name_prefix_str = name_prefix_conf.perform(context)

    # Create the nodes
    talker_node = Node(
        package='demo_nodes_cpp',
        executable='talker',
        output='screen',
        name=name_prefix_str + 'talker',
        namespace=namespace_str
    )
    listener_node = Node(
        package='demo_nodes_cpp',
        executable='listener',
        output='screen',
        name=name_prefix_str + 'listener',
        namespace=namespace_str
    )

    # Add the nodes to the action list
    actions.append(talker_node)
    actions.append(listener_node)

    # Return the list of actions
    return actions

# Create the launch description
def generate_launch_description():
    return LaunchDescription(
        [
            # Declare the Launch Arguments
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
            # This function will be called and processed at runtime
            OpaqueFunction(function=launch_setup)
        ]
    )
