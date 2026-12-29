cmake_minimum_required(VERSION 3.20)
project(speed_limiter)

if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 20)
endif()
add_compile_options(-Wall -Wextra -Wpedantic)

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_components REQUIRED)
find_package(rclcpp_lifecycle REQUIRED)

add_library(limiter SHARED src/limiter.cpp)
target_include_directories(limiter PUBLIC include)
target_link_libraries(limiter PUBLIC
  rclcpp::rclcpp
  rclcpp_components::component
  rclcpp_lifecycle::rclcpp_lifecycle
  geometry_msgs::geometry_msgs)

# Builds a normal program too, so ros2 run still works
rclcpp_components_register_node(limiter
  PLUGIN "speed_limiter::Limiter"
  EXECUTABLE speed_limiter)

install(TARGETS limiter
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin)

install(DIRECTORY launch DESTINATION share/${PROJECT_NAME})

if(BUILD_TESTING)
  find_package(ament_cmake_gtest REQUIRED)
  find_package(launch_testing_ament_cmake REQUIRED)
  ament_add_gtest(test_limits test/test_limits.cpp)
  target_include_directories(test_limits PRIVATE include)
  add_launch_test(test/test_limiter_launch.py)
endif()

ament_package()