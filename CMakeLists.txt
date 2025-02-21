cmake_minimum_required(VERSION 3.8)
project(blueboat_core)

# Dependencias
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)

# Agregar código en C++
# add_executable(example_cpp src/example_node.cpp)
# ament_target_dependencies(example_cpp rclcpp std_msgs)

# Instalar ejecutables
install(TARGETS
  DESTINATION lib/${PROJECT_NAME}
)

# Configurar soporte para Python
ament_python_install_package(${PROJECT_NAME})

# Instalar archivos Python
install(PROGRAMS
  DESTINATION lib/${PROJECT_NAME}
)

# Instalar archivos de lanzamiento
install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}
)
install(DIRECTORY config/
  DESTINATION share/${PROJECT_NAME}/config
)

ament_package()
