variable "aws_region" {
  default = "put-your-aws-region"
}

variable "lambda_s3_bucket" {
  description = "S3 bucket containing Lambda deployment package"
}

variable "lambda_s3_key" {
  description = "S3 key for Lambda zip file"
}

variable "sender_email" {
  default = "your-email@yahoo.com"
}

variable "receiver_email" {
  default = "your-email@yahoo.com"
}