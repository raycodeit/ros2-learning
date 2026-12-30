cmake_minimum_required(VERSION 3.20)
project(my_robot)
find_package(ament_cmake REQUIRED)

install(DIRECTORY urdf worlds config launch DESTINATION share/${PROJECT_NAME})
install(PROGRAMS scripts/avoider.py DESTINATION lib/${PROJECT_NAME})

ament_package()