variable "use_floci" {
  type    = bool
  default = true
}

variable "bucket_name" {
  type    = string
  default = "clinic-backups-demo"
}

provider "aws" {
  region                      = "us-east-1"
  access_key                  = var.use_floci ? "test" : null
  secret_key                  = var.use_floci ? "test" : null
  skip_credentials_validation = var.use_floci
  skip_metadata_api_check     = var.use_floci
  skip_requesting_account_id  = var.use_floci
  s3_use_path_style           = var.use_floci

  dynamic "endpoints" {
    for_each = var.use_floci ? [1] : []
    content {
      s3 = "http://localhost:4566"
    }
  }
}

resource "aws_s3_bucket" "backups" {
  bucket = var.bucket_name
}

output "bucket" {
  value = aws_s3_bucket.backups.bucket
}
