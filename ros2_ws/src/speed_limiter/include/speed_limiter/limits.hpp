#pragma once
#include <algorithm>

namespace speed_limiter
{
/// Keep a value between -limit and +limit.
inline double clamp_speed(double value, double limit)
{
  return std::clamp(value, -limit, limit);
}
}  // namespace speed_limiter