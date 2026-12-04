from launch import LaunchDescription
from launch.actions import ExecuteProcess
 
def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(
            #cmd=['echo', 'Hello, World!'],
            cmd=['ls', '-las'],  # Command and arguments as a list
            name='hello_proc',
            output='screen'
        )
    ])
