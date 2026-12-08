
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}
resource "aws_s3_bucket" "greentech_data" {
  bucket_prefix = "greentech-analytics-data-"

  tags = {
    Name        = "GreenTech Analytics Data"
    Project     = "GreenTech Analytics"
    Environment = "Development"
  }
}

resource "aws_s3_bucket_public_access_block" "greentech_data" {
  bucket = aws_s3_bucket.greentech_data.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "greentech_data" {
  bucket = aws_s3_bucket.greentech_data.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
