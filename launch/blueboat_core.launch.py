import launch
import launch_ros.actions
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    package_name = "blueboat_core"  # Nombre del paquete
    rviz_config_path = os.path.join(
        get_package_share_directory(package_name), 'config', 'blueboat_rviz.rviz'
    )

    return launch.LaunchDescription([
        # Incluir el launch file para MAVLink
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                os.path.join(
                    get_package_share_directory("blueboat_mav2ros2"),
                    'launch',
                    'blueboat_mavlink.launch.py'
                )
            ])
        ),

        # Incluir el launch file para navegación
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                os.path.join(
                    get_package_share_directory("blueboat_description"),
                    'launch',
                    'robot_description.launch.py'
                )
            ])
        ),

        # Lanzar RViz con una configuración específica
        launch_ros.actions.Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            arguments=["-d", rviz_config_path]
        )
    ])
