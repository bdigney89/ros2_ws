import os
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    OpaqueFunction,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import GroupAction, PushRosNamespace
from launch_ros.substitutions import FindPackageShare


def launch_setup(context, *args, **kwargs):
    actions = []

    # Resolve launch argument values to plain strings
    cam_names_str = LaunchConfiguration('cam_names').perform(context)
    cam_ids_str = LaunchConfiguration('cam_ids').perform(context)

    # Parse "[front,rear,left,right]" -> ['front', 'rear', 'left', 'right']
    cam_names = [n.strip() for n in cam_names_str.strip('[]').split(',')]
    cam_ids = [i.strip() for i in cam_ids_str.strip('[]').split(',')]

    if len(cam_names) != len(cam_ids):
        raise RuntimeError(
            f"'cam_names' and 'cam_ids' must have the same length "
            f"({len(cam_names)} vs {len(cam_ids)})"
        )

    # Locate the camera_ros launch file once
    camera_launch_file = os.path.join(
        FindPackageShare('camera_ros').perform(context),
        'launch',
        'camera.launch.py'
    )

    # For each camera, include camera.launch.py inside its own namespace
    for name, cam_id in zip(cam_names, cam_ids):
        actions.append(
            GroupAction(
                actions=[
                    PushRosNamespace(name),
                    IncludeLaunchDescription(
                        PythonLaunchDescriptionSource(camera_launch_file),
                        launch_arguments={'camera': cam_id}.items(),
                    ),
                ]
            )
        )

    return actions


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'cam_names',
            default_value='[front]',
            description='Comma-separated list of camera names, e.g. [front,rear,left,right]'
        ),
        DeclareLaunchArgument(
            'cam_ids',
            default_value='[0]',
            description='Comma-separated list of camera device IDs, e.g. [0,1,2,3]'
        ),
        OpaqueFunction(function=launch_setup),
    ])
