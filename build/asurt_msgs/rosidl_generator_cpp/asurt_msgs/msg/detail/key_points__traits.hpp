// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from asurt_msgs:msg/KeyPoints.idl
// generated code does not contain a copyright notice

#ifndef ASURT_MSGS__MSG__DETAIL__KEY_POINTS__TRAITS_HPP_
#define ASURT_MSGS__MSG__DETAIL__KEY_POINTS__TRAITS_HPP_

#include "asurt_msgs/msg/detail/key_points__struct.hpp"
#include <rosidl_runtime_cpp/traits.hpp>
#include <stdint.h>
#include <type_traits>

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<asurt_msgs::msg::KeyPoints>()
{
  return "asurt_msgs::msg::KeyPoints";
}

template<>
inline const char * name<asurt_msgs::msg::KeyPoints>()
{
  return "asurt_msgs/msg/KeyPoints";
}

template<>
struct has_fixed_size<asurt_msgs::msg::KeyPoints>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<asurt_msgs::msg::KeyPoints>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<asurt_msgs::msg::KeyPoints>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ASURT_MSGS__MSG__DETAIL__KEY_POINTS__TRAITS_HPP_
