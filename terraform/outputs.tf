output "lambda_function_name" {
  value = aws_lambda_function.job_alert.function_name
}

output "eventbridge_rule" {
  value = aws_cloudwatch_event_rule.daily_schedule.name
}