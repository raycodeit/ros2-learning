#include <chrono>
#include <memory>

#include "geometry_msgs/msg/twist.hpp"
#include "rclcpp_components/register_node_macro.hpp"
#include "rclcpp_lifecycle/lifecycle_node.hpp"
#include "speed_limiter/limits.hpp"

using namespace std::chrono_literals;
using geometry_msgs::msg::Twist;

namespace speed_limiter
{
class Limiter : public rclcpp_lifecycle::LifecycleNode
{
public:
  explicit Limiter(const rclcpp::NodeOptions & options)
  : LifecycleNode("speed_limiter", options)
  {
    declare_parameter("max_linear", 0.5);
    declare_parameter("max_angular", 1.0);
  }

  // Get everything ready, but don't move anything yet.
  CallbackReturn on_configure(const rclcpp_lifecycle::State &) override
  {
    max_linear_ = get_parameter("max_linear").as_double();
    max_angular_ = get_parameter("max_angular").as_double();
    if (max_linear_ <= 0.0 || max_angular_ <= 0.0) {
      RCLCPP_ERROR(get_logger(), "limits must be above zero");
      return CallbackReturn::FAILURE;
    }
    pub_ = create_publisher<Twist>("cmd_vel", 10);
    sub_ = create_subscription<Twist>(
      "cmd_vel_raw", 10, [this](const Twist & msg) {on_command(msg);});
    watchdog_ = create_wall_timer(100ms, [this] {check_timeout();});
    return CallbackReturn::SUCCESS;
  }

  CallbackReturn on_deactivate(const rclcpp_lifecycle::State & state) override
  {
    pub_->publish(Twist());   // stop the robot before going quiet
    return LifecycleNode::on_deactivate(state);
  }

  CallbackReturn on_cleanup(const rclcpp_lifecycle::State &) override
  {
    watchdog_.reset();
    sub_.reset();
    pub_.reset();
    return CallbackReturn::SUCCESS;
  }

private:
  void on_command(const Twist & msg)
  {
    if (!pub_->is_activated()) {return;}
    last_command_ = now();
    moving_ = true;
    Twist safe;
    safe.linear.x = clamp_speed(msg.linear.x, max_linear_);
    safe.angular.z = clamp_speed(msg.angular.z, max_angular_);
    pub_->publish(safe);
  }

  // If commands stop arriving, stop the robot.
  void check_timeout()
  {
    if (pub_->is_activated() && moving_ && now() - last_command_ > 500ms) {
      RCLCPP_WARN(get_logger(), "commands stopped arriving, stopping");
      pub_->publish(Twist());
      moving_ = false;
    }
  }

  double max_linear_{0.0}, max_angular_{0.0};
  bool moving_{false};
  rclcpp::Time last_command_{0, 0, RCL_ROS_TIME};
  rclcpp_lifecycle::LifecyclePublisher<Twist>::SharedPtr pub_;
  rclcpp::Subscription<Twist>::SharedPtr sub_;
  rclcpp::TimerBase::SharedPtr watchdog_;
};
}  // namespace speed_limiter

RCLCPP_COMPONENTS_REGISTER_NODE(speed_limiter::Limiter)