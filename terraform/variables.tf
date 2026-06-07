variable "aws_region" {
  default = "us-east-1"
}

variable "bucket_name" {
  default = "csv-processor-bucket"
}

variable "environment" {
  default = "dev"
}

variable "glacier_transition_days" {
  default = 30
}
